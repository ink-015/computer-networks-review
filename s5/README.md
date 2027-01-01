# s5 · 收尾

> **状态**：未立项（占位目录，尚无 CHANGELOG / 稿件 / 脚本）
> 计划规模：1 场景 · ~40 s · ~180 字口播 ｜ 立项后按 [`s1/`](../s1/) 同规范建 `CHANGELOG.md`、`script/` 与构建脚本

## 定位

速通视频的收尾段：五段路线图全亮 + 三个高频计算点（分片、子网、CRC）+ 结束卡，放在成片末尾（不属于任何一章）。

## 计划分镜

| 场景 id | 标题 | 手册小节 | 层次 | 计划时长 | 画面要点 |
|---|---|---|---|---|---|
| 5.1 | 收尾：复习地图 | — | 考 | 40s | 五段路线图全亮 + 三个高频计算点（分片、子网、CRC）+ 结束卡 |

## 立项后目录（与 s1 对齐）

```
s5/
├── README.md / CHANGELOG.md
├── script/s5_script.json · s5-口播字幕稿.md · build_script_doc.py
├── animation.html · narration_s5.mp3 · timing_s5.json
├── build_tts.py · build_animation.py · kit.py · scenes_*.py
├── shell_head.html · shell_tail.html
└── preview/（index.html + 帧）
```

## 规范

见仓库根 [README.md](../README.md)（第 4–6 节）。本段迭代一律 `s5:` 前缀提交，版本标签 `s5-vX.Y.Z`。
