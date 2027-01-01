# -*- coding: utf-8 -*-
"""对 animation.html 取帧做检查。

    python preview.py                 # 每个场景取 1 帧（末句后 2s，全部元素已出现）
    python preview.py 3:0.5 7:0.85    # 指定 场景号:场景内进度(0~1)
    python preview.py 1.5             # 指定全局秒数
"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / 'preview'
OUT.mkdir(exist_ok=True)

timing = json.load(open(HERE / 'timing_s1.json', encoding='utf-8'))
SC = timing['scenes']
acc = 0.0
for s in SC:
    s['g'] = acc
    acc += s['dur']
TOTAL = acc


def scene_frame_time(i):
    s = SC[i]
    last = s['sents'][-1]['t']
    return min(s['dur'] - 0.25, last + 2.2)


def main():
    args = sys.argv[1:]
    shots = []  # (name, global_time)
    if not args:
        for i in range(len(SC)):
            shots.append(('sc%02d_%s' % (i + 1, SC[i]['id']), SC[i]['g'] + scene_frame_time(i)))
    else:
        for a in args:
            if a.startswith('#'):          # #7 → 第 7 个场景的收尾帧（覆盖默认文件）
                i = int(a[1:]) - 1
                shots.append(('sc%02d_%s' % (i + 1, SC[i]['id']), SC[i]['g'] + scene_frame_time(i)))
            elif ':' in a:
                i0, frac = a.split(':')
                i = int(i0) - 1
                s = SC[i]
                gt = s['g'] + float(frac) * s['dur']
                shots.append(('sc%02d_%s_p%s' % (i + 1, s['id'], frac), gt))
            else:
                shots.append(('t%07.1f' % float(a), float(a)))

    url = (HERE / 'animation.html').as_uri() + '?capture=1'
    errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge', headless=True)
        pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=1)
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append('PAGEERROR: ' + str(e)))
        pg.goto(url)
        pg.wait_for_timeout(500)
        for name, gt in shots:
            pg.evaluate('window.setTime(%f)' % gt)
            pg.wait_for_timeout(80)
            pg.screenshot(path=str(OUT / (name + '.png')))
        b.close()
    if errs:
        print('CONSOLE ERRORS:')
        for e in errs[:12]:
            print('  ', e[:300])
    else:
        print('no console errors')
    print('shots:', len(shots), '->', OUT)


if __name__ == '__main__':
    main()
