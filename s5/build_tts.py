# -*- coding: utf-8 -*-
"""s5 全段配音：逐场景合成 -> 句级时间轴 -> 拼接整段 MP3（0 积分）。

用法：
    python build_tts.py            # 全部场景（已存在的可复用，--force 重做）
    python build_tts.py 3          # 只重做第 3 个场景（1 起）
"""
import asyncio, json, os, re, subprocess, sys, wave
import edge_tts
import imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
LEAD = 0.45   # 场景开始到第一句的静音
TAIL = 0.70   # 最后一句到下一场景的静音
SR = 44100

FF = imageio_ffmpeg.get_ffmpeg_exe()


def norm(s: str) -> str:
    return "".join(ch for ch in s if ch.isalnum())


def decode_to_wav(mp3_path: str, wav_path: str):
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", mp3_path,
                    "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", wav_path], check=True)


def wav_pcm(path):
    w = wave.open(path, "rb")
    n = w.getnframes()
    data = w.readframes(n)
    w.close()
    return data, n


async def synth_scene(scene):
    say = scene["say"]
    text = "\n".join(say)
    vo = scene["_voice"]
    comm = edge_tts.Communicate(text, vo["voice"], rate=vo["rate"], pitch=vo["pitch"],
                                boundary="WordBoundary")
    audio = bytearray()
    words = []
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            audio.extend(chunk["data"])
        elif chunk["type"] == "WordBoundary":
            words.append({"t": chunk["offset"] / 1e7, "d": chunk["duration"] / 1e7,
                          "text": chunk["text"]})
    sid = scene["id"]
    mp3 = os.path.join(HERE, "audio", "scene_%s.mp3" % sid)
    with open(mp3, "wb") as f:
        f.write(audio)
    return mp3, words


def sentence_starts(say, words, dur):
    """用 WordBoundary 估算每句起点；失败时按字数比例回退。"""
    # 词边界（按文档顺序累计归一化字符位置）
    pos = []
    cur = 0
    for w in words:
        wn = norm(w["text"])
        if not wn:
            continue
        pos.append((cur, w["t"], w["d"], len(wn)))
        cur += len(wn)
    starts = []
    acc = 0
    for s in say:
        target = acc
        acc += len(norm(s))
        t0 = None
        for (p, t, d, ln) in pos:
            if p <= target < p + ln:
                t0 = t + d * (target - p) / max(1, ln)
                break
            if p > target:
                break
        starts.append(t0)
    # 回退 / 单调化
    total_chars = max(1, acc)
    for i, s in enumerate(say):
        if starts[i] is None:
            before = sum(len(norm(x)) for x in say[:i])
            starts[i] = dur * before / total_chars
    for i in range(1, len(starts)):
        if starts[i] < starts[i - 1] + 0.05:
            starts[i] = starts[i - 1] + 0.05
    return starts


def main():
    force_all = "--force" in sys.argv
    only = None
    for a in sys.argv[1:]:
        if a.isdigit():
            only = int(a) - 1
    with open(os.path.join(HERE, "script", "s5_script.json"), encoding="utf-8") as f:
        script = json.load(f)
    voice = script["voice"]
    scenes = script["scenes"]
    for sc in scenes:
        sc["_voice"] = voice

    os.makedirs(os.path.join(HERE, "audio"), exist_ok=True)
    cache = os.path.join(HERE, "audio", "_scenes.json")
    cached = {}
    if os.path.exists(cache):
        cached = json.load(open(cache, encoding="utf-8"))

    for i, sc in enumerate(scenes):
        sid = sc["id"]
        if only is not None and i != only:
            continue
        mp3 = os.path.join(HERE, "audio", "scene_%s.mp3" % sid)
        if (not force_all) and os.path.exists(mp3) and sid in cached and \
                cached[sid].get("say") == sc["say"]:
            print("skip", sid, "(cache)")
            continue
        print("synth", sid, "...", flush=True)
        for attempt in range(1, 7):
            try:
                mp3, words = asyncio.run(synth_scene(sc))
                break
            except Exception as ex:
                print("  retry %d/6 for %s: %s" % (attempt, sid, str(ex)[:90]), flush=True)
                __import__("time").sleep(4 * attempt)
                if attempt == 6:
                    raise
        wav = os.path.join(HERE, "audio", "scene_%s.wav" % sid)
        decode_to_wav(mp3, wav)
        _, nframes = wav_pcm(wav)
        dur = nframes / SR
        if not words:
            print("  !! no word boundaries, fallback proportional")
        starts = sentence_starts(sc["say"], words, dur)
        cached[sid] = {"dur": dur, "starts": starts, "say": sc["say"]}
        print("  dur=%.2fs  starts=%s" % (dur, [round(x, 2) for x in starts[:6]]), flush=True)

    json.dump(cached, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # ---- 拼时间轴（全部场景都要在缓存里）----
    missing = [sc["id"] for sc in scenes if sc["id"] not in cached]
    if missing:
        print("!! 缺少场景缓存:", missing)
        return

    t = 0.0
    out_scenes = []
    parts = []  # (frames_bytes)
    sil_lead = b"\x00\x00" * int(LEAD * SR)
    sil_tail = b"\x00\x00" * int(TAIL * SR)
    for sc in scenes:
        c = cached[sc["id"]]
        wav = os.path.join(HERE, "audio", "scene_%s.wav" % sc["id"])
        pcm, n = wav_pcm(wav)
        sdur = LEAD + c["dur"] + TAIL
        starts = [LEAD + x for x in c["starts"]]
        sents = []
        for k, s in enumerate(starts):
            e = starts[k + 1] if k + 1 < len(starts) else LEAD + c["dur"]
            sents.append({"t": round(s, 3), "e": round(e, 3),
                          "show": sc["show"][k], "say": sc["say"][k]})
        out_scenes.append({
            "id": sc["id"], "t": sc["t"], "src": sc["src"], "lv": sc["lv"],
            "start": round(t, 3), "dur": round(sdur, 3),
            "sents": sents,
        })
        parts.append(sil_lead + pcm + sil_tail)
        t += sdur

    total = t
    wav_out = os.path.join(HERE, "audio", "s5_full.wav")
    with wave.open(wav_out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        for p in parts:
            w.writeframes(p)
    mp3_out = os.path.join(HERE, "narration_s5.mp3")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", wav_out,
                    "-c:a", "libmp3lame", "-b:a", "96k", mp3_out], check=True)
    timing = {
        "seg": script["seg"], "title": script["title"], "voice": voice,
        "total": round(total, 3), "lead": LEAD, "tail": TAIL,
        "scenes": out_scenes,
    }
    json.dump(timing, open(os.path.join(HERE, "timing_s5.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("total=%.1fs (%.2f 分)  scenes=%d  mp3=%.1f MB" % (
        total, total / 60, len(out_scenes), os.path.getsize(mp3_out) / 1e6))


if __name__ == "__main__":
    main()
