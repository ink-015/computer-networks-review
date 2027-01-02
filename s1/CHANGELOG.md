# s1 变更记录（CHANGELOG）

> 本文件**只记录 s1 项目**（第 3 章 UDP / TCP 补充）的版本变更，格式参照 [Keep a Changelog](https://keepachangelog.com/)，版本号语义化：MAJOR = 交付形态变化，MINOR = 单场景 / 功能更新，PATCH = 勘误与修复。
> 版本标签：`s1-vX.Y.Z`（仅指向 s1 的提交）。其他段的改动不写入本文件。

---

## [v1.0.1] - 2027-01-02

### Added
- 补齐 `render.py`（与 s2–s5 同款：无头 Edge 逐帧 `setTime` → JPEG `image2pipe` → ffmpeg 分块 libx264（`crf 20`、`yuv420p` tv range、24 fps）→ concat 无损拼接 → 合 `narration_s1.mp3`（AAC 128k）→ `render/s1.mp4` + `render/s1.srt`；`--workers / --fps / --crf / --chunk / --scene / --keep / --no-mux`）。
- README：目录结构、成果关系图、构建步骤补上 `render.py` 与成片说明。

### Changed
- README 状态与版本号 → `v1.0.1`；「不做什么」不再写「不做完整渲染成片」。

---

## [v1.0.0] - 2027-01-02

首个发布版：s1 全链路齐备（讲稿 → 配音 → 时间轴 → 动画 → 分镜预览），并收入 monorepo。

### Added
- 目录结构按「段项目」整理为 `s1/`：`script/`（讲稿）、根目录（构建脚本 + 产物）、`preview/`（分镜帧与总览）。
- `script/s1_script.json`：19 个场景的唯一内容源（`say` 口播 / `show` 字幕 / `board` 画面要点 / `src` 手册小节 / `lv` 层次 / `sec` 分镜预算），音色 `zh-CN-YunxiNeural` `+0%` `-10Hz`。
- `script/s1-口播字幕稿.md` + `script/build_script_doc.py`：口播稿 / 字幕稿逐句对照的可读版与渲染器。
- `build_tts.py`：edge-tts 逐场景合成（`WordBoundary` 对齐句起点）→ wav 拼接 → `timing_s1.json` + `narration_s1.mp3`（20:06，96 kbps，14.5 MB）；按 `say` 文本判定缓存，支持按场景号重做。
- `kit.py` + `scenes_a.py` ~ `scenes_e.py`：19 个场景的 SVG 生成函数（含例题场景 1.2a / 1.4a / 1.5a / 1.8a / 1.12a）。
- `shell_head.html` / `shell_tail.html` + `build_animation.py`：页面外壳（含 `?capture=1` 渲染模式）+ 生成 `animation.html`（约 160 KB，单文件离线可用）。
- 播放交互（`shell_tail.html`）：
  - 点击画面播放 / 暂停；底部进度条可**点击或拖动跳转**（拖动时暂停、松手按原状态续播，带时间气泡 `mm:ss`、悬停预览、滑块）；
  - 键盘：`空格` 播放 / 暂停，`←` / `→` ±5 s，`Shift+←/→` ±30 s；
  - 字幕自动换行（每行 ≤ 44 全角单位，1/2/3 行自适应字号）。
- `preview.py`（Playwright + 本机 Edge 逐场景取帧，支持 `#N` / `N:进度` / 全局秒三种参数）。
- `preview/sc01_1.1.png` … `sc19_1.14.png`（19 帧 × 1920×1080）+ `build_storyboard.py` → `preview/index.html` 分镜总览。
- `README.md`（本段说明：定位 / 结构 / 文件用途 / 成果关系 / 构建 / 场景一览 / 约束）与 `CHANGELOG.md`。

### Changed
- 讲稿路径适配新目录：`build_tts.py` 读取 `s1/script/s1_script.json`（原为 `../script/`）。
- `build_storyboard.py`：标题、场景数、总字数改为从 `timing_s1.json` + `s1_script.json` 计算，不再写死「19 个场景 / 19,6xx 字」。

### Fixed（开发期，随 v1.0.0 一并纳入）
- `DRAW_JS` 里 `S[a[1]]` 重复索引（传参已是秒值）导致 1.11 后两条挥手箭头不显示。
- `kit.arrow_path` 箭头三角两顶点误用 `by`（应为 `bx`），所有水平箭头呈细长楔形。
- 1.1 高亮框溢出压到相邻格；1.4 / 1.4a / 1.7 的 ack 标签与箭头过近；1.8 量杯标题被卡片遮挡；1.10 胶囊越界；1.12 / 1.12a 图注与曲线标注叠字；1.14 端口区拥挤。
- 1.2a（例：UDP 校验和手算）：补明第三个 16 位字 `0x0100` 的来源（UDP 首部长度字段 = 256 字节），竖式旁加溯源标注 + 蓝底说明「真实校验和还含伪首部 + 全部数据，本题只取首部三字练流程」，并改写第 1 句口播与字幕。

### 开发期记录（2027-01-01，未单独打 tag）
- 确定音色（`docs/sample-tcp-handshake/` 音色试听对比），云希 `-10Hz` 定稿；60 秒握手样片跑通「SVG + edge-tts + Playwright + ffmpeg」管线。
- 完成全片 67 场景分镜大纲（`docs/outline.json`），s1 定 19 场景。
- 完成 s1 全部讲稿、配音（首版 19:56）、动画与预览；逐帧验收并修复上列版式问题。

---

## 版本规划（下一版）

- `v1.1.0`：`render.py` 逐帧渲染 + 与 `narration_s1.mp3` 合流成片（mp4 + SRT，发布到 GitHub Release）；如有内容修订同步升 MINOR。
- `vX.Y.Z`（PATCH）：仅文案勘误、版式微调、脚本修复，不改变场景集合与成片形态。
