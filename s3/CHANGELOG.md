# s3 变更记录（第 5 章 控制平面）

> 只记 s3 段的改动。格式：版本倒序，每条含日期 + `Added / Changed / Fixed / Removed`。

## [v1.0.0] - 2027-01-02

### Added
- 段脚手架（自 s1 模板复制并改名为 s3）：`kit.py`、`build_tts.py`、`build_animation.py`、`preview.py`、`build_storyboard.py`、`render.py`、`shell_head.html`、`shell_tail.html`、`script/build_script_doc.py`。
- 讲稿 `script/s3_script.json`：12 场景 / 114 句 / 3,594 字，`say` 与 `show` 逐句对应；层次按考纲：3.1–3.7、3.7a、3.9、3.11 = 考；3.8 SDN = 了解；3.10 网络管理 = 需了解。
- 场景绘制：
  - `scenes_s3a.py`：3.1 控制平面概览与算法分类、3.2 Dijkstra 5 节点算例（u/v/w/x/y，逐轮填表）、3.3 Bellman-Ford 与三节点算例、3.4 计数到无穷（4→60，6→7→8→…→60）与水平分割/毒性逆转、3.5 LS vs DV 对比表；含 `node / edge / elab / grid_head / grid_row` 小工具。
  - `scenes_s3b.py`：3.6 AS 与 OSPF（AS1 含网关 1a/1b、内部 1c/1d）、3.7 BGP（eBGP/iBGP、四种报文、路径属性、选路顺序）、3.7a BGP 选路与热土豆算例（R1/R2/R3 → 选 R2，NEXT-HOP = 1b）。
  - `scenes_s3c.py`：3.8 SDN 三层、3.9 ICMP 与 Traceroute、3.10 SNMP/MIB/NETCONF/YANG、3.11 易混点 7 卡 + 串讲。
  - `scenes_all.py` 汇总。
- 配音 `narration_s3.mp3`（10.3 MB）+ 时间轴 `timing_s3.json`：实测 860.2 s（14:20），12 场景。
- 动画成品 `animation.html`（128.8 KB，12 场景；播放 / 字幕 / 可点击·拖动·键盘控制的进度条）。
- 分镜预览 `preview/sc01_3.1.png … sc12_3.11.png` + `preview/index.html`（`build_storyboard.py` 生成）。
- 口播字幕稿 `script/s3-口播字幕稿.md`（205 行）。
- 文档：`README.md`（定位 / 考纲边界 / 目录 / 构建 / 场景一览 / 约束）、本 `CHANGELOG.md`。

### Fixed
- 预览目检后修版式：3.3「x 视角」标签贴近节点 → 移至左下空白；3.4「坏消息」chip 压住节点 → 移至右上；3.4「目标」标签压边线 → 左移；3.6 内部路由器 1c/1d 与节点文字被链路穿越 → 调整坐标并改为「先画链路、后画节点」，去掉与节点重叠的「相邻 AS」文字；3.9 顶栏文字超边 → 缩短文案；3.10 YANG 高亮框错位 → 对准第 3 行；3.7 高亮行位置与条目错位 → 补 `c2_hl` / `c3_hl`。
- 3.7a 清理多余的占位循环与无效表达式。
