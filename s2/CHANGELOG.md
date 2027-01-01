# s2 变更记录（CHANGELOG）

> 本文件**只记录 s2 项目**（第 4 章 网络层：数据平面）的版本变更；其他段的改动不写入本文件。
> 版本号语义化：MAJOR = 交付形态变化，MINOR = 单场景 / 功能更新，PATCH = 勘误与修复。版本标签：`s2-vX.Y.Z`。

---

## [v1.0.0] - 2027-01-02

首个发布版：s2 全链路齐备（讲稿 → 配音 → 时间轴 → 动画 → 分镜预览），20 场景 / 21:23 / 5,969 字。

### Added
- `script/s2_script.json`：20 场景唯一内容源（150 句口播 / 150 条字幕；含 2.2、2.3 两个「重点深入」场景与 2.7a / 2.9a / 2.9b / 2.10a / 2.13a 五个算例场景）。
- `script/s2-口播字幕稿.md` + `build_script_doc.py` 渲染输出。
- `build_tts.py`（带 6 次重试的逐场景 edge-tts 合成）→ `timing_s2.json` + `narration_s2.mp3`（21:23，96 kbps）。
- `kit.py`（在 s1 基础上新增 `tone` / `hlbox` / `box` / `card` / `table` / `checks` / `sbox` / `arr` / `lab`）+ `scenes_s2a/b/c.py` + `scenes_all.py`：20 个场景的 SVG 生成函数。
- `shell_head.html` / `shell_tail.html` / `build_animation.py` → `animation.html`（约 189 KB，20 场景，含进度条拖动 / 键盘微调）。
- `preview.py` → `preview/sc01_2.1.png … sc20_2.16.png`（20 帧）+ `build_storyboard.py` → `preview/index.html`。
- `render.py`：并行逐帧渲染 + 分块编码 + 无损拼接 + 合音轨 + SRT → `render/s2.mp4`。

### Fixed（开发期，随 v1.0.0 一并纳入）
- 脚手架把 `pcm_s16le` 误改成 `pcm_s26le`（段号替换误伤）→ 修正。
- 2.7 的 MF 列高亮错位（表格总宽按 1640 算，实际 1500）→ 改为 x=1420。
- 2.8 标签与十进制数叠字、点号错位 → 纵向重排并去掉多余分隔符。
- 2.9 右侧「CIDR 主机数」卡片压住表格第 4 列 → 表格收窄（1170）、卡片右移。
- 2.9a 公式 chip 压住「129–190」结果框 → 移到右下方。
- 2.12 第 4 条 ACK 箭头被底部说明条遮挡 → 箭头间距压缩为 52 px。


## [v0.1.0] - 2027-01-02

s2 立项：建立独立项目目录与计划文档，内容制作尚未开始。

### Added
- `README.md`：定位与范围（含考纲边界：4.2.3–4.2.5 只做了解、虚电路 / 数据报需深入、有类编址口径）、当前状态、目录规划、20 场景分镜计划表、制作约定。
- `CHANGELOG.md`（本文件）。
- `script/s2_plan.json`：s2 分镜计划（20 场景；自 `docs/outline.json` 的 `s2` 段拆出，保留 `id / t / src / lv / sec / chars / vis`）。

### Notes
- 复用的是**模板副本**而非引用：制作时从 `s1/` 复制 `kit.py`、`shell_*.html`、`build_*.py`、`preview.py`、`script/build_script_doc.py` 到 `s2/`，改名 `s1 → s2` 后独立维护，不 import 也不修改 `s1/`。
- 场景编号沿用全片大纲（无 `2.5`），制作时不重编号。

---

## 版本规划（下一版）

- `v0.2.0`：`script/s2_script.json` 定稿 + `s2-口播字幕稿.md`。
- `v0.3.0`：配音与时间轴（`timing_s2.json`、`narration_s2.mp3`）。
- `v0.4.0`：动画 `animation.html` + 分镜预览 `preview/`。
- `v1.0.0`：全链路发布（含成片渲染，mp4 + SRT 走 Release）。
