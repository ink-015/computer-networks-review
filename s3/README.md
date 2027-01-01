# s3 · 第 5 章 网络层：控制平面

> **状态**：未立项（占位目录，尚无 CHANGELOG / 稿件 / 脚本）
> 计划规模：12 场景 · ~785 s（约 13.1 分）· ~3,536 字口播 ｜ 立项后按 [`s1/`](../s1/) 同规范建 `CHANGELOG.md`、`script/` 与构建脚本

## 定位与范围

速通视频第 3 个知识段（s3），对应教材**第 5 章 网络层：控制平面**：路由算法（链路状态 → Dijkstra；距离向量 → Bellman-Ford、计数到无穷、水平分割 / 毒性逆转）、LS 与 DV 对比、AS 与 OSPF、BGP（eBGP / iBGP、路径属性、热土豆路由）、SDN 控制平面（只做了解）、ICMP / Traceroute、网络管理 SNMP / NETCONF / YANG（需了解）、第 5 章易混点。

- 考纲口径：`5.4.4 / 5.4.5 / 5.4.6` 与 `5.5` 只做了解；**SNMP（5.7）需了解**；`3.8 SDN` 标 `了解`、`3.10 网络管理` 标 `需了解`。
- 依据：复习手册 `review-ch4-6.html` 第 5 章（26 秋与 v9.0 均为 121 页版本）。
- 与 s1 的关系：并列独立项目；立项时从 `s1/` **复制**模板（`kit.py`、`shell_*.html`、`build_*.py`、`preview.py`、`script/build_script_doc.py`）到 `s3/` 内改名 `s1 → s3` 后独立维护。

## 计划分镜（12 场景，摘自 `docs/outline.json`）

| 场景 id | 标题 | 手册小节 | 层次 | 计划时长 |
|---|---|---|---|---:|
| 3.1 | 控制平面概览 与 路由算法分类 | 5.1 / 5.2 | 考 | 55s |
| 3.2 | 链路状态：Dijkstra 算法（5 节点算例） | 5.3 | 考 | 110s |
| 3.3 | 距离向量：Bellman-Ford 方程（含三节点算例） | 5.4 | 考 | 95s |
| 3.4 | 计数到无穷 与 水平分割 / 毒性逆转 | 5.4 | 考 | 65s |
| 3.5 | LS 与 DV 的对比 | 5.4 | 考 | 45s |
| 3.6 | AS 与 OSPF | 5.5 | 考 | 70s |
| 3.7 | BGP：eBGP / iBGP 与 路径属性 | 5.5 | 考 | 80s |
| 3.7a | 例：BGP 选路与热土豆路由 | 手册 5.5 | 考 | 55s |
| 3.8 | SDN 控制平面（只做了解） | 5.6 | 了解 | 55s |
| 3.9 | ICMP 与 Traceroute | 5.7 | 考 | 55s |
| 3.10 | 网络管理：SNMP / NETCONF / YANG（需了解） | 5.8 | 需了解 | 55s |
| 3.11 | 第 5 章易混点 | 5.9 | 考 | 45s |

## 立项后目录（与 s1 对齐）

```
s3/
├── README.md / CHANGELOG.md
├── script/（s3_script.json · s3-口播字幕稿.md · build_script_doc.py）
├── animation.html · narration_s3.mp3 · timing_s3.json
├── build_tts.py · build_animation.py · kit.py · scenes_*.py
├── shell_head.html · shell_tail.html · preview.py · build_storyboard.py
└── preview/（index.html + scNN_<id>.png）
```

## 规范

见仓库根 [README.md](../README.md)（第 4–6 节）。本段迭代一律 `s3:` 前缀提交，版本标签 `s3-vX.Y.Z`；立项时在本目录补 `CHANGELOG.md`（v0.1.0）。
