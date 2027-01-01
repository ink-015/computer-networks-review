# s2 · 第 4 章 网络层：数据平面

> **状态**：v1.0.0 · 已发布（讲稿 + 配音 + 动画 + 分镜预览齐备）｜ **规模**：20 场景 · 21:23（1283.6 s）· 5,969 字口播
> 音色：`zh-CN-YunxiNeural`（云希），速率 `+0%`，音高 `-10Hz` ｜ 版本记录：[CHANGELOG.md](CHANGELOG.md) ｜ 标签：`s2-v1.0.0`

---

## 1. 项目定位与范围

- **定位**：速通视频的第 2 个知识段（s2），对应教材**第 4 章 网络层：数据平面**。与 s1 **并列的独立项目**：自己的目录、稿件、脚本副本、README / CHANGELOG / 标签，**不引用也不修改 s1 的任何文件**（模板从 s1 复制后改名独立维护）。
- **覆盖内容**（手册 `review-ch4-6.html` 第 4 章，小节 4.1–4.9；另按 26 秋授课版补入虚电路 / 数据报专题）：
  转发与路由（数据平面 / 控制平面）→ 虚电路网络（三要素 / 三阶段 / 逐跳换号）→ 数据报网络与 8 项对比（含 MPLS 角标）→ 路由器内部（输入端口 / 交换结构 / 输出端口；排队与调度只做了解）→ IPv4 首部与分片三字段 → 分片计算（MTU 1500；MTU 1000 算例）→ IPv4 编址与有类编址 → 子网 / 掩码 / CIDR（含 192.168.1.130/26 与 /24 聚合两道算例）→ 最长前缀匹配（含查表算例）→ 子网划分计算（借 3 位 8 个子网全表）→ DHCP 四步 → NAT（含 NAT 表走一遭算例）→ IPv6 与隧道 → 广义转发 / OpenFlow 流表 → 第 4 章易混点。
- **考纲边界**：
  - `4.2.3–4.2.5`（输出端口 / 排队 / 调度）**只做了解**：2.4 场景末尾一句带过（FCFS / 优先级 / WFQ）；
  - `4.4.3` OpenFlow 具体例子 = 了解：2.15 明确标注「只做了解」，重点落在「匹配 + 动作」；
  - **虚电路与数据报网络需深入**：2.2、2.3 标 `重点深入`（该专题为第 6 版内容，由 26 秋授课版补入；第 7 版 4.1.2 只讲服务模型）；
  - 有类编址（A/B/C/D/E）只在 26 秋授课版出现，2.8 保留（考纲要求能判类别）。
- **不做什么**：不含第 4 章以外的内容；成片 mp4 由 `render.py` 生成并放 GitHub Release，不入库。

## 2. 目录结构

```
s2/
├── README.md                      # 本文件
├── CHANGELOG.md                   # 本段版本记录（只记 s2）
├── animation.html                 # 交互式动画成品页（20 场景，配音 / 字幕 / 可拖动进度条）
├── narration_s2.mp3               # 整段配音（21:23，96 kbps）
├── timing_s2.json                 # 时间轴：每场景 start / dur，每句 t / e / show
├── script/
│   ├── s2_plan.json               # 立项时的 20 场景分镜计划（来源 docs/outline.json，保留备查）
│   ├── s2_script.json             # 唯一内容源：20 场景 say / show / board / src / lv / sec + voice
│   ├── s2-口播字幕稿.md            # 人读版：口播稿 ↔ 字幕稿逐句对照（由 json 渲染）
│   └── build_script_doc.py        # json → md 渲染器
├── build_tts.py                   # edge-tts 逐场景合成（带 6 次重试）→ 句级时间轴 → 拼整段 mp3
├── build_animation.py             # scenes_all + 页面外壳 + 时间轴 → animation.html
├── kit.py                         # SVG 工具（T / TL / R / chip / panel / arrow_path / box / card / table / checks …）
├── scenes_all.py                  # 汇总 scenes_s2a / s2b / s2c 的 SCENES
├── scenes_s2a.py                  # 场景 2.1 / 2.2 / 2.3 / 2.4 / 2.6 / 2.7 / 2.7a
├── scenes_s2b.py                  # 场景 2.8 / 2.9 / 2.9a / 2.9b / 2.10 / 2.10a / 2.11
├── scenes_s2c.py                  # 场景 2.12 / 2.13 / 2.13a / 2.14 / 2.15 / 2.16
├── shell_head.html                # 页面外壳上半（样式 / defs / 背景 / 顶栏 / __SCENES__）
├── shell_tail.html                # 页面外壳下半（字幕条 / 进度条 / 播放器脚本）
├── preview.py                     # Playwright 取帧（逐场景 / #N / N:进度 / 全局秒）
├── build_storyboard.py            # 预览帧 → preview/index.html 分镜总览
├── render.py                      # 成片渲染：动画 + 配音 → render/s2.mp4（+ s2.srt），支持 --workers 并行
└── preview/
    ├── index.html                 # 分镜总览（20 张卡片）
    └── sc01_2.1.png … sc20_2.16.png   # 20 张场景收尾帧（1920×1080）
```

> `audio/`（逐场景 mp3 / wav 缓存与 `_scenes.json`、`s2_full.wav`）与 `render/`（帧与分段 mp4）均为可重建缓存，已在 `.gitignore` 中。

## 3. 文件用途

| 文件 | 作用 | 属于哪一步 |
|---|---|---|
| `script/s2_script.json` | **唯一内容源**：20 场景 × (`id` `t` `src` `lv` `sec` `say[]` `show[]` `board`) + 顶层 `voice` / `chars_per_sec` | 内容 |
| `script/s2-口播字幕稿.md` | 审稿用（只读产物；改内容改 json 后重跑 `script/build_script_doc.py`） | 内容 |
| `build_tts.py` | edge-tts 逐场景合成（`WordBoundary` 对齐句起点；单场景最多重试 6 次）→ wav 拼接 → `timing_s2.json` + `narration_s2.mp3`；按 `say` 判定缓存，`python build_tts.py 5` 只重做第 5 场景 | 配音 / 时间轴 |
| `timing_s2.json` / `narration_s2.mp3` | 时钟与整段配音，逐毫秒对齐（必须同一次 build_tts 生成） | 配音 / 时间轴 |
| `kit.py` | SVG 工具：s1 基础函数 + 本段新增 `box`（居中块）/ `card`（左色条卡片）/ `table`（表格）/ `checks` / `hlbox` / `tone` / `sbox` / `arr` / `lab` | 动画 |
| `scenes_s2a/b/c.py` | 20 个场景函数，各返回 `{static, items[, custom]}`；`items` 为 `(句索引, svg[, anim[, delay]])` | 动画 |
| `shell_head.html` / `shell_tail.html` / `build_animation.py` | 页面外壳与拼装器（与 s1 同款交互：点击播放、进度条拖动、键盘微调；`?capture=1` 截图模式） | 动画（模板） |
| `animation.html` | **最终交互页**（约 189 KB，单文件离线可用） | 成品 |
| `preview.py` / `build_storyboard.py` / `preview/` | 取帧 → 20 张分镜帧 → 卡片墙总览 | 预览 |
| `render.py` | 并行逐帧（JPEG → ffmpeg 分块编码 → concat → 合音轨）→ `render/s2.mp4` + `render/s2.srt`；`--workers` / `--fps` / `--crf` / `--scene N…` | 成片 |

## 4. 各成果之间的关系

```
script/s2_script.json（唯一内容源）
   ├─ script/build_script_doc.py ──▶ script/s2-口播字幕稿.md（人读）
   └─ build_tts.py（edge-tts 逐场景）──▶ timing_s2.json + narration_s2.mp3
                                              │
kit.py + scenes_s2a/b/c.py ─┐                 │
shell_head/tail.html ───────┼─ build_animation.py ◀─┘
                            └─▶ animation.html
                                   ├─ preview.py ──▶ preview/scNN_<id>.png ── build_storyboard.py ──▶ preview/index.html
                                   └─ render.py  ──▶ render/s2.mp4 + render/s2.srt（发 Release）
```

- **单一上游**：改内容只改 `script/s2_script.json` → `build_tts.py` → `build_animation.py` → `preview.py`（→ `build_storyboard.py`）。
- **时钟对齐**：`animation.html` 内 `TIMING` = `timing_s2.json` 裁剪版（`id/t/start/dur/sents{t,e,show}`）；`render.py` 按 `timing_s2.json` 的 `total` 逐帧推进。
- **渲染一致性**：`render.py` 用 `animation.html?capture=1`，与 `preview.py` 同一截图模式（滑块、气泡隐藏）。

## 5. 使用与构建

**依赖**：Python 3.10+；`edge-tts`；`imageio-ffmpeg`；`playwright`（本机 Edge，`channel='msedge'`）。

```bash
cd s2
python script/build_script_doc.py    # 可选：刷新人读稿
python build_tts.py                  # 配音 + 时间轴（缓存命中跳过；单场景重做：python build_tts.py 5）
python build_animation.py            # → animation.html
python preview.py                    # 20 张分镜帧（#N / N:0.5 / 300 三种参数）
python build_storyboard.py           # → preview/index.html
python render.py --workers 10        # 成片 → render/s2.mp4（+ s2.srt），渲染完自动清分块
```

**观看 / 操作**：与 s1 相同 —— 点画面播放 / 暂停；点击或拖动进度条跳转；悬停看时间；`←` `→` ±5 s（Shift ±30 s）；空格播放 / 暂停。

## 6. 场景一览（20 个）

| # | 场景 id | 标题 | 手册小节 | 层次 | 起始 | 时长 s |
|---:|---|---|---|---|---|---:|
| 01 | 2.1 | 转发 与 路由：数据平面 vs 控制平面 | 4.1 / 4.2 | 重点深入 | 0:00 | 53.9 |
| 02 | 2.2 | 虚电路网络：三要素、三阶段、逐跳换号 | 4.2 专题 | 重点深入 | 0:53 | 67.8 |
| 03 | 2.3 | 数据报网络 与 VC 对比 | 4.2 专题 | 重点深入 | 2:01 | 76.2 |
| 04 | 2.4 | 路由器内部：输入端口、交换结构、输出端口 | 4.3 | 考 / 了解 | 3:17 | 61.1 |
| 05 | 2.6 | IPv4 首部 与 分片三字段 | 4.4 | 考 | 4:18 | 73.8 |
| 06 | 2.7 | 分片计算：MTU 1500 手算一遍 | 4.4 | 考 | 5:32 | 82.8 |
| 07 | 2.7a | 例：MTU 1000 时分片三连 | 手册 4.4 | 考 | 6:55 | 52.2 |
| 08 | 2.8 | IPv4 编址 与 有类编址 | 4.5 | 考 | 7:47 | 76.2 |
| 09 | 2.9 | 子网、子网掩码 与 CIDR | 4.5 | 考 | 9:04 | 72.6 |
| 10 | 2.9a | 例：192.168.1.130/26 的网络地址与广播地址 | 手册 4.5 | 考 | 10:16 | 48.6 |
| 11 | 2.9b | 例：四条 /24 聚合成 CIDR 块 | 手册 4.5 | 考 | 11:05 | 47.7 |
| 12 | 2.10 | 最长前缀匹配：转发表查找 | 4.5 | 考 | 11:52 | 56.9 |
| 13 | 2.10a | 例：最长前缀匹配查一遍 | 手册 4.5 | 考 | 12:49 | 62.7 |
| 14 | 2.11 | 子网划分计算：借位、网络地址、广播地址 | 4.5 | 考 | 13:52 | 102.3 |
| 15 | 2.12 | DHCP：即插即用的四步 | 4.6 | 考 | 15:34 | 57.7 |
| 16 | 2.13 | NAT：私有地址如何上网 | 4.6 | 考 | 16:32 | 64.3 |
| 17 | 2.13a | 例：NAT 表跟着一个包走一遭 | 手册 4.6 | 考 | 17:36 | 50.8 |
| 18 | 2.14 | IPv6 与 隧道 | 4.7 | 考 | 18:27 | 60.5 |
| 19 | 2.15 | 广义转发：匹配 + 动作 与 OpenFlow 流表 | 4.4 | 考 | 19:28 | 63.9 |
| 20 | 2.16 | 第 4 章易混点 | 4.9 | 考 | 20:31 | 51.7 |
| | | **合计** | | | | **1283.6（21:23）** |

> 说明：编号沿用分镜大纲（大纲无 `2.5`），故 id 为 2.1–2.4、2.6–2.16，另含 5 个算例场景（2.7a / 2.9a / 2.9b / 2.10a / 2.13a）。

## 7. 约束与约定

- 改稿只改 `script/s2_script.json`；改完依次重跑 `build_tts.py` → `build_animation.py` → `preview.py` → `build_storyboard.py`（→ `render.py`）。
- `animation.html` 由 `build_animation.py` 覆盖生成，**不要手改**；场景元素出现时刻 = 该句起点 + `data-delay` + 1 s 渐入。
- 视觉规范沿用 s1：画布 1920×1080；舞台 `translate(0,270)`；字幕条 y 888–1006；进度条 y 1034；字幕每行 ≤ 44 全角单位。
- 本段与 s1 模板同源但**独立维护**：修 s2 的 `kit.py` / `shell_*.html` 不要去改 s1（反之亦然），需要时手工同步。

## 8. 变更记录

见 [CHANGELOG.md](CHANGELOG.md)（当前 `v1.0.0`）。仓库全局规范见 [../README.md](../README.md)。
