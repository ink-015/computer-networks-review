# s4 · 第 6 章 链路层与局域网

> **状态**：v1.0.0 · 已发布（讲稿 + 配音 + 动画 + 分镜预览齐备）｜ **规模**：14 场景 · 132 句 · 4,665 字 ｜ 实测 **18:30（1110.5 s）**
> 音色：`zh-CN-YunxiNeural`（云希），速率 `+0%`，音高 `-10Hz` ｜ 版本记录：[CHANGELOG.md](CHANGELOG.md) ｜ 标签：`s4-v1.0.0`

---

## 1. 项目定位与范围

- **定位**：速通视频的第 4 个知识段（s4），对应教材**第 6 章 链路层与局域网**。与 s1、s2、s3 **并列的独立项目**：自己的目录、稿件、脚本副本、README / CHANGELOG / 标签，**不引用也不修改其它段的任何文件**（模板从 s1 复制后改名独立维护，`scenes_s4a/b/c.py` 只从本段 `kit.py` 与 `scenes_s4a.py` 取工具）。
- **覆盖内容**（手册 `review-ch4-6.html` 第 6 章，小节 6.1–6.8）：
  链路层服务与实现位置（NIC / 帧 / 端到端 vs 一跳）→ 差错检测（单比特奇偶 → 二维奇偶可纠错 → Internet 校验和 16 位反码和）→ **CRC 模 2 除法算例**（D = 101110、G = 1001，r = 3，补 0 → 六步窗口表 → 余数 R = 011 → 发送 101110011 → 接收余 0）→ 多路访问（信道划分 TDMA / FDMA / CDMA；随机接入纯 ALOHA 0.18 / 时隙 ALOHA 0.37 / CSMA / CSMA/CD + 二进制指数回退；轮流访问轮询 / 令牌）→ **CSMA/CD 效率 E = 1/(1+5d)（d = 0.5 → 28.6%）与 1/e 现象**（N·p·(1−p)^(N−1) → 1/e）→ MAC 地址 48 位与 ARP（广播请求 / 单播应答 / ARP 表 TTL 20 分钟）→ **跨网 IP 与 MAC 变化算例**（A → R → B）→ 以太网帧格式与交换机自学习（学源、查目的、过滤 / 转发 / 洪泛）→ **自学习算例**（空表 → (A,1) → 洪泛 → (B,2) → 单播）→ VLAN / MPLS / 数据中心（了解）→ **一次 Web 请求全链路**（DHCP → ARP → DNS → TCP → HTTP）→ 第 6 章易混点 7 条。
- **考纲边界**（依据 7th ed. 目录 + `review-exam-scope.html`）：
  - `6.3.4 DOCSIS`、`6.4.4 VLAN`、`6.5 链路虚拟化（含 6.5.1 MPLS）`、`6.6 数据中心网络`：**只做了解** —— 4.10 标 `了解` 并在画面注明「本页三项均为只做了解」；DOCSIS 不单独设场景（只做了解）；
  - 其余（6.1、6.2 奇偶 / 校验和 / CRC、6.3.1–6.3.3 多路访问、6.4.1 MAC 与 ARP、6.4.2 以太网、6.4.3 链路层交换机、6.7 一次 Web 请求）：**考** —— 4.1–4.9、4.9a、4.11、4.12 标 `考`；CRC、CSMA/CD 效率、1/e、跨网 MAC、自学习均配算例。
- **不做什么**：不含第 6 章以外内容；成片 mp4 由 `render.py` 生成并放 GitHub Release，不入库。

## 2. 目录结构

```
s4/
├── README.md                      # 本文件
├── CHANGELOG.md                   # 本段版本记录（只记 s4）
├── animation.html                 # 交互式动画成品页（14 场景，配音 / 字幕 / 可拖动进度条）
├── narration_s4.mp3               # 整段配音（18:30，96 kbps）
├── timing_s4.json                 # 时间轴：每场景 start / dur，每句 t / e / show
├── script/
│   ├── s4_script.json             # 唯一内容源：14 场景 say / show / board / src / lv / sec + voice
│   ├── s4-口播字幕稿.md            # 人读版：口播稿 ↔ 字幕稿逐句对照（由 json 渲染）
│   └── build_script_doc.py        # json → md 渲染器
├── build_tts.py                   # edge-tts 逐场景合成（带 6 次重试）→ 句级时间轴 → 拼整段 mp3
├── build_animation.py             # scenes_all + 页面外壳 + 时间轴 → animation.html
├── kit.py                         # SVG 工具（T / chip / panel / box / card / table / checks / hlbox …）
├── scenes_all.py                  # 汇总 scenes_s4a / s4b / s4c 的 SCENES
├── scenes_s4a.py                  # 场景 4.1 / 4.2 / 4.3 / 4.4（含 node / edge / elab / grid_* 小工具）
├── scenes_s4b.py                  # 场景 4.5 / 4.6 / 4.7 / 4.8 / 4.8a（含 field / hostbox）
├── scenes_s4c.py                  # 场景 4.9 / 4.9a / 4.10 / 4.11 / 4.12（含 fblk）
├── shell_head.html / shell_tail.html  # 页面外壳（顶栏：第 6 章 · 链路层 ｜ 链路层与局域网）
├── preview.py                     # 逐帧截图脚本
├── build_storyboard.py            # 预览总览页生成
├── render.py                      # 成片渲染（Playwright 逐帧 + ffmpeg 合流）
├── preview/index.html             # 分镜总览页
└── preview/scNN_<id>.png          # 14 张分镜预览帧
```

## 3. 文件之间的关系

```
script/s4_script.json ──build_tts.py──▶ narration_s4.mp3 + timing_s4.json
        │                                      │
        │                           build_animation.py ◀── scenes_s4a/b/c.py (+ kit.py, shell_*.html)
        │                                      ▼
        │                              animation.html ──preview.py──▶ preview/*.png ──build_storyboard.py──▶ preview/index.html
        └──build_script_doc.py──▶ script/s4-口播字幕稿.md
                                 animation.html ──render.py──▶ render/s4.mp4 + render/s4.srt（不入库，走 Release）
```

## 4. 构建命令

```bash
cd s4
python build_tts.py                 # → audio/ + narration_s4.mp3 + timing_s4.json（改稿后自动按 say 缓存复用）
python build_animation.py           # → animation.html
python preview.py                   # → preview/*.png（全部场景末句后 2.2 s 的收尾帧）
python preview.py "#6"              # 可选：只重出第 6 帧
python build_storyboard.py          # → preview/index.html
python script/build_script_doc.py   # → script/s4-口播字幕稿.md
python render.py --workers 8        # → render/s4.mp4 + srt（成片；本目录已在 .gitignore 中）
python render.py --scene 1          # 只渲第 1 个场景（试片）
```

依赖：`edge-tts`、`imageio-ffmpeg`、`playwright`（`channel="msedge"`）。全流程 0 平台积分。

## 5. 场景一览

| 场景 id | 标题 | 手册小节 | 层次 | 句数 | 字数 | 实测时长 | 画面 |
|---|---|---|---|---|---:|---:|---|
| 4.1 | 链路层：节点到节点的服务 | 6.1 / 6.2 | 考 | 8 | 292 | 68.3 s | 端到端路径（WiFi / 以太网 / 以太网）+ 帧条 + 六项服务卡 + NIC 条 + 协议栈位置 |
| 4.2 | 差错检测：奇偶校验 与 校验和 | 6.3 | 考 | 8 | 277 | 62.9 s | 三栏：单比特奇偶位格 / 二维奇偶矩阵（红框定位行+列交叉点）/ 检验和竖式 1F0C+0100+0080 → DF73 |
| 4.3 | CRC：模二除法（D=101110，G=1001） | 6.3 | 考 | 14 | 535 | 134.2 s | 六步窗口表（1011⊕1001=0010 → … → 余 011）+ 余数 / 发送帧框 + 四步法 / 接收验证 / 能力卡 |
| 4.4 | 多路访问：信道划分 | 6.4 | 考 | 9 | 300 | 70.8 s | TDMA 轮/时隙格 + FDMA 三频带 + CDMA 三码片 + 高/低负载两条结论 |
| 4.5 | 随机访问：ALOHA、CSMA、CSMA/CD | 6.4 | 考 | 10 | 377 | 90.2 s | 四条时间轴（纯/时隙 ALOHA 碰撞、CSMA 先听后发、CSMA/CD jam+退避）+ 效率阶梯 + 二进制指数回退卡 |
| 4.6 | CSMA/CD 效率 与 1/e 现象 | 6.4 | 考 | 10 | 325 | 82.6 s | E = 1/(1+5d) 大公式 + d = 0.5 → 28.6% 算例 + 1/e 推导卡 + 利用率条形（0.18 / 0.37 / →1） |
| 4.7 | 轮流访问 + 多路访问小结 | 6.4 | 考 | 7 | 211 | 53.2 s | 轮询（M 依次问 1/2/3）+ 令牌环 4 节点图 + 三类协议对比表（高亮轮流行） |
| 4.8 | MAC 地址 与 ARP | 6.5 | 考 | 11 | 385 | 90.9 s | 48 位 MAC 大字 + MAC/IP 对照 + ARP 表 3 行（TTL）+ 广播请求 / 单播应答两框 |
| 4.8a | 例：跨网时 IP 与 MAC 怎么变 | 手册 6.5 | 考 | 8 | 254 | 63.4 s | A — R（左/右两 MAC）— B 拓扑 + 第 1 帧 / 第 2 帧四字段对比（MAC 变红、IP 绿框不变） |
| 4.9 | 以太网 与 交换机自学习 | 6.6 | 考 | 12 | 432 | 99.7 s | 以太网帧格式条（前导码 / 目的 / 源 / 类型 / 数据 / CRC）+ 交换机与交换表 + 三步卡 + 交换机 vs 路由器 |
| 4.9a | 例：交换机自学习表三步走 | 手册 6.6 | 考 | 8 | 230 | 58.3 s | A/B/C 接 1/2/3 口 + 帧箭头（入向 / 洪泛 / 单播）+ 交换表（空 → A,1 → B,2） |
| 4.10 | VLAN / MPLS / 数据中心（了解） | 6.7 | 了解 | 8 | 322 | 68.8 s | VLAN 端口分组 + 802.1Q 标签条 / MPLS 标签与帧位置 / 数据中心层次 5 框 |
| 4.11 | 一次 Web 请求，全链路走一遍 | 6.7 综合 | 考 | 11 | 428 | 97.8 s | 五步流程卡（DHCP/ARP/DNS/TCP/HTTP）+ 顺序要点 chip + 五层分工 chips + 全链路拓扑 |
| 4.12 | 第 6 章易混点 | 6.8 | 考 | 8 | 297 | 69.4 s | 7 张易混卡两列 + 一句话串起第 6 章 |

合计：**14 场景 / 132 句 / 4,665 字 / 1110.5 s（18:30）**。

## 6. 约定与约束

- 字幕稿 `show` 与口播 `say` **逐句一一对应**（同一场景内数量相等），字幕每行 ≤ 44 全角单位（外壳脚本自动换行）。
- 场景元素 `<g class="it" data-at="句索引">` 随该句起点出现；新增/改稿只改 `script/s4_script.json` 与对应 `scenes_s4*.py`。
- 本段文件全部为 s4 专属；`sN` 命名只出现 `s4`（口播正文中提到的 `4.1`、`6.7` 是场景号 / 小节号文字，不是文件名）。
- 改动以 `s4:` 前缀提交，标签 `s4-vX.Y.Z` 只打在本段提交上；不 `import` 其它段的模块。
- 成片 `render/` 已在 `.gitignore` 中忽略；大文件走 GitHub Release。
