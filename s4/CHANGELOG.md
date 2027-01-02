# s4 变更记录（第 6 章 链路层与局域网）

> 只记 s4 段的改动。格式：版本倒序，每条含日期 + `Added / Changed / Fixed / Removed`。

## [v1.0.0] - 2027-01-02

### Added
- 段脚手架（承接 s1 模板，段名改 s4）：`kit.py`、`build_tts.py`、`build_animation.py`、`preview.py`、`build_storyboard.py`、`render.py`、`shell_head.html`、`shell_tail.html`、`script/build_script_doc.py`。
- 讲稿 `script/s4_script.json`：14 场景 / 132 句 / 4,665 字，`say` 与 `show` 逐句对应；层次按考纲：4.1–4.9、4.9a、4.11、4.12 = 考；4.10 VLAN / MPLS / 数据中心 = 了解。
- 场景绘制：
  - `scenes_s4a.py`：4.1 链路层服务与 NIC、4.2 奇偶 / 二维奇偶 / 校验和、4.3 CRC 六步窗口表（D=101110、G=1001 → R=011 → 101110011）、4.4 信道划分（TDMA / FDMA / CDMA）；含 `node / edge / elab / grid_head / grid_row` 小工具。
  - `scenes_s4b.py`：4.5 随机访问四条时间轴 + 效率阶梯 + 回退卡、4.6 CSMA/CD 效率（d = 0.5 → 28.6%）与 1/e 推导 + 条形图、4.7 轮询 / 令牌环 + 三类对比表、4.8 MAC 与 ARP（表 + 广播 / 单播两框）、4.8a 跨网 IP/MAC 两帧对比；含 `hostbox / field`。
  - `scenes_s4c.py`：4.9 以太网帧格式 + 交换机三步、4.9a 自学习三步算例、4.10 VLAN / MPLS / 数据中心、4.11 一次 Web 请求五步 + 全链路拓扑、4.12 易混点 7 卡；含 `fblk`。
  - `scenes_all.py` 汇总。
- 配音 `narration_s4.mp3`（13.3 MB）+ 时间轴 `timing_s4.json`：实测 1110.5 s（18:30），14 场景。
- 动画成品 `animation.html`（153.6 KB，14 场景；播放 / 字幕 / 可点击·拖动·键盘控制的进度条）。
- 分镜预览 `preview/sc01_4.1.png … sc14_4.12.png` + `preview/index.html`（`build_storyboard.py` 生成）。
- 口播字幕稿 `script/s4-口播字幕稿.md`（237 行）。
- 文档：`README.md`（定位 / 考纲边界 / 目录 / 构建 / 场景一览 / 约束）、本 `CHANGELOG.md`。

### Fixed
- 预览目检后修版式：4.2 二维奇偶红框错位（错一格）→ 对准 (第 2 行, 第 3 列) 交叉点；4.5「传播时延」chip 被回退卡遮住 → 改为 CSMA 面板整框高亮，WiFi 卡上移避免压底条；4.6 条形图卡与结论条重叠 → 收短条形卡并下移结论条；4.8a 三个 chip 叠在同一行 → 「A 判断」左置、「R 拆帧」右对齐；4.9 右侧 chips 溢出到步骤卡 → 4 个 chip 收进帧格式卡竖排，「MAC 协议」chip 移到步骤卡右上；4.9a 去掉压箭头的「端口 n」标签并上下错开双向箭头；4.10 VLAN / 数据中心两枚 chip 超出面板 → 上移入框。
- 4.6 结论 `show` 少 1 句（10 句 say / 9 句 show）→ 拆出「反过来：链路长 + 帧短 → d 大 → 效率低」补齐一一对应。
- 4.6 `items` 重复叠加同一公式块（Calc / c1e 重复出现）→ 重写 `s46()` 为逐句递进。
