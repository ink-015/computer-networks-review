# s0 · 开场

> **状态**：未立项（占位目录，尚无 CHANGELOG / 稿件 / 脚本）
> 计划规模：1 场景 · ~55 s · ~250 字口播 ｜ 立项后按 [`s1/`](../s1/) 同规范建 `CHANGELOG.md`、`script/` 与构建脚本

## 定位

速通视频的开场段：标题卡 + 考纲范围（只考前六章，本片覆盖 UDP/TCP 补充 + 第 4/5/6 章）+ 五段路线图依次点亮。放在成片开头（不属于任何一章）。

## 计划分镜

| 场景 id | 标题 | 手册小节 | 层次 | 计划时长 | 画面要点 |
|---|---|---|---|---|---|
| 0.1 | 一小时速通 · 开场 | — | 考 | 55s | 标题卡 + 考纲范围（前六章、本片覆盖 UDP/TCP 补充 + 4/5/6 章）+ 五段路线图依次点亮 |

## 立项后目录（与 s1 对齐）

```
s0/
├── README.md / CHANGELOG.md
├── script/s0_script.json · s0-口播字幕稿.md · build_script_doc.py
├── animation.html · narration_s0.mp3 · timing_s0.json
├── build_tts.py · build_animation.py · kit.py · scenes_*.py
├── shell_head.html · shell_tail.html
└── preview/（index.html + 帧）
```

## 规范

见仓库根 [README.md](../README.md)（第 4–6 节）。本段迭代一律 `s0:` 前缀提交，版本标签 `s0-vX.Y.Z`。
