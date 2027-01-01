# -*- coding: utf-8 -*-
"""把 *_script.json 渲染成可读的「口播稿 + 字幕稿」Markdown。"""
import json, sys, re, os

BASE = os.path.dirname(os.path.abspath(__file__))


def cn(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", s))


def build(path: str) -> None:
    d = json.load(open(path, encoding="utf-8"))
    name = os.path.splitext(os.path.basename(path))[0]
    out = os.path.join(BASE, name.replace("_script", "") + "-口播字幕稿.md")
    scenes = d["scenes"]
    total_chars = sum(sum(cn(x) for x in sc["say"]) for sc in scenes)
    total_sents = sum(len(sc["say"]) for sc in scenes)
    cps = d.get("chars_per_sec", 4.42)

    L = []
    L.append(f"# {name.replace('_script','')} · {d['title']} · 口播稿 / 字幕稿\n")
    v = d["voice"]
    L.append(f"- 音色：`{v['voice']}`，语速 `{v['rate']}`，音高 `{v['pitch']}`")
    L.append(f"- 规模：**{len(scenes)} 个场景 / {total_sents} 句 / {total_chars} 字**，按 {cps} 字/秒估算约 **{total_chars / cps / 60:.1f} 分钟**")
    L.append(f"- 约定：`口播稿` 逐句朗读（英文缩写按字母读）；`字幕稿` 与口播稿**按编号一一对应**，一条口播句 = 一条字幕；`画面` 为动画阶段的画面要点。\n")

    L.append("| 场景 | 标题 | 层次 | 句数 | 字数 | 分镜预算 | 估算时长 |")
    L.append("|---|---|---|---:|---:|---:|---:|")
    for sc in scenes:
        n = sum(cn(x) for x in sc["say"])
        L.append(f"| {sc['id']} | {sc['t']} | {sc['lv']} | {len(sc['say'])} | {n} | {sc['sec']}s | {n / cps:.0f}s |")
    L.append(f"| **合计** | | | **{total_sents}** | **{total_chars}** | **{sum(x['sec'] for x in scenes)}s** | **{total_chars / cps:.0f}s** |\n")

    for sc in scenes:
        n = sum(cn(x) for x in sc["say"])
        L.append(f"## {sc['id']} · {sc['t']}\n")
        L.append(f"> 手册 `{sc['src']}` ｜ 层次 **{sc['lv']}** ｜ 分镜 {sc['sec']} s ｜ 字数 {n} ｜ 估算 {n / cps:.0f} s\n")
        L.append(f"**画面**：{sc['board']}\n")
        L.append("| # | 口播稿（朗读） | 字幕稿（屏幕） |")
        L.append("|---:|---|---|")
        for i, (a, b) in enumerate(zip(sc["say"], sc["show"]), 1):
            L.append(f"| {i} | {a} | {b} |")
        L.append("")

    open(out, "w", encoding="utf-8").write("\n".join(L))
    print("written", out, "lines=", len(L))


if __name__ == "__main__":
    targets = sys.argv[1:] or ["s0_script.json"]
    for t in targets:
        build(t if os.path.isabs(t) else os.path.join(BASE, t))
