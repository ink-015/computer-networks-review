# -*- coding: utf-8 -*-
"""s4 场景 4.5 / 4.6 / 4.7 / 4.8 / 4.8a。"""
from kit import *
from scenes_s4a import node, edge, elab

SCENES = {}


# --------------------------------------------------------------------------- 4.5
def s45():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '随机接入 random access：不划分、不排队，谁有数据谁就发 —— 撞了就重传',
             size=19, fill=PURP, weight=800))

    # 面板 1：纯 ALOHA
    y = 56
    p1 = panel(140, y, 910, 94)
    p1 += T(158, y + 28, '纯 ALOHA', size=18, fill=BLUE, weight=800)
    p1 += R(230, y + 34, 120, 14, rx=7, fill=BLUE_BG, stroke=BLUE, sw=2)
    p1 += T(350 + 8, y + 46, 'A', size=13, fill=BLUE, weight=800)
    p1 += R(290, y + 52, 120, 14, rx=7, fill=PURP_BG, stroke=PURP, sw=2)
    p1 += T(290 - 16, y + 64, 'B', size=13, fill=PURP, weight=800)
    p1 += hlbox(290, y + 32, 60, 36, RED, rx=6, sw=2.5)
    p1 += T(290 - 16, y + 24, '重叠 → 碰撞', size=13, fill=RED, weight=800)
    p1 += T(480, y + 42, '想发就发；碰撞窗口 = 2 个帧时', size=17, fill='#334155', weight=700)
    p1 += T(480, y + 70, '效率 1/(2e) ≈ 0.18', size=18, fill=RED, weight=800)

    # 面板 2：时隙 ALOHA
    y = 158
    p2 = panel(140, y, 910, 94)
    p2 += T(158, y + 28, '时隙 ALOHA', size=18, fill=BLUE, weight=800)
    st = [('A', TEAL_BG, TEAL_BD, TEAL), ('撞', RED_BG, RED_BD, RED), ('B', TEAL_BG, TEAL_BD, TEAL),
          ('空', WHITE, GRAY_BD, DIM), ('撞', RED_BG, RED_BD, RED), ('A', TEAL_BG, TEAL_BD, TEAL)]
    for i, (s, f, b, c) in enumerate(st):
        bx = 180 + i * 62
        dash = ' stroke-dasharray="5 4"' if s == '空' else ''
        p2 += R(bx, y + 30, 56, 40, rx=8, fill=f, stroke=b, sw=2, extra=dash.strip())
        p2 += T(bx + 28, y + 57, s, size=17, fill=c, weight=800, anchor='middle')
    p2 += T(580, y + 42, '只在时隙起点发（需时钟同步）', size=17, fill='#334155', weight=700)
    p2 += T(580, y + 70, '碰撞窗口 = 1 个帧时 → 效率 1/e ≈ 0.37', size=18, fill=AMBER, weight=800)

    # 面板 3：CSMA
    y = 260
    p3 = panel(140, y, 910, 94)
    p3 += T(158, y + 28, 'CSMA', size=18, fill=BLUE, weight=800)
    p3 += hline(180, y + 62, 560, y + 62, GRAY_BD, 2)
    p3 += R(200, y + 36, 120, 24, rx=6, fill=GRAY_BG, stroke=GRAY_BD, sw=2)
    p3 += T(260, y + 53, '信道忙', size=14, fill=GRAY, weight=700, anchor='middle')
    p3 += R(400, y + 36, 120, 24, rx=6, fill=BLUE_BG, stroke=BLUE, sw=2)
    p3 += T(460, y + 53, '空闲才发', size=14, fill=BLUE, weight=700, anchor='middle')
    p3 += T(322, y + 30, '听 → 等', size=13, fill=MUT, weight=700)
    p3 += T(580, y + 42, '先听后发：忙就等，空闲才发整帧', size=17, fill='#334155', weight=700)
    p3 += T(580, y + 70, '传播时延 → 仍可能撞', size=17, fill=RED, weight=800)

    # 面板 4：CSMA/CD
    y = 362
    p4 = panel(140, y, 910, 94)
    p4 += T(158, y + 28, 'CSMA/CD', size=18, fill=BLUE, weight=800)
    p4 += hline(180, y + 64, 560, y + 64, GRAY_BD, 2)
    p4 += R(196, y + 38, 78, 24, rx=6, fill=BLUE_BG, stroke=BLUE, sw=2)
    p4 += T(235, y + 55, '发送', size=14, fill=BLUE, weight=700, anchor='middle')
    p4 += T(274, y + 74, '撞!', size=14, fill=RED, weight=800)
    p4 += R(290, y + 38, 40, 24, rx=6, fill=RED, stroke=RED, sw=2)
    p4 += T(310, y + 55, 'jam', size=13, fill=WHITE, weight=800, anchor='middle')
    p4 += R(344, y + 38, 84, 24, rx=6, fill=AMBER_BG, stroke=AMBER_BD, sw=2)
    p4 += T(386, y + 55, '退避', size=14, fill=AMBER, weight=700, anchor='middle')
    p4 += R(444, y + 38, 100, 24, rx=6, fill=BLUE_BG, stroke=BLUE, sw=2)
    p4 += T(494, y + 55, '重发', size=14, fill=BLUE, weight=700, anchor='middle')
    p4 += T(580, y + 42, '边发边听：撞了立刻停 + 阻塞信号', size=17, fill='#334155', weight=700)
    p4 += T(580, y + 70, '+ 二进制指数回退重发', size=17, fill=BLUE, weight=800)

    # 右：效率阶梯
    eff = panel(1080, 56, 700, 150)
    eff += T(1104, 88, '一条共享信道最多能用多少', size=18, fill=INK, weight=800)
    for i, (nm, v, col) in enumerate([('纯 ALOHA', 0.18, RED), ('时隙 ALOHA', 0.37, AMBER), ('CSMA/CD → 1', 1.0, TEAL)]):
        by = 106 + i * 30
        eff += T(1104, by + 16, nm, size=15, fill='#334155', weight=700)
        w = max(8, int(v * 330))
        eff += R(1236, by, w, 20, rx=6, fill=col, op=0.85 if col != TEAL else 0.55)
        eff += T(1236 + w + 10, by + 16, ('%.2f' % v) if v < 1 else '→ 1', size=16, fill=col, weight=800)

    # 右：二进制指数回退
    back = card(1080, 218, 700, 152, '二进制指数回退',
                ['第 m 次碰撞 → 从 {0, 1, …, 2^m − 1} 随机取 K',
                 '等 K × 512 比特时间后重发',
                 'm = 1 → {0,1}；m = 2 → {0,1,2,3}；m = 3 → 0…7'],
                color=BLUE, tsize=19, size=16, gap=28)
    back2 = T(1106, 348, '→ 碰撞越多，区间越大，自适应负载', size=15, fill=BLUE, weight=800)

    wifi = card(1080, 378, 700, 84, '为什么无线不用 CSMA/CD',
                ['发送时收不到别人的信号，无法边发边听 → WiFi 用 CSMA/CA'],
                color=AMBER, tsize=18, size=15, gap=26)

    bottom = (panel(140, 468, 1640, 44, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
              T(164, 496, '顺序：ALOHA → CSMA（先听后发）→ CSMA/CD（边发边听，撞了立刻停）',
                size=19, fill='#0f5e55', weight=800))

    items = [
        (0, top),
        (1, p1),
        (2, p2 + eff),
        (3, p3),
        (4, hlbox(140, 260, 910, 94, RED, rx=18, sw=3)),
        (5, p4),
        (6, back),
        (7, back2),
        (8, wifi),
        (9, bottom),
    ]
    return dict(static='', items=items)


SCENES['4.5'] = s45


# --------------------------------------------------------------------------- 4.6
def s46():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '两个必背效率结论：CSMA/CD 的 E = 1/(1+5d) ｜ 时隙 ALOHA 的 1/e ｜ 纯 ALOHA 的 1/(2e)',
             size=19, fill=PURP, weight=800))

    # 左：CSMA/CD 效率
    form = panel(140, 56, 760, 136)
    form += T(164, 90, '① CSMA/CD 效率', size=18, fill=MUT, weight=800)
    form += T(520, 154, 'E = 1 / (1 + 5d)', size=46, fill=BLUE, weight=800, anchor='middle', mono=True)

    calc_bg = panel(140, 204, 760, 234)
    line1 = T(164, 240, 'd = t_prop / t_trans：传播时延 ÷ 传输时延', size=18, fill='#334155', weight=700)
    calc3 = (T(164, 278, 'd = 0.5 → E = 1 / (1 + 2.5) = 1 / 3.5', size=20, fill=BLUE, weight=800) +
             T(164, 312, '           ≈ 0.286 = 28.6%', size=20, fill=BLUE, weight=800))
    calc4 = T(164, 350, 'd → 0 时 E → 1：传播时延越小、帧越长，越高效', size=17, fill=TEAL, weight=800)
    calc5 = (T(164, 380, '反过来：链路长 + 帧短 → d 大 → 效率低', size=16, fill=RED, weight=700) +
             chip(164, 394, '常考：给 d 求 E，或给 E 反推 d', GRAY, GRAY_BG, size=14, h=30, pad=11))

    # 右：1/e
    c1e = panel(920, 56, 860, 240)
    c1e += T(944, 90, '② 时隙 ALOHA 的 1/e 现象', size=19, fill=AMBER, weight=800)
    c1e += T(944, 134, 'P(某节点成功) = p · (1 − p)^(N−1)', size=21, fill=INK, weight=800)
    c1e += T(944, 174, 'P(任一节点成功) = N · p · (1 − p)^(N−1)', size=21, fill=INK, weight=800)
    c1e_b = (T(944, 218, 'p = 1/N 时最大 = (1 − 1/N)^(N−1)', size=21, fill=AMBER, weight=800) +
             T(944, 266, 'N → ∞  ⇒  1/e ≈ 0.37', size=26, fill=AMBER, weight=800))

    bars = panel(920, 308, 860, 152)
    bars += T(944, 336, '一条共享信道的最大利用率', size=17, fill=MUT, weight=800)
    for i, (nm, v, col) in enumerate([('纯 ALOHA', 0.18, RED), ('时隙 ALOHA', 0.37, AMBER), ('CSMA/CD (d→0)', 1.0, TEAL)]):
        by = 352 + i * 34
        bars += T(1108, by + 18, nm, size=15, fill='#334155', weight=700, anchor='end')
        w = int(v * 440)
        bars += R(1122, by, w, 22, rx=6, fill=col, op=0.85 if v < 1 else 0.55)
        bars += T(1122 + w + 10, by + 18, ('%.2f' % v) if v < 1 else '→ 1', size=16, fill=col, weight=800)
    bars += hline(1562, 344, 1562, 444, GRAY, 2, dash='6 5')

    bottom = (panel(140, 476, 1640, 44, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
              T(164, 504, '记牢：CSMA/CD 的 1/(1+5d) ｜ 时隙 ALOHA 的 0.37 ｜ 纯 ALOHA 的 0.18',
                size=19, fill='#0f5e55', weight=800))

    items = [
        (0, top),
        (1, form),
        (2, calc_bg + line1),
        (3, calc3),
        (4, calc4),
        (5, calc5),
        (6, c1e),
        (7, c1e_b),
        (8, bars),
        (9, bottom),
    ]
    return dict(static='', items=items)


SCENES['4.6'] = s46


# --------------------------------------------------------------------------- 4.7
def s47():
    top = (panel(140, 0, 1640, 38, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 26, '轮流访问 taking turns：不划分、不乱抢，排着队来', size=18, fill=PURP, weight=800))

    # 轮询
    lp = panel(140, 46, 810, 176)
    lp += T(164, 78, '轮询 polling', size=19, fill=BLUE, weight=800)
    lp += box(164, 92, 120, 56, 'M', '主节点', color=BLUE, size=22, ssize=13)
    lp += box(520, 76, 110, 36, '节点 1', color=GRAY, fill=GRAY_BG, size=15, tcol=GRAY)
    lp += box(520, 116, 110, 36, '节点 2', color=GRAY, fill=GRAY_BG, size=15, tcol=GRAY)
    lp += box(520, 156, 110, 36, '节点 3', color=GRAY, fill=GRAY_BG, size=15, tcol=GRAY)
    lp += arr(288, 102, 514, 94, BLUE, 3)
    lp += arr(514, 108, 288, 128, TEAL, 3)
    lp += arr(288, 122, 514, 134, BLUE, 3)
    lp += badge(400, 84, '1', BLUE, BLUE_BG, 12, 13)
    lp += badge(400, 130, '2', TEAL, TEAL_BG, 12, 13)
    lp += T(164, 202, '主节点依次问每个节点「要发吗？」，有数据就发回来（蓝牙微微网）',
            size=14, fill=MUT, weight=700)

    # 令牌传递
    rp = panel(970, 46, 810, 176)
    rp += T(994, 78, '令牌传递 token passing', size=19, fill=TEAL, weight=800)
    rp += '<ellipse cx="1375" cy="124" rx="292" ry="56" fill="none" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="8 6"/>'
    rp += node(1665, 124, 'A', TEAL, r=22, fill=TEAL_BG, size=17)
    rp += node(1375, 180, 'B', TEAL, r=22, fill=WHITE, size=17)
    rp += node(1085, 124, 'C', TEAL, r=22, fill=WHITE, size=17)
    rp += node(1375, 68, 'D', TEAL, r=22, fill=WHITE, size=17)
    rp += R(1524, 82, 54, 26, rx=8, fill=AMBER_BG, stroke=AMBER_BD, sw=2)
    rp += T(1551, 100, 'token', size=12, fill=AMBER, weight=800, anchor='middle')
    rp += T(994, 208, '持有令牌才能发，发完把令牌传给下一个', size=14, fill=MUT, weight=700)

    tab, yend = table(140, 232, ['协议', '低负载', '高负载', '主要缺点 / 特点'],
                      [['信道划分', '浪费（空闲时隙 / 频带）', '公平高效，各得一份', '低负载低效；TDMA 需同步'],
                       ['随机接入', '好：单节点可占满 R', '碰撞多、开销大', 'ALOHA 低效；CD 受 d 影响'],
                       ['轮流访问', '尚可（有开销）', '尚可（公平、有界）', '轮询 / 令牌开销、时延、单点故障']],
                      [220, 480, 480, 460], rh=42, hh=42, size=17, hsize=17)

    redchip = chip(1760, 4, '缺点：开销 · 时延 · 单点故障', RED, RED_BG, size=15, h=30, pad=12, anchor='end')
    hl = hlbox(140, 232 + 42 + 2 * 42, 1640, 42, TEAL, rx=8, sw=3)
    bottom = (panel(140, 436, 1640, 44, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
              T(164, 464, '低负载选随机接入 ｜ 高负载选信道划分 ｜ 要折中就选轮流访问',
                size=19, fill='#0f5e55', weight=800))

    items = [
        (0, top),
        (1, lp),
        (2, rp),
        (3, redchip),
        (4, tab),
        (5, hl),
        (6, bottom),
    ]
    return dict(static='', items=items)


SCENES['4.7'] = s47


# --------------------------------------------------------------------------- 4.8
def s48():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, 'MAC 地址：48 位 = 6 组十六进制（如 1A-2F-BB-76-09-AD），烧在网卡 ROM，IEEE 分配保证唯一',
             size=19, fill=PURP, weight=800))

    # 左上：MAC
    lp = panel(140, 56, 800, 150)
    lp += T(540, 104, '1A-2F-BB-76-09-AD', size=40, fill=INK, weight=800, anchor='middle', mono=True)
    lp += T(540, 130, '48 位 = 6 组十六进制（前 3 组 OUI 厂商 ｜ 后 3 组序列号）', size=14, fill=MUT, weight=700, anchor='middle')

    c_rom = chip(164, 148, '烧在 ROM · IEEE 分配 · 全球唯一', BLUE, BLUE_BG, size=14, h=28, pad=11)
    c_port = chip(476, 148, '扁平 · 可移植 → 像身份证号', TEAL, TEAL_BG, size=14, h=28, pad=11)

    # 右上：MAC vs IP
    rp = panel(960, 56, 820, 150)
    rp += T(984, 88, 'MAC：48 位 · 扁平 · 烧在网卡 · 换局域网不变 → 像身份证号', size=15, fill=BLUE, weight=800)
    rp += T(984, 118, 'IP：32 位 · 层次化 · 取决于子网 · 换子网要换 → 像邮政地址', size=15, fill=PURP, weight=800)
    rp += T(984, 152, '所以：IP 端到端不变，MAC 每一跳都变', size=18, fill=INK, weight=800)
    rp += T(984, 182, 'MAC 用于同一子网内「接口到接口」；IP 用于端到端', size=15, fill=MUT, weight=700)

    # 中左：ARP 表
    at = panel(140, 214, 800, 186)
    at += T(164, 246, 'A 的 ARP 表：<IP 地址, MAC 地址, TTL>（TTL 典型 20 分钟）', size=16, fill=INK, weight=800)
    at_t, ay = table(156, 258, ['IP 地址', 'MAC 地址', 'TTL'],
                     [['222.222.222.221', '88-8F-54-6A-2B-11', '13:44:00'],
                      ['222.222.222.223', '5C-66-AB-90-77-3D', '13:52:00'],
                      ['222.222.222.222', '1A-2F-BB-76-09-AD', '14:01:00']],
                     [230, 310, 170], rh=34, hh=34, size=15, hsize=15)
    at += at_t
    hl_row3 = hlbox(152, 258 + 34 + 2 * 34, 720, 34, TEAL, rx=7, sw=2.5)

    # 中右：ARP 流程
    ap = panel(960, 214, 820, 186)
    ap += T(984, 246, 'ARP：已知 B 的 IP → 求同一子网内 B 的 MAC', size=17, fill=INK, weight=800)
    b1 = (R(984, 258, 772, 54, rx=10, fill=RED_BG, stroke=RED_BD, sw=2) +
          T(1000, 280, '① 广播 ARP 请求：目的 MAC = FF-FF-FF-FF-FF-FF（全 F）', size=15, fill=RED, weight=800) +
          T(1000, 302, '    内容：谁是 222.222.222.222？告诉我你的 MAC（附上 A 的 MAC）', size=13, fill='#7f1d1d', weight=600))
    b2 = (R(984, 320, 772, 54, rx=10, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
          T(1000, 342, '② B 单播应答：只发给 A，报上自己的 MAC', size=15, fill=TEAL, weight=800) +
          T(1000, 364, '    同网段所有节点都收到请求，只有 B 认出自己的 IP → 只有 B 回答', size=13, fill='#0f5e55', weight=600))

    bar1 = (panel(140, 412, 1640, 42, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(164, 439, 'ARP 只解决同一子网内「接口到接口」；跨子网时要先查默认网关的 MAC',
              size=18, fill=AMBER, weight=800))
    bar2 = (panel(140, 460, 1640, 42, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(164, 487, '结论：IP 地址端到端不变，MAC 地址每一跳都要变',
              size=18, fill='#0f5e55', weight=800))

    items = [
        (0, top + lp),
        (1, c_rom),
        (2, c_port),
        (3, rp),
        (4, ap),
        (5, at),
        (6, b1),
        (7, b2),
        (8, hl_row3),
        (9, bar1),
        (10, bar2),
    ]
    return dict(static='', items=items)


SCENES['4.8'] = s48


# --------------------------------------------------------------------------- 4.8a
def hostbox(x, y, w, h, name, ip, mac, col):
    bg, bd = tone(col)
    return (R(x, y, w, h, rx=14, fill=WHITE, stroke=bd, sw=2) +
            T(x + 18, y + 32, name, size=24, fill=col, weight=800) +
            T(x + 18, y + 56, ip, size=15, fill=INK, weight=700, mono=True) +
            T(x + 18, y + 76, mac, size=15, fill=MUT, weight=700, mono=True))


def field(x, y, w, h, label, val, col, fill):
    bg, bd = tone(col)
    return (R(x, y, w, h, rx=10, fill=fill, stroke=bd, sw=2) +
            T(x + w / 2, y + 18, label, size=12, fill=MUT, weight=700, anchor='middle') +
            T(x + w / 2, y + 42, val, size=17, fill=col, weight=800, anchor='middle', mono=True))


def s48a():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '例：A → R → B，跨两个子网 —— IP 数据报端到端不变，MAC 地址逐跳改写',
             size=19, fill=PURP, weight=800))

    # 拓扑
    tp = panel(140, 56, 1640, 160)
    tp += edge(460, 124, 860, 124, GRAY, 4)
    tp += edge(1160, 124, 1500, 124, GRAY, 4)
    tp += hostbox(200, 82, 260, 84, 'A', '111.111.111.111', 'MAC  AA-00-00-00-00-01', BLUE)
    tp += hostbox(1500, 82, 260, 84, 'B', '222.222.222.222', 'MAC  BB-00-00-00-00-02', TEAL)
    tp += R(860, 74, 300, 104, rx=14, fill=PURP_BG, stroke=PURP_BD, sw=2)
    tp += T(1010, 110, 'R', size=24, fill=PURP, weight=800, anchor='middle')
    tp += T(886, 144, '左 88-11-…', size=14, fill=PURP, weight=800, mono=True)
    tp += T(1134, 144, '右 77-22-…', size=14, fill=PURP, weight=800, mono=True, anchor='end')
    tp += T(1010, 168, '两个接口 / 两个 MAC', size=13, fill=MUT, weight=700, anchor='middle')
    sub1 = T(660, 112, '子网 1', size=14, fill=MUT, weight=800, anchor='middle')
    sub2 = T(1330, 112, '子网 2', size=14, fill=MUT, weight=800, anchor='middle')
    gw = ''

    # 帧 1
    f1 = panel(140, 224, 810, 170)
    f1 += T(164, 258, '第 1 帧（A → R 左）', size=19, fill=BLUE, weight=800)
    f1 += field(164, 270, 180, 52, '目的 MAC', '88-11-…', RED, RED_BG)
    f1 += field(348, 270, 180, 52, '源 MAC', 'AA-00-…', RED, RED_BG)
    f1 += field(532, 270, 180, 52, 'IP 源', '111.111.111.111', BLUE, WHITE)
    f1 += field(716, 270, 180, 52, 'IP 目的', '222.222.222.222', BLUE, WHITE)
    f1 += T(164, 350, '目的 MAC = 默认网关（R 左接口）；IP 已是端到端 A → B', size=15, fill='#334155', weight=700)
    f1 += T(164, 374, 'A 先用 ARP 拿到 R 左接口的 MAC，再封装这一帧', size=15, fill=MUT, weight=700)

    # 帧 2
    f2 = panel(970, 224, 810, 170)
    f2 += T(994, 258, '第 2 帧（R 右 → B）', size=19, fill=TEAL, weight=800)
    f2 += field(994, 270, 180, 52, '目的 MAC', 'BB-00-…', RED, RED_BG)
    f2 += field(1178, 270, 180, 52, '源 MAC', '77-22-…', RED, RED_BG)
    f2 += field(1362, 270, 180, 52, 'IP 源', '111.111.111.111', BLUE, WHITE)
    f2 += field(1546, 270, 180, 52, 'IP 目的', '222.222.222.222', BLUE, WHITE)
    f2 += T(994, 350, 'R 拆帧 → 看目的 IP = B → 查转发表 → 右接口重新封装', size=15, fill='#334155', weight=700)
    f2 += T(994, 374, '源 MAC 换成 R 右接口，目的 MAC 换成 B（也要 ARP）', size=15, fill=MUT, weight=700)

    iphl = (hlbox(532, 268, 366, 56, TEAL, rx=12, sw=3) + hlbox(1362, 268, 366, 56, TEAL, rx=12, sw=3))

    bar1 = (panel(140, 410, 1640, 42, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(164, 437, 'IP 数据报一个字节都没变 → 结论：IP 端到端不变，MAC 每一跳换成该链路两端的地址',
              size=18, fill='#0f5e55', weight=800))
    bar2 = (panel(140, 458, 1640, 42, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(164, 485, '注意：变的是链路层帧头；IP 首部只在 NAT 这类设备处才会改',
              size=18, fill=AMBER, weight=800))

    items = [
        (0, top + tp),
        (1, sub1 + sub2 + chip(380, 168, 'A 判断：B 不在本子网 → 交给默认网关（R 左接口）', BLUE, BLUE_BG,
                               size=15, h=30, pad=12)),
        (2, f1),
        (3, chip(1740, 172, 'R：拆帧 → 看目的 IP = B → 查转发表 → 右接口转出', PURP, PURP_BG,
                 size=15, h=30, pad=12, anchor='end')),
        (4, f2),
        (5, iphl),
        (6, bar1),
        (7, bar2),
    ]
    return dict(static='', items=items)


SCENES['4.8a'] = s48a
