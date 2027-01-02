# s3 · 第 5 章 网络层：控制平面

> **状态**：v1.0.0 · 已发布（讲稿 + 配音 + 动画 + 分镜预览齐备）｜ **规模**：12 场景 · 114 句 · 3,594 字 ｜ 实测 **14:20（860.2 s）**
> 音色：`zh-CN-YunxiNeural`（云希），速率 `+0%`，音高 `-10Hz` ｜ 版本记录：[CHANGELOG.md](CHANGELOG.md) ｜ 标签：`s3-v1.0.0`

---

## 1. 项目定位与范围

- **定位**：速通视频的第 3 个知识段（s3），对应教材**第 5 章 网络层：控制平面**。与 s1、s2 **并列的独立项目**：自己的目录、稿件、脚本副本、README / CHANGELOG / 标签，**不引用也不修改其它段的任何文件**（模板从 s1 复制后改名独立维护）。
- **覆盖内容**（手册 `review-ch4-6.html` 第 5 章，小节 5.1–5.9）：
  控制平面概览与路由算法分类 → 链路状态 Dijkstra（5 节点算例 u/v/w/x/y，逐轮填表 + 回溯 + 转发表 + 复杂度）→ 距离向量 Bellman-Ford（公式 + 三节点 x/y/z 算例）→ 计数到无穷（4 → 60 逐轮爬升 6→7→8→9…→60）+ 水平分割 / 毒性逆转 → LS 与 DV 对比表 → 为什么分 AS + intra/inter + OSPF + 层次 OSPF（区域 / 骨干 / ABR）→ BGP（eBGP / iBGP 会话、四种报文、AS-PATH / NEXT-HOP、选路顺序）→ BGP 选路算例（AS-PATH 长度 → 热土豆，3 条候选选 R2）→ SDN 三层（了解）→ ICMP 类型码与 Traceroute → SNMP / MIB / NETCONF / YANG（需了解）→ 第 5 章易混点 7 条 + 全章串讲。
- **考纲边界**（依据 7th ed. 目录 + `review-exam-scope.html`）：
  - `5.4.4 IP 任播`、`5.4.5 路由策略`、`5.4.6 获得因特网存在`、`5.5 SDN` 整节：**只做了解** —— 3.8 标 `了解` 并在画面注明「本节只做了解」；3.7 里「本地偏好 / 路由策略」一句带过并标「只做了解」；
  - `5.7 网络管理与 SNMP`：**需了解** —— 3.10 标 `需了解`，只讲组成 / 两种模式 / MIB 作用，不深究报文细节；
  - 其余（5.1、5.2 路由算法、5.3 OSPF、5.4.1–5.4.3 BGP、5.6 ICMP）：**考** —— 3.1–3.7、3.7a、3.9、3.11 标 `考`，Dijkstra / DV / 计数到无穷 / BGP 选路配算例。
- **不做什么**：不含第 5 章以外内容；成片 mp4 由 `render.py` 生成并放 GitHub Release，不入库。

## 2. 目录结构

```
s3/
├── README.md                      # 本文件
├── CHANGELOG.md                   # 本段版本记录（只记 s3）
├── animation.html                 # 交互式动画成品页（12 场景，配音 / 字幕 / 可拖动进度条）
├── narration_s3.mp3               # 整段配音（14:20，96 kbps）
├── timing_s3.json                 # 时间轴：每场景 start / dur，每句 t / e / show
├── script/
│   ├── s3_script.json             # 唯一内容源：12 场景 say / show / board / src / lv / sec + voice
│   ├── s3-口播字幕稿.md            # 人读版：口播稿 ↔ 字幕稿逐句对照（由 json 渲染）
│   └── build_script_doc.py        # json → md 渲染器
├── build_tts.py                   # edge-tts 逐场景合成（带 6 次重试）→ 句级时间轴 → 拼整段 mp3
├── build_animation.py             # scenes_all + 页面外壳 + 时间轴 → animation.html
├── kit.py                         # SVG 工具（T / chip / panel / box / card / table / checks / hlbox …）
├── scenes_all.py                  # 汇总 scenes_s3a / s3b / s3c 的 SCENES
├── scenes_s3a.py                  # 场景 3.1 / 3.2 / 3.3 / 3.4 / 3.5（含 node / edge / elab / grid_* 小工具）
├── scenes_s3b.py                  # 场景 3.6 / 3.7 / 3.7a
├── scenes_s3c.py                  # 场景 3.8 / 3.9 / 3.10 / 3.11
├── shell_head.html / shell_tail.html  # 页面外壳（顶栏：第 5 章 · 网络层 ｜ 控制平面）
├── preview.py                     # 逐帧截图脚本
├── build_storyboard.py            # 预览总览页生成
├── render.py                      # 成片渲染（Playwright 逐帧 + ffmpeg 合流）
├── preview/index.html             # 分镜总览页
└── preview/scNN_<id>.png          # 12 张分镜预览帧
```

## 3. 文件之间的关系

```
script/s3_script.json ──build_tts.py──▶ narration_s3.mp3 + timing_s3.json
        │                                      │
        │                           build_animation.py ◀── scenes_s3a/b/c.py (+ kit.py, shell_*.html)
        │                                      ▼
        │                              animation.html ──preview.py──▶ preview/*.png ──build_storyboard.py──▶ preview/index.html
        └──build_script_doc.py──▶ script/s3-口播字幕稿.md
                                 animation.html ──render.py──▶ render/s3.mp4 + render/s3.srt（不入库，走 Release）
```

## 4. 构建命令

```bash
cd s3
python build_tts.py                 # → audio/ + narration_s3.mp3 + timing_s3.json（改稿后自动按 say 缓存复用）
python build_animation.py           # → animation.html
python preview.py                   # → preview/*.png（全部场景末句后 2.2 s 的收尾帧）
python preview.py 3:0.5 7:0.9      # 可选：指定场景与进度取帧；python preview.py "#7" 重出第 7 帧
python build_storyboard.py          # → preview/index.html
python script/build_script_doc.py   # → script/s3-口播字幕稿.md
python render.py --workers 8        # → render/s3.mp4 + srt（成片；本目录已在 .gitignore 中）
python render.py --scene 1          # 只渲第 1 个场景（试片）
```

依赖：`edge-tts`、`imageio-ffmpeg`、`playwright`（`channel="msedge"`）。全流程 0 平台积分。

## 5. 场景一览

| 场景 id | 标题 | 手册小节 | 层次 | 句数 | 字数 | 实测时长 | 画面 |
|---|---|---|---|---|---:|---:|---|
| 3.1 | 控制平面概览 与 路由算法分类 | 5.1 / 5.2 | 考 | 9 | 314 | 73.8 s | 定义条 + 图抽象 + LS/DV 两卡 + 分类两卡 + 结论条 |
| 3.2 | 链路状态：Dijkstra 算法（5 节点算例） | 5.3 | 考 | 16 | 418 | 113.6 s | 5 节点拓扑 + 逐行填表（N′/D(v)…D(y)）+ 回溯 chips + 转发表 + 复杂度 |
| 3.3 | 距离向量：Bellman-Ford 方程（含三节点算例） | 5.4 | 考 | 12 | 320 | 82.7 s | 公式放大 + 三节点图 + DV 交换表 + 关键词 / 好坏消息卡 |
| 3.4 | 计数到无穷 与 水平分割 / 毒性逆转 | 5.4 | 考 | 9 | 256 | 68.1 s | 断链图（4→60）+ 轮次表爬升 6→7→8→…→60 + 两招卡片 |
| 3.5 | LS 与 DV 的对比 | 5.4 | 考 | 7 | 207 | 50.6 s | 6 行对比表逐行出现 + 记法条 |
| 3.6 | AS 与 OSPF | 5.5 | 考 | 10 | 353 | 79.3 s | AS1/AS2/AS3 图（网关 1a/1b + 内部 1c/1d）+ intra/inter 卡 + OSPF 卡 + 层次 OSPF 卡 |
| 3.7 | BGP：eBGP / iBGP 与 路径属性 | 5.5 | 考 | 10 | 400 | 76.9 s | AS 图（iBGP 虚线全互联、eBGP 虚线跨 AS）+ 四种报文 / 路径属性 / 选路顺序卡 |
| 3.7a | 例：BGP 选路与热土豆路由 | 手册 5.5 | 考 | 9 | 330 | 70.7 s | AS1（1d 选路，域内距离 4/1/2）+ 三候选表 + 三步判定 + NEXT-HOP = 1b |
| 3.8 | SDN 控制平面（只做了解） | 5.6 | 了解 | 8 | 258 | 56.9 s | 应用 / 控制 / 数据三层 + 北向 / 南向 API + 四要素卡 + 故障流程 |
| 3.9 | ICMP 与 Traceroute | 5.7 | 考 | 8 | 317 | 65.7 s | ICMP 封装条 + 类型码表 + Traceroute 逐跳 11/0 → 3/3 + ping 条 |
| 3.10 | 网络管理：SNMP / NETCONF / YANG（需了解） | 5.8 | 需了解 | 8 | 354 | 62.8 s | 管理站 ↔ 设备（agent / MIB）+ Get/Set/Response/Trap + 报文表 + NETCONF/YANG 卡 |
| 3.11 | 第 5 章易混点 | 5.9 | 考 | 8 | 294 | 59.2 s | 7 张易混卡两列 + 一句话串起第 5 章 |

合计：**12 场景 / 114 句 / 3,594 字 / 860.2 s（14:20）**。

## 6. 约定与约束

- 字幕稿 `show` 与口播 `say` **逐句一一对应**（同一场景内数量相等），字幕每行 ≤ 44 全角单位（外壳脚本自动换行）。
- 场景元素 `<g class="it" data-at="句索引">` 随该句起点出现；新增/改稿只改 `script/s3_script.json` 与对应 `scenes_s3*.py`。
- 本段文件全部为 s3 专属；`sN` 命名只出现 `s3`（口播正文中提到的 `3.4`、`3.7` 是场景号文字，不是文件名）。
- 改动以 `s3:` 前缀提交，标签 `s3-vX.Y.Z` 只打在本段提交上；不 `import` 其它段的模块。
- 成片 `render/` 已在 `.gitignore` 中忽略；大文件走 GitHub Release。
