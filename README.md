# 计算机网络复习 · 速通视频 Monorepo

> **单仓多项目（monorepo）**：按视频分段组织，每一段 `sN/` 是一个**自包含、独立版本、独立文档**的子项目。
> 本仓库收「速通视频」流水线的全部规划文档与分阶段成果（稿件 → 配音 → SVG 动画 → 分镜预览）；课件原件、复习手册 PDF 等另行存放，不在此仓库内。

---

## 1. 仓库定位

- **做什么**：服务《计算机网络：自顶向下方法》期末复习，把复习手册里的考点做成 **1920×1080 的 SVG 动画讲解视频**（云希配音 + 逐句字幕 + 可交互播放页），同时保留**全流程可复现的源码**。
- **技术路线（0 积分）**：`讲稿 JSON` → `edge-tts 逐场景合成配音` → `timing_*.json 句级时间轴` → `纯 SVG/HTML 动画（window.setTime(t) 驱动）` → `Playwright 逐帧` → `ffmpeg 合成 mp4`。
- **组织方式**：一个分段 = 一个独立项目 = 一个 `sN/` 目录。各段有自己的稿子、脚本、**README**、**CHANGELOG**、**版本标签**；**段与段之间零依赖**（不跨目录 import、不跨目录读文件）。
- **范围口径**：只考教材前六章；重点必讲透、必要时配例题，不卡死时长。音色全片统一 `zh-CN-YunxiNeural`，速率 `+0%`，音高 `-10Hz`。

## 2. 各段状态总览

| 段 | 主题 | 场景数 | 时长 | 状态 | 版本标签 | 目录 |
|---|---|---:|---:|---|---|---|
| s0 | 开场（考纲范围 + 全片路线图） | 1 | **0:48** | **已发布**（动画 + 配音 + 预览） | `s0-v1.0.0` | [`s0/`](s0/) |
| s1 | 第 3 章 UDP / TCP 补充（课程重点） | 19 | **20:06** | **已发布**（动画 + 配音 + 预览 + 渲染脚本） | `s1-v1.0.1` | [`s1/`](s1/) |
| s2 | 第 4 章 网络层：数据平面 | 20 | **21:23** | **已发布**（动画 + 配音 + 预览） | `s2-v1.0.0` | [`s2/`](s2/) |
| s3 | 第 5 章 网络层：控制平面 | 12 | **14:20** | **已发布**（动画 + 配音 + 预览） | `s3-v1.0.0` | [`s3/`](s3/) |
| s4 | 第 6 章 链路层与局域网 | 14 | **18:30** | **已发布**（动画 + 配音 + 预览） | `s4-v1.0.0` | [`s4/`](s4/) |
| s5 | 收尾（复习地图） | 1 | **1:01** | **已发布**（动画 + 配音 + 预览） | `s5-v1.0.0` | [`s5/`](s5/) |

**状态口径**（只前进，不回退）：`未立项` → `已立项`（README + CHANGELOG + 分镜计划）→ `稿定`（`sN_script.json` 定稿）→ `已配音`（`timing_sN.json` + `narration_sN.mp3`）→ `已出动画`（`animation.html` + 预览帧）→ `已发布`（打 `sN-vX.Y.Z` 标签）。

### 成片（2027-01-02）

- 六段均已用各段 `render.py`（无头 Edge 逐帧 + ffmpeg 分块 libx264 CRF20 / `yuv420p` tv range / 24 fps，AAC 128k）渲染为 `sN/render/sN.mp4` + `sN.srt`（`s*/render/` 已忽略，不入库）。
- 已按 **s0 → s1 → s2 → s3 → s4 → s5** 以 concat demuxer `-c copy` 无损拼接为总片：`速通视频/计算机网络期末速通-总片.mp4`（**01:16:09.77** / 109,674 帧 / 1920×1080 / 415 MB，`-movflags +faststart`），全片解码检查零错误。
- 合并字幕：`速通视频/计算机网络期末速通-总片.srt`（561 条，六段时码按各段时长偏移后重编号）。
- 单段时长：s0 0:48 ｜ s1 20:06 ｜ s2 21:24 ｜ s3 14:20 ｜ s4 18:31 ｜ s5 1:01（合计 76:10）。

## 3. 目录结构

```
computer-networks-review/
├── README.md                    # 本文件：全局定位、结构、命名、管理规则、隔离要求
├── CHANGELOG.md                 # 仓库级变更（只记 root / docs 级改动；段内改动在 sN/CHANGELOG.md）
├── .gitignore / .gitattributes
├── docs/                        # 共享规划区（不属于任何一段）
│   ├── outline.json             #   全片 67 场景结构化大纲（meta + segments）
│   ├── 分镜大纲.md               #   同上，可读表格版
│   └── sample-tcp-handshake/    #   流程验证样片（60 s 握手）+ 音色试听 + render.py
│
├── s0/                          # 开场（占位，未立项）
│   └── README.md
├── s1/                          # 项目 s1 · 第 3 章 UDP / TCP 补充（v1.0.0 已发布）
│   ├── README.md                #   本段说明：内容 / 结构 / 文件用途 / 成果关系 / 构建
│   ├── CHANGELOG.md             #   本段版本记录（只记 s1）
│   ├── animation.html           #   交互式动画成品页（19 场景，带配音 / 字幕 / 可拖进度条）
│   ├── narration_s1.mp3         #   整段配音（20:06，96 kbps）
│   ├── timing_s1.json           #   时间轴：每场景 start/dur，每句 t/e/show
│   ├── script/
│   │   ├── s1_script.json       #   唯一内容源：say / show / board / src / lv / sec
│   │   ├── s1-口播字幕稿.md      #   human 可读稿（由 json 渲染）
│   │   └── build_script_doc.py  #   json → md 渲染器
│   ├── build_tts.py             #   edge-tts 配音 + 句级时间轴 + 拼整段
│   ├── build_animation.py       #   场景库 + 模板 + 时间轴 → animation.html
│   ├── kit.py                   #   SVG 绘图工具函数
│   ├── scenes_a~e.py            #   19 个场景的 SVG 生成函数
│   ├── shell_head.html / shell_tail.html   # 页面外壳（背景/顶栏 + 字幕条/进度条/播放器）
│   ├── preview.py               #   Playwright 逐场景取帧
│   ├── build_storyboard.py      #   预览帧 → preview/index.html 分镜总览
│   └── preview/
│       ├── index.html           #   分镜总览（19 张卡片）
│       └── scNN_<id>.png        #   19 张场景收尾帧
├── s2/                          # 项目 s2 · 第 4 章 网络层：数据平面（v0.1.0 已立项）
│   ├── README.md
│   ├── CHANGELOG.md
│   └── script/s2_plan.json      #   分镜计划（20 场景，自 docs/outline.json 拆出）
├── s3/  README.md               # 占位，未立项
├── s4/  README.md               # 已发布（第 6 章 链路层）
└── s5/  README.md               # 已发布（收尾 · 复习地图）
```

> 段内 `audio/`（逐场景合成音频 + wav 缓存）与 `render/frames/`（逐帧 PNG）**不入库**，由脚本重建；缺了它们随时可按下文命令再生。

## 4. 命名规范

### 4.1 段与场景

| 对象 | 规范 | 示例 |
|---|---|---|
| 段目录 | `sN/`，N 为段号（`s0` 开场，`s1`–`s4` 知识段，`s5` 收尾）；目录名只写段号，主题写在段 README | `s1/`、`s2/` |
| 场景 id | `段号.序号`；同一小节后追加的**例题**场景用字母后缀，不重排既有编号 | `1.7`、`1.12a`、`2.9b` |
| 层次标签 `lv` | `考`（必讲）/ `重点深入`（重点、放慢讲深）/ `需了解` / `了解`（不考，一句带过） | — |
| 手册定位 `src` | 复习手册小节号（UDP/TCP 补充 `1.1–6.4`；4–6 章手册 `4.1–6.8`；例题写「补充 x.x」/「手册 x.x」） | `TCP 3.3 / 3.4` |

### 4.2 段内文件（所有段统一）

| 类别 | 命名 | s1 实例 |
|---|---|---|
| 讲稿 | `script/sN_script.json` | `script/s1_script.json` |
| 讲稿可读版 | `script/sN-口播字幕稿.md` | `script/s1-口播字幕稿.md` |
| 讲稿渲染器 | `script/build_script_doc.py`（每段自带一份副本） | 同 |
| 时间轴 | `timing_sN.json` | `timing_s1.json` |
| 整段配音 | `narration_sN.mp3` | `narration_s1.mp3` |
| 配音脚本 | `build_tts.py` | 同 |
| 场景库 | `scenes_*.py`（按字母分组） | `scenes_a.py` … `scenes_e.py` |
| 绘图工具 | `kit.py` | 同 |
| 页面外壳 | `shell_head.html`、`shell_tail.html` | 同 |
| 动画产物 | `animation.html` | 同 |
| 预览帧 | `preview/scNN_<场景id>.png`（NN 为场景在**段内**的 2 位序号） | `preview/sc07_1.5.png` |
| 预览取帧 / 总览 | `preview.py`、`build_storyboard.py`、`preview/index.html` | 同 |
| 文档 | `README.md`、`CHANGELOG.md` | 同 |

> 硬约定：**文件名里的 `sN` 必须与本段目录名一致**；`s1/` 里不得出现 `s2_...` 的命名，反之亦然。

### 4.3 提交与标签

| 项 | 规范 |
|---|---|
| 提交信息 | `<前缀>: <一句话>`；前缀 ∈ `root`、`docs`、`s0`…`s5`。例：`s2: 新增 2.2 虚电路口播稿` |
| 版本标签 | `sN-vX.Y.Z`（annotated tag），如 `s1-v1.0.0`、`s2-v0.1.0` |
| 分支 | `main` 为发布线；某段并行试验用 `sN/<主题>`（如 `s2/draft`），合入后删除 |
| 版本号 | MAJOR=交付形态变化（成片 / 结构重排 / 场景增删）；MINOR=单场景新增或重做、功能更新；PATCH=勘误、排版、bug 修复 |

## 5. 每段（项目）的管理规则

1. **自包含**：该段所有输入、脚本、产物都在 `sN/` 内，路径全部相对本段目录（`HERE = dirname(__file__)`）。单独打包或删除 `sN/` 不影响其他段。
2. **README 必备七节**：① 定位与范围（含考纲边界）② 目录结构 ③ 文件用途表 ④ 成果关系图（流水线）⑤ 使用 / 构建命令 ⑥ 场景一览 ⑦ 变更记录链接。样板见 [`s1/README.md`](s1/README.md)。
3. **CHANGELOG 必备**：只记本段，按版本倒序，每条含日期 + `Added / Changed / Fixed / Removed`，与 README 状态、版本标签三处保持一致。
4. **固定流水线**（顺序不可跳）：
   `script/sN_script.json` →（`build_tts.py`）→ `timing_sN.json` + `narration_sN.mp3` →（`build_animation.py`）→ `animation.html` →（`preview.py`）→ `preview/*.png` →（`build_storyboard.py`）→ `preview/index.html`。
   改 `say` 必须重跑 `build_tts.py`（缓存按 `say` 文本判定，只重合成改动过的场景）再 `build_animation.py`，否则画面与配音错位。
5. **交付达标线（DoD）**：`animation.html` 无 console 报错；`preview.py` 逐场景取帧逐张看过；README / CHANGELOG 已同步；打 `sN-vX.Y.Z` 标签。
6. **共享规划**：`docs/outline.json`、`docs/分镜大纲.md` 是全片 67 场景规划，仅作参考；**实现以各段 `sN_script.json` 为准**。大纲与实现不一致时不回写大纲（除非专门做 `docs:` 提交统一修订）。
7. **不入库的缓存**：`s*/audio/`、`s*/render/frames/`、`__pycache__/` 均在 `.gitignore` 中，按段 README 的命令可重建。

## 6. 版本迭代隔离要求（硬规则）

1. **一次提交只属于一个项目**：一个提交里不得同时出现两个段目录的改动；跨段改动必须拆成多个提交。
2. **前缀即归属**：`s1:` 开头的提交只改 `s1/`；`s2:` 只改 `s2/`；`docs:` 只改 `docs/`；`root:` 只改根文件。提交前用 `git diff --cached --name-only` 自查。
3. **文档不串段**：`s1/CHANGELOG.md` 只写 s1 的变更；根 `CHANGELOG.md` 只写仓库级（root / docs）变更；段 README 不记录其他段进度。
4. **标签只打自己段**：`sN-vX.Y.Z` 指向的提交必须是仅含该段改动的 `sN:` 提交。
5. **代码不跨段引用**：s2 不得 `import` s1 的模块、不得读取 s1 的文件。公共模板（`kit.py`、`shell_*.html`、`build_animation.py`、`build_tts.py`、`preview.py`、`build_storyboard.py`、`script/build_script_doc.py`）**按段复制、各自维护，允许分叉**。若日后抽公共库，须单独 `root:` 提交，并在本 README 记录迁移映射。
6. **回滚按段**：回退某段只用 `git revert` / `git checkout <tag> -- sN/` 针对该段路径，不影响其他段。
7. **大文件**：`narration_sN.mp3`、预览 PNG 直接入库（单文件 < 50 MB）；超过 50 MB 的成片 mp4 走 GitHub Release 附件（或 Git LFS），不入库，在段 README 写明存放位置。

## 7. 新增一段的标准步骤

```bash
# 1) 立项：建目录 + README / CHANGELOG + 分镜计划
mkdir -p sN/script sN/preview

# 2) 复制 s1 模板（是复制，不是引用）
cp s1/{kit.py,shell_head.html,shell_tail.html,build_animation.py,build_tts.py,preview.py,build_storyboard.py} sN/
cp s1/script/build_script_doc.py sN/script/
#    然后把模板里的 s1 字样改成 sN（s1_script.json / timing_s1.json / narration_s1.mp3 / 标题等）

# 3) 写稿 → 渲染可读稿
#    sN/script/sN_script.json 定稿后：
python sN/script/build_script_doc.py

# 4) 配音 → 动画 → 预览（在本段目录内执行）
cd sN
python build_tts.py && python build_animation.py && python preview.py && python build_storyboard.py
cd ..

# 5) 单段提交 + 单段标签
git add sN && git commit -m "sN: 立项 ..." && git tag -a sN-v0.1.0 -m "sN v0.1.0"
```

## 8. docs/ 共享区

| 路径 | 内容 | 说明 |
|---|---|---|
| `docs/outline.json` | 全片 67 场景结构化大纲：`meta`（音色 / 目标时长 / 字数 / 层次定义）+ `segments`（s0–s5，每场景含 `id/t/src/lv/sec/chars/vis`） | 规划用；实际以各段稿为准 |
| `docs/分镜大纲.md` | 同上，可读 Markdown 表格 | 规划用 |
| `docs/sample-tcp-handshake/` | 60 秒「TCP 三次握手」流程验证样片：`animation.html`、`render.py`（逐帧 → ffmpeg）、`tts_build.py`、`音色试听_*.mp3` 等 | **不属任何一段**；用于定音色（云希 −10Hz）和验证渲染管线，s1 及后续段的 `render.py` 可从此处复制 |

改动 `docs/` 用 `docs:` 前缀**单独提交**，不得在同一提交里夹带段目录改动。

## 9. 快速开始（以 s1 为例）

```bash
cd s1
python script/build_script_doc.py   # （可选）重生成 s1-口播字幕稿.md
python build_tts.py                 # edge-tts 配音（需联网）；audio/ 有缓存则跳过；python build_tts.py 3 只重做第 3 场景
python build_animation.py           # → animation.html
python preview.py                   # → preview/sc*.png（需要 playwright + 本机 Edge）
python build_storyboard.py          # → preview/index.html
```

依赖：Python 3.10+、`edge-tts`、`imageio-ffmpeg`、`playwright`（用 `channel='msedge'`，无需下载 Chromium）。
观看：浏览器打开 `s1/animation.html` —— 点画面播放/暂停；点或拖动进度条跳转；悬停进度条看时间；`←`/`→` 微调 5 s（Shift 30 s）；空格播放/暂停。
