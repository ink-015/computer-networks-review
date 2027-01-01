# s2 变更记录（CHANGELOG）

> 本文件**只记录 s2 项目**（第 4 章 网络层：数据平面）的版本变更；其他段的改动不写入本文件。
> 版本号语义化：MAJOR = 交付形态变化，MINOR = 单场景 / 功能更新，PATCH = 勘误与修复。版本标签：`s2-vX.Y.Z`。

---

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
