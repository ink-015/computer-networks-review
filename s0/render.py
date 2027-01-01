# -*- coding: utf-8 -*-
"""sN 成片渲染：animation.html + narration_sN.mp3 -> render/sN.mp4（+ render/sN.srt）。

做法：无头 Edge 逐帧 setTime -> JPEG（image2pipe）-> ffmpeg 分块编码 -> concat 无损拼接 -> 合音轨。
可并行（--workers），每个 worker 自己起一个浏览器进程。

用法：
    python render.py                  # 全部：分块渲染 + 拼接 + 合音轨 + SRT
    python render.py --workers 10
    python render.py --fps 24 --crf 20
    python render.py --scene 12 13    # 只重渲第 12~13 个场景所在的时间段（调试用）
"""
import argparse, concurrent.futures as cf, json, os, pathlib, shutil, subprocess, sys, time

import imageio_ffmpeg

HERE = pathlib.Path(__file__).resolve().parent
SEG = 's0'
FF = imageio_ffmpeg.get_ffmpeg_exe()
OUT = HERE / 'render'
CHUNKS = OUT / 'chunks'
CHUNK_SEC = 20


def load_timing():
    return json.load(open(HERE / ('timing_%s.json' % SEG), encoding='utf-8'))


def make_srt(tm):
    def ts(x):
        h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
        return '%02d:%02d:%06.3f' % (h, m, s) if False else '%02d:%02d:%02d,%03d' % (h, m, int(s), round((s - int(s)) * 1000))
    lines, k = [], 1
    for sc in tm['scenes']:
        for se in sc['sents']:
            a = sc['start'] + se['t']; b = sc['start'] + se['e']
            lines += [str(k), '%s --> %s' % (ts(a), ts(b)), se['show'], '']
            k += 1
    p = OUT / (SEG + '.srt')
    p.write_text('\n'.join(lines), encoding='utf-8')
    return p


_G = {}


def _init(url):
    from playwright.sync_api import sync_playwright
    pw = sync_playwright().start()
    b = pw.chromium.launch(channel='msedge', headless=True,
                           args=['--disable-background-timer-throttling', '--disable-renderer-backgrounding'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
    pg.goto(url)
    pg.wait_for_timeout(500)
    _G.update(pw=pw, b=b, pg=pg)


def _chunk(job):
    idx, f0, f1, fps, crf, url = job
    pg = _G['pg']
    out = str(CHUNKS / ('c%04d.mp4' % idx))
    cmd = [FF, '-y', '-loglevel', 'error', '-f', 'image2pipe', '-vcodec', 'mjpeg',
           '-framerate', str(fps), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf),
           '-vf', 'scale=out_range=tv,format=yuv420p', '-pix_fmt', 'yuv420p',
           '-g', str(fps * 2), '-bf', '0', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        pg.evaluate('window.setTime(%f)' % (f / fps))
        jpg = pg.screenshot(type='jpeg', quality=95)
        p.stdin.write(jpg)
    p.stdin.close()
    rc = p.wait()
    if rc != 0:
        raise RuntimeError('ffmpeg chunk %d failed rc=%d' % (idx, rc))
    return idx, f1 - f0, time.time() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=max(2, min(10, (os.cpu_count() or 4) - 2)))
    ap.add_argument('--fps', type=int, default=24)
    ap.add_argument('--crf', type=int, default=20)
    ap.add_argument('--chunk', type=float, default=CHUNK_SEC)
    ap.add_argument('--scene', type=int, nargs='*', default=None)
    ap.add_argument('--keep', action='store_true')
    ap.add_argument('--no-mux', action='store_true')
    a = ap.parse_args()

    tm = load_timing()
    total = tm['total']
    fps = a.fps
    OUT.mkdir(exist_ok=True)
    if CHUNKS.exists() and not a.scene:
        shutil.rmtree(CHUNKS)
    CHUNKS.mkdir(exist_ok=True)

    t0, t1 = 0.0, total
    if a.scene:
        ss = [tm['scenes'][i - 1] for i in a.scene]
        t0 = min(s['start'] for s in ss); t1 = max(s['start'] + s['dur'] for s in ss)
    f_start, f_end = int(t0 * fps), int(round(t1 * fps))
    step = int(round(a.chunk * fps))
    jobs = []
    for i, f0 in enumerate(range(f_start, f_end, step)):
        jobs.append((i, f0, min(f0 + step, f_end), fps, a.crf, None))
    url = (HERE / 'animation.html').resolve().as_uri() + '?capture=1'
    jobs = [(i, f0, f1, fp, cr, url) for (i, f0, f1, fp, cr, _) in jobs]

    print('%s: %d frames (%.1f s @ %d fps), %d chunks, workers=%d' % (
        SEG, f_end - f_start, (f_end - f_start) / fps, fps, len(jobs), a.workers), flush=True)
    done = 0
    tstart = time.time()
    with cf.ProcessPoolExecutor(max_workers=a.workers, initializer=_init, initargs=(url,)) as ex:
        for idx, n, dt in ex.map(_chunk, jobs):
            done += 1
            el = time.time() - tstart
            print('  chunk %3d done  %5d frames  %5.1fs  [%d/%d]  elapsed %.0fs  eta %.0fs' % (
                idx, n, dt, done, len(jobs), el, el / done * (len(jobs) - done)), flush=True)

    if a.no_mux:
        return
    # 拼接
    lst = OUT / 'chunks.txt'
    lst.write_text(''.join("file 'chunks/c%04d.mp4'\n" % j[0] for j in jobs), encoding='utf-8')
    vpath = OUT / 'video_only.mp4'
    subprocess.run([FF, '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst),
                    '-c', 'copy', str(vpath)], check=True)
    if a.scene:
        print('scene-only video ->', vpath)
        return
    # 合音轨（按视频长度精确裁剪）
    dur = (f_end - f_start) / fps if not a.scene else (t1 - t0)
    out = OUT / (SEG + '.mp4')
    subprocess.run([FF, '-y', '-loglevel', 'error', '-i', str(vpath),
                    '-i', str(HERE / ('narration_%s.mp3' % SEG)),
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-ar', '44100', '-ac', '2',
                    '-t', '%.3f' % ((f_end - f_start) / fps), '-movflags', '+faststart', str(out)], check=True)
    srt = make_srt(tm)
    if not a.keep:
        for j in jobs:
            (CHUNKS / ('c%04d.mp4' % j[0])).unlink(missing_ok=True)
        vpath.unlink(missing_ok=True)
        lst.unlink(missing_ok=True)
        try:
            CHUNKS.rmdir()
        except OSError:
            pass
    print('done: %s  %.1f MB  (%.0f s wall)' % (out, out.stat().st_size / 1e6, time.time() - tstart))
    print('srt :', srt)


if __name__ == '__main__':
    main()
