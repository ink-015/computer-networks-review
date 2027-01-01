# s0 变更记录（开场 · 课程地图）

> 只记 s0 段的改动。格式：版本倒序，每条含日期 + `Added / Changed / Fixed / Removed`。

## [v1.0.0] - 2027-01-02

### Added
- 段脚手架（自 s1 模板复制并改名为 s0）：`kit.py`、`build_tts.py`、`build_animation.py`、`preview.py`、`build_storyboard.py`、`render.py`、`shell_head.html`、`shell_tail.html`、`script/build_script_doc.py`。
- 讲稿 `script/s0_script.json`：1 场景（0.1）6 句，196 字，层次「考」，`src` = 开场。
- 场景绘制 `scenes_s0.py` + `scenes_all.py`：标题卡、考纲范围条、五段路线图卡片（s1–s5）依次点亮、收尾建议条。
- 配音 `narration_s0.mp3` + 时间轴 `timing_s0.json`：实测 48.0 s（0.80 分），音色云希 `rate=+0%` `pitch=-10Hz`。
- 动画成品 `animation.html`（1 场景，含配音播放、字幕、可点击 / 拖动 / 键盘控制的进度条）。
- 分镜预览 `preview/sc01_0.1.png` + `preview/index.html`。
- 口播字幕稿 `script/s0-口播字幕稿.md`。
- 文档：`README.md`（定位 / 目录 / 构建 / 场景一览 / 约束）、本 `CHANGELOG.md`。

### Fixed
- 脚手架批量替换误伤 TTS 输出编码（`pcm_s16le` → `pcm_s26le` 等）：统一修正为 `pcm_s16le` 后重跑配音。
