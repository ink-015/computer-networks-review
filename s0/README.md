# s0 · 开场（课程地图）

> **状态**：v1.0.0 · 已发布（讲稿 + 配音 + 动画 + 分镜预览齐备）｜ **规模**：1 场景 · 0:48（48.0 s）· 196 字口播
> 音色：`zh-CN-YunxiNeural`（云希），速率 `+0%`，音高 `-10Hz` ｜ 版本记录：[CHANGELOG.md](CHANGELOG.md) ｜ 标签：`s0-v1.0.0`

---

## 1. 项目定位与范围

- **定位**：速通视频的**开场段**，放在成片最前（不属于任何一章）。一个场景完成三件事：亮标题 → 划考纲范围 → 用五段路线图 s1→s5 告诉观众整片怎么走，并声明「重点放慢、配例题、每段结尾有易混点清单」。
- **覆盖内容**：
  - 标题卡「计算机网络 · 期末速通」；
  - 范围条：考试范围 = 前六章；本片覆盖 = 第 3 章 UDP/TCP 补充 + 第 4、5、6 章；第 1、2 章不单独讲（概述 / 物理层跳过）；
  - 五段路线图卡片：s1「UDP / TCP 补充 · 第 3 章 · 19 场景 · 20:06」、s2「网络层：数据平面 · 第 4 章 · 20 场景」、s3「网络层：控制平面 · 第 5 章 · 12 场景」、s4「链路层与局域网 · 第 6 章 · 14 场景」、s5「收尾：复习地图 · 高频计算点 · 结束卡」；
  - 建议条：按顺序看，重点处已放慢并配算例。
- **考纲边界**：只做导航，不展开任何知识点；范围口径与 `review-exam-scope.html` 一致（只考前六章）。
- **不做什么**：不替后续段讲内容；成片 mp4 由 `render.py` 生成并放 GitHub Release，不入库。

## 2. 目录结构

```
s0/
├── README.md                      # 本文件
├── CHANGELOG.md                   # 本段版本记录（只记 s0）
├── animation.html                 # 交互式动画成品页（1 场景，配音 / 字幕 / 可拖动进度条）
├── narration_s0.mp3               # 整段配音（0:48）
├── timing_s0.json                 # 时间轴：场景 start / dur，每句 t / e / show
├── script/
│   ├── s0_script.json             # 唯一内容源：1 场景 6 句 say / show / board / src / lv / sec + voice
│   ├── s0-口播字幕稿.md            # 人读版：口播稿 ↔ 字幕稿逐句对照（由 json 渲染）
│   └── build_script_doc.py        # json → md 渲染器
├── build_tts.py                   # edge-tts 合成 → 句级时间轴 → 整段 mp3
├── build_animation.py             # scenes_all + 页面外壳 + 时间轴 → animation.html
├── kit.py                         # SVG 工具（本段独立副本）
├── scenes_all.py                  # 汇总 scenes_s0 的 SCENES
├── scenes_s0.py                   # 场景 0.1
├── shell_head.html / shell_tail.html  # 页面外壳（顶栏文字：第 0 段 · 开场 ｜ 课程地图）
├── preview.py                     # 逐帧截图脚本
├── build_storyboard.py            # 预览总览页生成
├── render.py                      # 成片渲染（Playwright 逐帧 + ffmpeg 合流）
├── preview/index.html             # 分镜总览页
└── preview/sc01_0.1.png           # 分镜预览帧
```

## 3. 画面构成（场景 0.1）

- 标题区：主标题「计算机网络 · 期末速通」+ 副题条；
- 范围条：考试范围 / 本片覆盖 / 跳过章节三栏；
- 路线图：5 张卡片（s1–s5）随第 3–5 句依次点亮；
- 收尾建议条：第 6 句出现。

## 4. 构建流程

```bash
cd s0
python build_tts.py         # → audio/*.mp3 + narration_s0.mp3 + timing_s0.json
python build_animation.py   # → animation.html
python preview.py           # → preview/*.png
python build_storyboard.py  # → preview/index.html（总览页）
python script/build_script_doc.py  # → script/s0-口播字幕稿.md
python render.py --workers 4       # → render/s0.mp4（成片，不入库）
```

依赖：`edge-tts`、`imageio-ffmpeg`、`playwright`（`channel="msedge"`）。全流程不消耗平台积分。

## 5. 场景一览

| 场景 id | 标题 | 手册小节 | 层次 | 句数 | 字数 | 实测时长 |
|---|---|---|---:|---:|---:|
| 0.1 | 一小时速通 · 开场 | 开场 | 考 | 6 | 196 | 48.0 s |

## 6. 约束

- 本段文件全部为 s0 专属；`sN` 命名只出现 `s0`（正文中的 s1–s5 是路线图文字，不是文件名）。
- 改动以 `s0:` 前缀提交，标签 `s0-vX.Y.Z` 只打在本段提交上。
- 不 `import` 其它段的模块，不读取其它段的文件。
