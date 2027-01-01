# s4 · 第 6 章 链路层与局域网

> **状态**：未立项（占位目录，尚无 CHANGELOG / 稿件 / 脚本）
> 计划规模：14 场景 · ~905 s（约 15.1 分）· ~4,072 字口播 ｜ 立项后按 [`s1/`](../s1/) 同规范建 `CHANGELOG.md`、`script/` 与构建脚本

## 定位与范围

速通视频第 4 个知识段（s4），对应教材**第 6 章 链路层与局域网**：链路层服务、差错检测（奇偶 / 校验和 / CRC 模二除法）、多路访问（信道划分、ALOHA / CSMA / CSMA/CD、效率 1/e、轮流访问）、MAC 地址与 ARP（跨网 IP / MAC 变化例题）、以太网与交换机自学习（三步走例题）、VLAN / MPLS / 数据中心（了解）、一次 Web 请求全链路串联、第 6 章易混点。

- 考纲口径：`6.4.3 链路层交换机` 属考；`6.4.4` 是 VLAN，只做了解（勿把 6.4.4 当交换机）；`6.3.1–6.3.3` 均考；`6.5 / 6.6` 不考（只做了解）。
- 依据：复习手册 `review-ch4-6.html` 第 6 章（26 秋与 v9.0 均为 111 页版本）。
- 与 s1 的关系：并列独立项目；立项时从 `s1/` **复制**模板（`kit.py`、`shell_*.html`、`build_*.py`、`preview.py`、`script/build_script_doc.py`）到 `s4/` 内改名 `s1 → s4` 后独立维护。

## 计划分镜（14 场景，摘自 `docs/outline.json`）

| 场景 id | 标题 | 手册小节 | 层次 | 计划时长 |
|---|---|---|---|---:|
| 4.1 | 链路层：节点到节点的服务 | 6.1 / 6.2 | 考 | 55s |
| 4.2 | 差错检测：奇偶校验 与 校验和 | 6.3 | 考 | 50s |
| 4.3 | CRC：模二除法（D=101110，G=1001） | 6.3 | 考 | 100s |
| 4.4 | 多路访问：信道划分 | 6.4 | 考 | 65s |
| 4.5 | 随机访问：ALOHA、CSMA、CSMA/CD | 6.4 | 考 | 80s |
| 4.6 | CSMA/CD 效率 与 1/e 现象 | 6.4 | 考 | 70s |
| 4.7 | 轮流访问 + 多路访问小结 | 6.4 | 考 | 45s |
| 4.8 | MAC 地址 与 ARP | 6.5 | 考 | 80s |
| 4.8a | 例：跨网时 IP 与 MAC 怎么变 | 手册 6.5 | 考 | 50s |
| 4.9 | 以太网 与 交换机自学习 | 6.6 | 考 | 80s |
| 4.9a | 例：交换机自学习表三步走 | 手册 6.6 | 考 | 50s |
| 4.10 | VLAN / MPLS / 数据中心（了解） | 6.7 | 了解 | 55s |
| 4.11 | 一次 Web 请求，全链路走一遍 | 6.7 串联 | 考 | 80s |
| 4.12 | 第 6 章易混点 | 6.8 | 考 | 45s |

## 立项后目录（与 s1 对齐）

```
s4/
├── README.md / CHANGELOG.md
├── script/（s4_script.json · s4-口播字幕稿.md · build_script_doc.py）
├── animation.html · narration_s4.mp3 · timing_s4.json
├── build_tts.py · build_animation.py · kit.py · scenes_*.py
├── shell_head.html · shell_tail.html · preview.py · build_storyboard.py
└── preview/（index.html + scNN_<id>.png）
```

## 规范

见仓库根 [README.md](../README.md)（第 4–6 节）。本段迭代一律 `s4:` 前缀提交，版本标签 `s4-vX.Y.Z`；立项时在本目录补 `CHANGELOG.md`（v0.1.0）。
