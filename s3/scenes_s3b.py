# -*- coding: utf-8 -*-
"""s3 场景 3.6 / 3.7 / 3.7a。"""
from kit import *
from scenes_s3a import node, edge, elab

SCENES = {}


# --------------------------------------------------------------------------- 3.6
def s36():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '为什么分 AS：规模（几十亿前缀，不可能全网跑一个算法）+ 管理自治（每个网络自己说了算）',
             size=19, fill=PURP, weight=800))

    g = R(160, 84, 430, 226, rx=18, fill='#eef4ff', stroke=BLUE_BD, sw=2)
    g += R(670, 84, 230, 100, rx=18, fill=TEAL_BG, stroke=TEAL_BD, sw=2)
    g += R(670, 210, 230, 100, rx=18, fill=AMBER_BG, stroke=AMBER_BD, sw=2)
    g += T(182, 116, 'AS1', size=22, fill=BLUE, weight=800)
    g += T(690, 116, 'AS2', size=22, fill=TEAL, weight=800)
    g += T(690, 242, 'AS3', size=22, fill=AMBER, weight=800)
    # 内部链路（IGP）
    for a, b in [((250, 130), (450, 166)), ((450, 166), (450, 240)),
                 ((450, 240), (250, 280)), ((250, 280), (250, 130))]:
        g += edge(a[0], a[1], b[0], b[1], '#93a4bb', sw=3)
    # eBGP 链路
    g += edge(276, 130, 754, 134, PURP, sw=3, dash='9 7')
    g += edge(276, 280, 754, 260, PURP, sw=3, dash='9 7')
    g += elab(610, 116, 'eBGP', fill=PURP_BG, color=PURP)
    g += elab(610, 284, 'eBGP', fill=PURP_BG, color=PURP)
    for (x, y, n) in [(250, 130, '1a'), (250, 280, '1b'), (450, 166, '1c'), (450, 240, '1d'),
                      (780, 134, '2a'), (780, 260, '3a')]:
        g += node(x, y, n, BLUE if y != 134 and y != 260 else TEAL, r=26, fill=WHITE, size=19)

    chip_gw = chip(140, 322, '网关路由器 1a、1b：连其它 AS（eBGP + iBGP）', BLUE, BLUE_BG, size=16, h=36, pad=14)
    chip_in = chip(540, 322, '内部路由器 1c、1d：只跑 OSPF', TEAL, TEAL_BG, size=16, h=36, pad=14)

    a = card(940, 52, 840, 148, 'intra-AS 与 inter-AS',
             ['intra-AS：同一 AS 内跑同一种内部协议（域内）',
              'inter-AS：AS 之间，由网关路由器负责（域间）',
              '域内协议：RIP、EIGRP、OSPF、IS-IS —— 最常考 OSPF'],
             color=BLUE, tsize=21, size=17, gap=26)
    a_hl = hlbox(958, 150, 800, 30, AMBER, rx=8, sw=2.5)

    b = card(940, 216, 840, 148, 'OSPF：链路状态 · 公开标准',
             ['每台路由器向整个 AS 洪泛链路状态通告 LSA',
              '掌握完整拓扑后用 Dijkstra 算表；代价度量可用带宽、时延',
              'LSA 直接承载在 IP 上（不用 TCP/UDP）；所有消息需认证'],
             color=TEAL, tsize=21, size=17, gap=26)
    b_hl = hlbox(958, 314, 800, 30, AMBER, rx=8, sw=2.5)

    d = card(140, 370, 760, 144, '层次 OSPF：两级结构',
             ['区域 area + 骨干 backbone（area 0）',
              '洪泛只在区域内；区域边界路由器 ABR 把距离汇总后通告到骨干',
              '内部路由器只知本区域拓扑；去外部先交给 ABR'],
             color=PURP, tsize=21, size=17, gap=26)
    d_hl1 = hlbox(158, 466, 720, 30, AMBER, rx=8, sw=2.5)
    d_hl2 = hlbox(158, 492, 720, 30, AMBER, rx=8, sw=2.5)

    c9a = chip(940, 386, '分层的好处：转发表更小 + 洪泛范围受控', TEAL, TEAL_BG, size=17, h=38, pad=14)
    c9b = chip(940, 438, '跨 AS 的路由 → 交给 BGP（下一节 3.7）', PURP, PURP_BG, size=17, h=38, pad=14)

    items = [
        (0, top),
        (1, g),
        (2, chip_gw + chip_in + a, 'fade', 0.0),
        (3, a_hl),
        (4, b + b_hl, 'fade', 0.0),
        (5, b_hl),
        (6, d, 'left'),
        (7, d_hl1),
        (8, d_hl2),
        (9, c9a + c9b),
    ]
    return dict(static='', items=items)


SCENES['3.6'] = s36


# --------------------------------------------------------------------------- 3.7
def s37():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, 'BGP（Border Gateway Protocol）：域间路由协议 —— 「把 Internet 粘在一起的胶水」，路径向量，半永久 TCP 会话',
             size=19, fill=PURP, weight=800))

    g = panel(140, 56, 720, 300)
    g += R(160, 76, 420, 260, rx=18, fill='#eef4ff', stroke=BLUE_BD, sw=2)
    g += R(660, 76, 180, 110, rx=18, fill=TEAL_BG, stroke=TEAL_BD, sw=2)
    g += R(660, 240, 180, 100, rx=18, fill=AMBER_BG, stroke=AMBER_BD, sw=2)
    g += T(180, 106, 'AS1', size=21, fill=BLUE, weight=800)
    g += T(678, 106, 'AS2', size=21, fill=TEAL, weight=800)
    g += T(678, 270, 'AS3', size=21, fill=AMBER, weight=800)
    # iBGP 会话（AS1 内全互联）
    for a, b in [((250, 132), (250, 286)), ((250, 132), (450, 208)), ((250, 286), (450, 208))]:
        g += edge(a[0], a[1], b[0], b[1], PURP, sw=2.5, dash='8 6')
    # eBGP 会话
    g += edge(276, 132, 724, 132, TEAL, sw=3, dash='9 7')
    g += edge(276, 286, 724, 292, TEAL, sw=3, dash='9 7')
    g += node(250, 132, '1a', BLUE, r=25, fill=WHITE, size=19)
    g += node(250, 286, '1b', BLUE, r=25, fill=WHITE, size=19)
    g += node(450, 208, '1c', BLUE, r=25, fill=WHITE, size=19)
    g += node(740, 132, '2a', TEAL, r=25, fill=WHITE, size=19)
    g += node(740, 292, '3a', AMBER, r=25, fill=WHITE, size=19)
    g += elab(350, 176, 'iBGP', fill=PURP_BG, color=PURP, size=15)
    g += elab(520, 114, 'eBGP', fill=TEAL_BG, color=TEAL, size=15)
    g += elab(520, 304, 'eBGP', fill=TEAL_BG, color=TEAL, size=15)

    lg1 = chip(140, 366, 'eBGP 会话：跨 AS（1a↔2a、1b↔3a）', TEAL, TEAL_BG, size=16, h=36, pad=14)
    lg2 = chip(490, 366, 'iBGP 会话：AS1 内两两（1a/1b/1c）', PURP, PURP_BG, size=16, h=36, pad=14)
    c_gw = chip(140, 412, '网关路由器两个都跑；会话 = 半永久 TCP 连接', BLUE, BLUE_BG, size=16, h=36, pad=14)

    c1 = card(880, 56, 900, 132, '四种报文',
              ['OPEN：建立 TCP 连接并认证发送方',
               'UPDATE：通告新路径，或撤销旧路径',
               'KEEPALIVE：无 UPDATE 时保活；NOTIFICATION：报错 / 关闭'],
              color=BLUE, tsize=20, size=16, gap=25)
    c2 = card(880, 204, 900, 132, '两个路径属性（路由 = 前缀 + 属性）',
              ['AS-PATH：经过的 AS 列表（看到自己在里面 → 成环，丢弃）',
               'NEXT-HOP：通向下一跳 AS 的 AS 内路由器（网关）地址',
               'AS-PATH 越长越不优先；NEXT-HOP 用于热土豆比较'],
              color=TEAL, tsize=20, size=16, gap=25)
    c3 = card(880, 352, 900, 114, '收到多条路由时的选择顺序',
              ['① 本地偏好（策略，只做了解）→ ② 最短 AS-PATH → ③ 最近 NEXT-HOP（热土豆）',
               '→ ④ 其它判据'],
              color=PURP, tsize=20, size=16, gap=26)
    c2_hl = hlbox(956, 250, 800, 28, AMBER, rx=8, sw=2.5)
    c3_hl = hlbox(956, 398, 800, 28, AMBER, rx=8, sw=2.5)

    pol = (panel(140, 476, 1640, 46, rx=12, fill=GRAY_BG, stroke=GRAY_BD, shadow=False) +
           T(164, 505, '路由策略（只做了解）：ISP 只为自己的客户承载流量 → 某些路径不通告 ｜ 域内拼性能、域间先看策略；规模大靠分层',
             size=17, fill='#334155', weight=700))

    items = [
        (0, top),
        (1, g),
        (2, lg1 + lg2 + c_gw),
        (3, c1, 'left'),
        (4, c2, 'left'),
        (5, c2_hl),
        (7, c3, 'left'),
        (8, c3_hl),
        (9, pol),
    ]
    return dict(static='', items=items)


SCENES['3.7'] = s37


# --------------------------------------------------------------------------- 3.7a
def s37a():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '例：路由器 1d 在 AS1 内，收到去往同一前缀的三条候选 BGP 路由 —— 怎么选？',
             size=19, fill=PURP, weight=800))

    g = panel(140, 56, 700, 270)
    g += R(160, 76, 440, 236, rx=18, fill='#eef4ff', stroke=BLUE_BD, sw=2)
    g += T(180, 106, 'AS1', size=21, fill=BLUE, weight=800)
    g += T(180, 130, '1d 选路', size=15, fill=TEAL, weight=700)
    # 外部 AS 小框
    for (yy, name, col) in [(100, 'AS3', TEAL), (168, 'AS4', AMBER), (236, 'AS5', PURP)]:
        g += R(650, yy, 160, 42, rx=12, fill=WHITE, stroke=col, sw=2)
        g += T(730, yy + 27, name, size=19, fill=col, weight=800, anchor='middle')
    # 1d 到三个网关的域内链路
    g += edge(230, 190, 470, 120, '#93a4bb', sw=3)
    g += edge(230, 190, 470, 190, '#93a4bb', sw=3)
    g += edge(230, 190, 470, 262, '#93a4bb', sw=3)
    g += elab(345, 148, '4')
    g += elab(350, 190, '1')
    g += elab(345, 240, '2')
    # 网关到外部 AS
    g += edge(496, 120, 648, 121, GRAY, sw=2.5, dash='7 6')
    g += edge(496, 190, 648, 189, GRAY, sw=2.5, dash='7 6')
    g += edge(496, 262, 648, 257, GRAY, sw=2.5, dash='7 6')
    g += node(230, 190, '1d', TEAL, r=26, fill=TEAL_BG, size=20)
    g += node(470, 120, '1a', BLUE, r=25, fill=WHITE, size=19)
    g += node(470, 190, '1b', BLUE, r=25, fill=WHITE, size=19)
    g += node(470, 262, '1c', BLUE, r=25, fill=WHITE, size=19)
    g += T(238, 160, '选择者', size=15, fill=TEAL, weight=700)

    TX, TY = 880, 56
    W = [90, 100, 270, 90, 230, 120]
    head = (R(TX, TY, sum(W), 46, rx=10, fill='#eef2f7', stroke='#e4eaf2', sw=1.5))
    for c, w, cx in zip(['候选', '网关', 'AS-PATH', '长度', '域内距离', '结果'], W,
                        [880, 970, 1070, 1340, 1430, 1660]):
        head += T(cx + w / 2, TY + 29, c, size=17, fill='#475569', weight=700, anchor='middle')
    rows = [
        ['R1', '1a', 'AS3 → AS2', '2', '4', '✗ 并列'],
        ['R2', '1b', 'AS4 → AS2', '2', '1', '✓ 选中'],
        ['R3', '1c', 'AS5 → AS3 → AS2', '3', '2', '✗ 太长'],
    ]
    RY = [TY + 46 + 50 * k for k in range(3)]
    row_svg = []
    for k, r in enumerate(rows):
        s = R(TX, RY[k], sum(W), 50, rx=8, fill=WHITE if k % 2 else '#fbfcfe')
        for i, (c, w, cx) in enumerate(zip(r, W, [880, 970, 1070, 1340, 1430, 1660])):
            s += T(cx + w / 2, RY[k] + 31, c, size=17, fill=(TEAL if (i == 5 and k == 1) else INK),
                   weight=800 if i in (0, 5) else 500, anchor='middle')
        row_svg.append(s)

    hl_r3 = hlbox(876, RY[2] - 3, 908, 56, AMBER, rx=10, sw=3)
    hl_r12 = hlbox(876, RY[0] - 3, 908, 56, AMBER, rx=10, sw=3) + hlbox(876, RY[1] - 3, 908, 56, AMBER, rx=10, sw=3)

    st1 = (panel(880, 268, 900, 46, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
           T(900, 297, '① 本地偏好：三条相同（策略，只做了解） → ② 比 AS-PATH 长度：R3 长 3，淘汰',
             size=17, fill=INK, weight=700))
    st2 = (panel(880, 322, 900, 46, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
           T(900, 351, '③ R1、R2 均长 2 并列 → 比 NEXT-HOP 的域内距离：1 < 4 → 选 R2（热土豆）',
             size=17, fill=INK, weight=700))
    res = (panel(880, 384, 900, 50, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
           T(900, 416, 'NEXT-HOP = 1b → 写入 1d 的转发表；怎么到 1b 由域内 OSPF 负责',
             size=18, fill='#0f5e55', weight=800))

    c_hp = card(140, 342, 700, 100, '热土豆路由 hot potato routing',
                ['多个出口都能到同一目的地时，选本 AS 内代价最小的网关',
                 '尽快把分组「甩」出本 AS，不考虑域间代价'],
                color=AMBER, tsize=20, size=16, gap=26)
    final = (panel(140, 456, 1640, 46, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
             T(164, 485, '选路顺序：本地偏好 → 最短 AS-PATH → 热土豆（策略排在性能前面）',
               size=19, fill=PURP, weight=800))

    items = [
        (0, top + g),
        (1, head + row_svg[0]),
        (2, row_svg[1]),
        (3, row_svg[2]),
        (4, st1 + hl_r3),
        (5, st2 + hl_r12),
        (6, c_hp + hlbox(1656, RY[1] - 2, 124, 54, TEAL, rx=10, sw=3)),
        (7, res),
        (8, final),
    ]
    return dict(static='', items=items)


SCENES['3.7a'] = s37a
