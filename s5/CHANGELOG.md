# s5 变更记录（收尾 · 复习地图）

> 只记 s5 段的改动。格式：版本倒序，每条含日期 + `Added / Changed / Fixed / Removed`。

## [v1.0.0] - 2027-01-02

### Added
- 段脚手架（承接 s1 模板，段名改 s5）：`kit.py`、`build_tts.py`、`build_animation.py`、`preview.py`、`build_storyboard.py`、`render.py`、`shell_head.html`、`shell_tail.html`、`script/build_script_doc.py`。
- 讲稿 `script/s5_script.json`：1 场景（5.1「收尾：复习地图」）8 句 / 249 字，`say` 与 `show` 逐句对应；层次 `考`、`src` = 收尾、`sec` = 68。
- 场景绘制 `scenes_s5.py` + `scenes_all.py`：
  - 五段路线行（`SEGS` 表 + `route_row()`）：s1–s5 五张带 ✓ 的卡片，含各段章节 / 时长 / 场景信息；
  - 逐句描边高亮（`glow(i)`）：第 2–4 句依次点亮 s1 → s2/s3 → s4；
  - 三张计算点卡（`CARDS` 表 + `card_shell()` / `card_body()`）：分片（3980 B + MTU 1500 → 1480/1480/1020）、子网与 CIDR（/26 三件套、192.168.1.130/26）、CRC 模 2 除法（D=101110、G=1001 → R=011 → 101110011）；
  - 考前清单（`checklist()`：3 个勾选项 + 考试范围 chip）与祝福横幅（`banner()`）。
- 配音 `narration_s5.mp3`（720 KB）+ 时间轴 `timing_s5.json`：实测 61.3 s（1:01），8 句起点 0.55 / 7.42 / 15.44 / 24.88 / 34.55 / 41.84 / 50.86 / 57.30 s。
- 动画成品 `animation.html`（23.3 KB，1 场景；播放 / 字幕 / 可点击·拖动·键盘控制的进度条）。
- 分镜预览 `preview/sc01_5.1.png` + `preview/index.html`。
- 口播字幕稿 `script/s5-口播字幕稿.md`（22 行）。
- 文档：`README.md`（定位 / 目录 / 画面构成 / 构建 / 场景一览 / 约束）、本 `CHANGELOG.md`。

### Note
- 收尾段不引入新知识点，算例数字与 s2（分片 / 子网）、s4（CRC）正文保持一致，便于前后对照。
