# s5 · 收尾（复习地图）

> **状态**：v1.0.0 · 已发布（讲稿 + 配音 + 动画 + 分镜预览齐备）｜ **规模**：1 场景 · 8 句 · 249 字 ｜ 实测 **1:01（61.3 s）**
> 音色：`zh-CN-YunxiNeural`（云希），速率 `+0%`，音高 `-10Hz` ｜ 版本记录：[CHANGELOG.md](CHANGELOG.md) ｜ 标签：`s5-v1.0.0`

---

## 1. 项目定位与范围

- **定位**：速通视频的**收尾段**（全片最后一段），与 s0 开场首尾呼应：s0 用路线图告诉观众「要讲什么」，s5 用同一张路线图确认「已经讲完」，再收拢三个必考算例与考前动作。与 s1–s4 **并列的独立项目**：自己的目录、稿件、脚本副本、README / CHANGELOG / 标签，**不引用也不修改其它段的任何文件**。
- **覆盖内容**（不引入新知识点，只做收束）：
  - 五段路线图全亮：s1 UDP / TCP 补充（第 3 章 · 20:06）、s2 数据平面（第 4 章 · 21:23）、s3 控制平面（第 5 章 · 14:20）、s4 链路层与局域网（第 6 章 · 18:30）、s5 收尾；
  - 三个最高频计算点（每张卡：四条规则 + 一句算例）：
    1. **分片**：MTU − 20 字节首部 → 数据按 8 的倍数向下取整 → 偏移以 8 字节为单位 → 末片 MF = 0；例：3980 B + MTU 1500 → 1480 / 1480 / 1020；
    2. **子网与 CIDR**：/26 → 块 64、可用 62；网络号 = 地址 & 掩码；主机数 = 2^h − 2；最长前缀匹配选最具体的那条；例：192.168.1.130/26 → 网段 .128、主机 .129–.190；
    3. **CRC 模 2 除法**：补 r 个 0（r = G 位数 − 1）→ 最高位 1 商 1 异或 G、0 商 0 → 余 r 位 → 接收端余 0；例：D = 101110、G = 1001 → R = 011 → 发 101110011；
  - 考前清单三条（易混点清单过一遍 / 公式自己推一遍 / 例题遮住答案重做）+ 考试范围 chip（前六章 · 本片全覆盖）；
  - 祝福横幅「祝考试顺利！」+ 两条考场建议。
- **考纲边界**：只做回顾，不新增任何考点；层次标 `考`（收尾不涉及「了解」内容）。
- **不做什么**：不替代 s1–s4 的任何场景；成片 mp4 由 `render.py` 生成并放 GitHub Release，不入库。

## 2. 目录结构

```
s5/
├── README.md                      # 本文件
├── CHANGELOG.md                   # 本段版本记录（只记 s5）
├── animation.html                 # 交互式动画成品页（1 场景，配音 / 字幕 / 可拖动进度条）
├── narration_s5.mp3               # 整段配音（1:01）
├── timing_s5.json                 # 时间轴：场景 start / dur，每句 t / e / show
├── script/
│   ├── s5_script.json             # 唯一内容源：1 场景 8 句 say / show / board / src / lv / sec + voice
│   ├── s5-口播字幕稿.md            # 人读版：口播稿 ↔ 字幕稿逐句对照（由 json 渲染）
│   └── build_script_doc.py        # json → md 渲染器
├── build_tts.py                   # edge-tts 合成 → 句级时间轴 → 整段 mp3
├── build_animation.py             # scenes_all + 页面外壳 + 时间轴 → animation.html
├── kit.py                         # SVG 工具（本段独立副本）
├── scenes_all.py                  # 汇总 scenes_s5 的 SCENES
├── scenes_s5.py                   # 场景 5.1（路线行 / 三张计算卡 / 考前清单 / 祝福横幅）
├── shell_head.html / shell_tail.html  # 页面外壳（顶栏：第 5 段 · 收尾 ｜ 复习地图）
├── preview.py                     # 逐帧截图脚本
├── build_storyboard.py            # 预览总览页生成
├── render.py                      # 成片渲染（Playwright 逐帧 + ffmpeg 合流）
├── preview/index.html             # 分镜总览页
└── preview/sc01_5.1.png           # 分镜预览帧
```

## 3. 画面构成（场景 5.1）

按 8 句口播逐句递进：

| 句 | 画面动作 |
|---:|---|
| 1 | 五段路线行（5 张带 ✓ 的卡片）全亮 + 「三个最高频计算点」标题 |
| 2 | s1 卡片描边高亮 |
| 3 | s2、s3 卡片描边高亮 |
| 4 | s4 卡片描边高亮 + 三张计算卡的空壳（标题栏） |
| 5 | 卡 ① 分片：四条规则 + 算例行 1480 / 1480 / 1020 |
| 6 | 卡 ② 子网、卡 ③ CRC：四条规则 + 算例行 |
| 7 | 考前清单（3 个勾选项）+ 右侧「考试范围：前六章」chip（pop） |
| 8 | 祝福横幅「祝考试顺利！」+ 两条考场建议（pop） |

## 4. 构建命令

```bash
cd s5
python build_tts.py                 # → audio/ + narration_s5.mp3 + timing_s5.json（改稿后自动按 say 缓存复用）
python build_animation.py           # → animation.html
python preview.py                   # → preview/sc01_5.1.png（末句后 2.2 s 的收尾帧）
python preview.py 1:0.45            # 可选：指定 场景号:场景内进度
python build_storyboard.py          # → preview/index.html
python script/build_script_doc.py   # → script/s5-口播字幕稿.md
python render.py --workers 8        # → render/s5.mp4 + srt（成片；本目录已在 .gitignore 中）
python render.py --scene 1          # 只渲第 1 个场景（试片）
```

依赖：`edge-tts`、`imageio-ffmpeg`、`playwright`（`channel="msedge"`）。全流程 0 平台积分。

## 5. 场景一览

| 场景 id | 标题 | 手册小节 | 层次 | 句数 | 字数 | 实测时长 | 画面 |
|---|---|---|---|---|---:|---:|---|
| 5.1 | 收尾：复习地图 | 收尾 | 考 | 8 | 249 | 61.3 s | 五段路线行全亮 + 三张计算点卡（分片 / 子网 / CRC，各带算例）+ 考前清单 + 祝福横幅 |

合计：**1 场景 / 8 句 / 249 字 / 61.3 s（1:01）**。

逐句时间轴（实测）：0.55 / 7.42 / 15.44 / 24.88 / 34.55 / 41.84 / 50.86 / 57.30 s 起。

## 6. 约定与约束

- 字幕稿 `show` 与口播 `say` **逐句一一对应**（8 句对 8 句），字幕每行 ≤ 44 全角单位（外壳脚本自动换行）。
- 场景元素 `<g class="it" data-at="句索引">` 随该句起点出现（+1 s 渐入）；新增/改稿只改 `script/s5_script.json` 与 `scenes_s5.py`。
- 本段文件全部为 s5 专属；口播正文里的 `s1`–`s4`、`/26`、`101110` 等是文字/算例，不是文件名。
- 改动以 `s5:` 前缀提交，标签 `s5-vX.Y.Z` 只打在本段提交上；不 `import` 其它段的模块。
- 成片 `render/` 已在 `.gitignore` 中忽略；大文件走 GitHub Release。
