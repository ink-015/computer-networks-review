# s1 · 第 3 章 UDP / TCP 补充（课程重点）

> **状态**：v1.0.1 · 已发布（动画 + 配音 + 分镜预览 + 渲染脚本齐备）｜ **规模**：19 场景 · 20:06（1206.1 s）· 5,846 字口播
> 音色：`zh-CN-YunxiNeural`（云希），速率 `+0%`，音高 `-10Hz` ｜ 版本记录：[CHANGELOG.md](CHANGELOG.md) ｜ 标签：`s1-v1.0.1`

---

## 1. 项目定位与范围

- **定位**：速通视频的第 1 个知识段（s1），把第 3 章传输层里「UDP / TCP 补充」的考试重点做成 **1920×1080 的可交互 SVG 动画讲解**（配配音、逐句字幕、可拖动进度条），既是可直接观看的成品，也是后续成片渲染的源。
- **覆盖内容**（依据复习手册《第 3 章 UDP/TCP 重点补充 v2》，手册小节 `1.1–6.4`）：
  UDP 首部与校验和（含手算例题）→ TCP 首部布局 → 六个标志位、序号 / 确认号（含推算例题）→ 序号空间四区间、MSS / MTU（含分段例题）→ 发送方三事件与重传场景 → 快速重传与 ACK 生成规则 → 流量控制（RcvBuffer / rwnd）→ rwnd 与 cwnd 取小（含例题）→ 三次握手 → 为什么不能只握两次 / 半开连接 → 四次挥手与 TIME_WAIT → AIMD 拥塞控制（含锯齿算例）→ 公平性与新算法（只做了解）→ 首部开销、端口速查、第 3 章易混点。
- **考纲口径**：除 `1.13`（公平性三前提与新算法）标注为 `了解` 外，其余 18 个场景均为 `考`（必讲）；例题场景（id 带 `a` 后缀）单独成场，配合算例讲透。
- **不做什么**：不含第 1、2 章内容（考纲已排除 1.2–1.7、2.3、2.5–2.7 等小节，见考纲对照手册）；成片由本段 `render.py` 渲染为 `render/s1.mp4`（不入库，放 GitHub Release）。

## 2. 目录结构

```
s1/
├── README.md                      # 本文件
├── CHANGELOG.md                   # 本段版本记录（只记 s1）
├── animation.html                 # 交互式动画成品页（19 场景，带配音 / 字幕 / 可拖动进度条）
├── narration_s1.mp3               # 整段配音（20:06，96 kbps，14.5 MB）
├── timing_s1.json                 # 时间轴：每场景 start / dur，每句 t / e / show
├── script/
│   ├── s1_script.json             # 唯一内容源：19 场景的 say / show / board / src / lv / sec + voice
│   ├── s1-口播字幕稿.md            # 人读版：口播稿与字幕稿逐句对照表（由 json 渲染）
│   └── build_script_doc.py        # json → md 渲染器
├── build_tts.py                   # edge-tts 逐场景合成 → 句级时间轴 → 拼整段 mp3
├── build_animation.py             # 场景库 + 页面外壳 + 时间轴 → animation.html
├── kit.py                         # SVG 绘图工具函数（T / TL / R / chip / badge / panel / arrow_path …）
├── scenes_a.py                    # 场景 1.1 / 1.2 / 1.2a
├── scenes_b.py                    # 场景 1.3 / 1.4 / 1.4a
├── scenes_c.py                    # 场景 1.5 / 1.5a / 1.6 / 1.7
├── scenes_d.py                    # 场景 1.8 / 1.8a / 1.9 / 1.10（含箭头绘制 DRAW_JS 等公共 JS 片段）
├── scenes_e.py                    # 场景 1.11 / 1.12 / 1.12a / 1.13 / 1.14
├── shell_head.html                # 页面外壳上半：样式 / defs / 背景 / 顶栏 / __SCENES__ 占位
├── shell_tail.html                # 页面外壳下半：字幕条 / 进度条 / 播放器脚本（含拖动、键盘）
├── preview.py                     # Playwright 取帧（逐场景 1 帧，可指定场景 / 秒数）
├── build_storyboard.py            # 预览帧 → preview/index.html 分镜总览
├── render.py                      # 成片渲染（无头 Edge 逐帧 + ffmpeg 分块编码 + 合音轨 + SRT）
└── preview/
    ├── index.html                 # 分镜总览（19 张卡片 + 交互提示）
    └── sc01_1.1.png … sc19_1.14.png   # 19 张场景收尾帧（1920×1080）
```

> `audio/`（逐场景 mp3 / wav 缓存 + `_scenes.json` + `s1_full.wav`）由 `build_tts.py` 生成，已在 `.gitignore` 中，不入库。

## 3. 文件用途

| 文件 | 作用 | 属于哪一步 |
|---|---|---|
| `script/s1_script.json` | **唯一内容源**。19 个场景，每场景：`id`、`t`（标题）、`src`（手册小节）、`lv`（层次）、`sec`（分镜预算秒）、`say[]`（口播）、`show[]`（字幕，与 say 逐句对应）、`board`（画面要点）；顶层 `voice` / `chars_per_sec` | 内容 |
| `script/build_script_doc.py` | 把 `s1_script.json` 渲染成 `s1-口播字幕稿.md`（逐场景表格，口播稿 ↔ 字幕稿对照） | 内容 → 人读稿 |
| `script/s1-口播字幕稿.md` | 审稿 / 改稿时看的人读版本（只读产物，不手改；改内容改 json） | 内容 |
| `build_tts.py` | 逐场景用 edge-tts 合成（`WordBoundary` 对齐句起点）→ 解码 44.1 kHz 单声道 wav → 加 LEAD 0.45 s / TAIL 0.70 s 静音 → 拼整段 → 输出 `timing_s1.json` + `narration_s1.mp3`。支持缓存（按 `say` 文本判定）、`build_tts.py 3`（只重做第 3 场景）、`--force` | 配音 / 时间轴 |
| `timing_s1.json` | 时间轴（动画的时钟）：`total`、每场景 `start/dur`、每句 `t/e/show`（场景内相对秒） | 配音 / 时间轴 |
| `narration_s1.mp3` | 整段配音，与 `timing_s1.json` 逐毫秒对齐 | 配音 / 时间轴 |
| `kit.py` | SVG 绘制工具：`T`（文本）、`TL`（多行）、`R`（矩形）、`chip`（胶囊）、`badge`、`panel`、`arrow_path`（带正确三角形箭头的连线）、`num` 等 + 配色常量 | 动画 |
| `scenes_a~e.py` | 19 个场景函数：每个函数返回 `{static, items, custom}`。`items` 为 `(句索引, svg[, anim[, delay]])`，元素出现时刻 = 该场景该句起点 + 1 s；`custom(lt, S, t)` 为场景内自定义 JS 动画（如箭头描线 `DRAW_JS`、水位、状态 pill 切换）。公共辅助在 `scenes_d.py` 导出（`darrow` / `DRAW_JS`） | 动画 |
| `shell_head.html` | 页面外壳：CSS、`<defs>`（阴影、渐变、点阵）、背景、顶栏、`__SCENES__` 占位 | 动画（模板） |
| `shell_tail.html` | 页面外壳：字幕条 `#subbar`/`#subs`、进度条 `#seek`（底线 / 填充 / 滑块 / 悬停时间气泡）、播放器脚本（`TIMING` / `CUSTOM` / `setTime` / 字幕换行 `wrapShow` / 音频与拖动 / 键盘） | 动画（模板） |
| `build_animation.py` | 读取 `timing_s1.json`，把每个场景函数 + `shell_head.html` + `shell_tail.html` 拼成单文件 `animation.html`（内联全部样式、数据、脚本） | 动画 |
| `animation.html` | **最终交互动画页**（约 160 KB，单文件、离线可用）：`window.setTime(t)` 驱动；`?capture=1` 为渲染模式（隐藏滑块、不自动播音）；直接打开则点画面播放 | 成品 |
| `preview.py` | Playwright（本机 Edge，`channel='msedge'`）打开 `animation.html?capture=1` 逐帧截图。默认每个场景取「末句口播 + 2.2 s」的一帧；`python preview.py "#7"` 取第 7 场景收尾帧；`python preview.py 7:0.5` 取第 7 场景 50% 进度；`python preview.py 300` 取全局 300 s | 预览 |
| `preview/sc*.png` | 19 张 1920×1080 分镜帧（每个场景各一张，全部元素已出现的状态） | 预览 |
| `build_storyboard.py` | 读 `timing_s1.json` + `s1_script.json`，生成 `preview/index.html` 卡片墙（序号 / 标题 / 小节 / 层次 / 起止时间 + 帧图） | 分镜总览 |
| `preview/index.html` | 分镜总览页（浏览 / 验收用） | 分镜总览 |

## 4. 各成果之间的关系

```
script/s1_script.json（唯一内容源）
   ├─ script/build_script_doc.py ──▶ script/s1-口播字幕稿.md（人读）
   └─ build_tts.py（edge-tts 逐场景；缓存 audio/）──▶ timing_s1.json + narration_s1.mp3
                                                          │
kit.py + scenes_a~e.py ─┐                                 │
shell_head.html + shell_tail.html ── build_animation.py ◀─┘（同时合并场景代码）
                                          │
                                          ▼
                                     animation.html
                                          ├─ preview.py ──▶ preview/scNN_<id>.png ── build_storyboard.py ──▶ preview/index.html
                                          └─ render.py ──▶ render/s1.mp4 + s1.srt（成片，不入库 / 走 Release）
```

- **单一上游**：内容只认 `script/s1_script.json`；字幕、配音、时间轴、动画全部由它派生。改文案 → 改 json → 重跑 `build_tts.py`（只重合改动场景）→ `build_animation.py` → `preview.py`。
- **时钟对齐**：`animation.html` 里的 `TIMING` 就是 `timing_s1.json` 的裁剪版（只留 `id/t/start/dur/sents{t,e,show}`）；`narration_s1.mp3` 的时长 = `TIMING.total`（1206.06 s），两者必须同一次 `build_tts.py` 生成，不能混用新旧版本。
- **预览可追溯**：`preview/index.html` 里的每张卡片 = `timing_s1.json` 中该场景的元信息 + 同名 png，png 由 `preview.py` 按 `timing_s1.json` 的时间点截出。

## 5. 使用与构建

**依赖**：Python 3.10+；`edge-tts`（配音，需联网）；`imageio-ffmpeg`（自带 ffmpeg，解码 / 编码 mp3）；`playwright`（取帧，用本机 Edge 的 `channel='msedge'`，无需 `playwright install` 下载浏览器）。

```bash
cd s1

# 1) 改稿后重生成人读稿（可选）
python script/build_script_doc.py

# 2) 配音 + 时间轴（缓存命中则跳过；只改了一个场景可用场景号：python build_tts.py 3；全量重做加 --force）
python build_tts.py

# 3) 重新生成动画页
python build_animation.py

# 4) 取 19 张分镜帧（或：#7 第 7 场景收尾帧 / 7:0.5 第 7 场景 50% / 300 全局 300 秒）
python preview.py

# 5) 重生成分镜总览页
python build_storyboard.py

# 6) 渲染成片（24 fps / H.264 CRF20 / AAC 128k → render/s1.mp4 + s1.srt；--workers 默认 min(10, 核数-2)）
python render.py --workers 10
python render.py --scene 1          # 只渲第 1 个场景（试片）
```

**观看**：浏览器直接打开 `animation.html`（离线可用）。操作：

| 操作 | 效果 |
|---|---|
| 点击画面 | 播放 / 暂停（`narration_s1.mp3` 配音 + 逐句字幕） |
| 点击 / 拖动底部进度条 | 跳转到对应时刻；拖动时显示时间气泡，松手后若原在播放则继续播 |
| 鼠标悬停进度条 | 显示该位置的时间提示（`mm:ss`） |
| `←` / `→` | 跳 ±5 s（按住 `Shift` 为 ±30 s） |
| `空格` | 播放 / 暂停 |

## 6. 场景一览（19 个）

| # | 场景 id | 标题 | 手册小节 | 层次 | 起始 | 时长 s |
|---:|---|---|---|---|---|---:|
| 01 | 1.1 | UDP 首部：8 个字节只有四样东西 | UDP 1.1 | 考 | 0:00 | 59.9 |
| 02 | 1.2 | UDP 校验和：端到端、含伪首部 | UDP 1.2 / 1.3 | 考 | 0:59 | 71.3 |
| 03 | 1.2a | 例：UDP 校验和手算一遍 | 补充 1.3 | 考 | 2:11 | 72.8 |
| 04 | 1.3 | TCP 报文段首部布局（20 字节起） | TCP 2.1 | 考 | 3:23 | 71.0 |
| 05 | 1.4 | 六个标志位与序号 / 确认号 | TCP 2.2 / 2.3 | 考 | 4:34 | 64.0 |
| 06 | 1.4a | 例：序号、确认号怎么推 | 补充 2.3 | 考 | 5:38 | 50.7 |
| 07 | 1.5 | 序号空间四区间 与 MSS / MTU | TCP 2.4 / 2.5 | 考 | 6:29 | 63.1 |
| 08 | 1.5a | 例：MTU 1500 时的 MSS 与分段数 | 补充 2.5 | 考 | 7:32 | 43.9 |
| 09 | 1.6 | 发送方三类事件 与 三个重传场景 | TCP 3.1 / 3.2 | 考 | 8:16 | 90.5 |
| 10 | 1.7 | 快速重传 与 接收方 ACK 生成 | TCP 3.3 / 3.4 | 考 | 9:47 | 59.8 |
| 11 | 1.8 | 流量控制：让接收方别被淹 | TCP 4.1–4.3 | 考 | 10:46 | 65.6 |
| 12 | 1.8a | 例：发送窗口 = min(cwnd, rwnd) | 补充 4.3 / 6.1 | 考 | 11:52 | 50.3 |
| 13 | 1.9 | 三次握手（逐段拆解） | TCP 5.5 | 考 | 12:42 | 76.5 |
| 14 | 1.10 | 为什么不能只握两次？半开连接 | TCP 5.3 / 5.4 | 考 | 13:59 | 50.2 |
| 15 | 1.11 | 四次挥手 与 TIME_WAIT | TCP 5.5 | 考 | 14:49 | 51.1 |
| 16 | 1.12 | 拥塞控制：AIMD 状态机 | TCP 6.1 / 6.2 | 考 | 15:40 | 85.7 |
| 17 | 1.12a | 例：AIMD 锯齿算一遍 | 补充 6.2 | 考 | 17:06 | 62.0 |
| 18 | 1.13 | 公平性三前提 与 新算法了解 | TCP 6.3 / 6.4 | 了解 | 18:08 | 56.4 |
| 19 | 1.14 | 首部开销、端口速查 与 第 3 章易混点 | v2 新增 / 易混点 | 考 | 19:04 | 61.4 |
| | | **合计** | | | | **1206.1（20:06）** |

> 注：场景 `1.2a` 中第三个 16 位字 `0x0100` 已注明来源为「UDP 首部长度字段 = 256 字节」，并在画面标注「真实校验和还含伪首部与全部数据，本题只取首部三字练流程」。

## 7. 约束与约定

- **内容改稿只改 `script/s1_script.json`**，改完必须依次重跑 `build_tts.py` → `build_animation.py` → `preview.py`（→ `build_storyboard.py`）；只改 `say` 的标点 / 空格也会触发该场景重合成。
- 动画元素出现时刻 = 该场景该句的句起点 `S[data-at]` + `data-delay` + 1 s 的渐入（`paintItem`），**不要手改 `animation.html`**（会被 `build_animation.py` 覆盖）。
- 视觉规范：画布 1920×1080；舞台 `translate(0,270)`（可视 270–810）；字幕条 y 888–1006；进度条 y 1034；字号规范见 `shell_tail.html`（`wrapShow` 每行最多 44 全角单位，1/2/3 行自动切换字号）。
- `preview.py` 为截图模式（`?capture=1`）：滑块与时间气泡隐藏、不自动播音，保证帧面干净。
- 大文件：`narration_s1.mp3`（14.5 MB）直接入库；成片 mp4（渲染后 > 50 MB）走 GitHub Release 附件，不入库。

## 8. 变更记录

见 [CHANGELOG.md](CHANGELOG.md)（当前 `v1.0.1` · 2027-01-02）。仓库全局规范见 [../README.md](../README.md)。
