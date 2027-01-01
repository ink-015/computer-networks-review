# -*- coding: utf-8 -*-
"""s1 场景 1.3 / 1.4 / 1.4a —— TCP 首部布局、标志位与序号、序号算例。"""
from kit import *

SCENES = {}


def hl(x, y, w, h, color=BLUE, rx=12, sw=3):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}" fill-opacity="0.10" '
            f'stroke="{color}" stroke-width="{sw}"/>')


# --------------------------------------------------------------------------- 1.3
def s13():
    rows = [
        (8, [(0, 530, '源端口 16', BLUE), (530, 530, '目的端口 16', TEAL)], ''),
        (74, [(0, 1060, '序号 seq · 32 位', INK)], ''),
        (140, [(0, 1060, '确认号 ack · 32 位', INK)], ''),
        (206, [(0, 132, '首部长度 4', AMBER), (132, 99, '保留 3', GRAY), (231, 298, '标志位 9', AMBER),
                (529, 531, '接收窗口 rwnd · 16 位', PURP)], ''),
        (272, [(0, 530, '校验和 16', BLUE), (530, 530, '紧急数据指针 16', GRAY)], ''),
        (338, [(0, 1060, '选项（最多 40 字节）', GRAY)], 'dash'),
        (404, [(0, 1060, '数据（可变长）', GRAY)], 'light'),
    ]
    g = []
    X0 = 170
    for ri, (y, cells, style) in enumerate(rows):
        g.append(T(152, y + 36, str(ri + 1), size=18, fill=DIM, weight=700, anchor='end', mono=True))
        for dx, w, label, c in cells:
            if style == 'dash':
                g.append(R(X0 + dx, y, w, 56, rx=10, fill='#fbfcfe', stroke='#94a3b8', sw=2))
                g.append(R(X0 + dx, y, w, 56, rx=10, fill='none', stroke='#94a3b8', sw=2,
                           extra='stroke-dasharray="8 6"'))
                g.append(T(X0 + dx + w / 2, y + 36, label, size=22, fill=GRAY, weight=700, anchor='middle'))
            elif style == 'light':
                g.append(R(X0 + dx, y, w, 56, rx=10, fill='#eef2f7', stroke='#cbd5e1', sw=2))
                g.append(T(X0 + dx + w / 2, y + 36, label, size=22, fill=GRAY, weight=700, anchor='middle'))
            else:
                g.append(R(X0 + dx, y, w, 56, rx=10, fill=WHITE, stroke=BLUE_BD, sw=2))
                fs = 22 if w > 400 else 18
                g.append(T(X0 + dx + w / 2, y + 36, label, size=fs, fill=c, weight=800, anchor='middle'))
    grid = ''.join(g)

    cards = []
    cards.append((0, panel(1270, 8, 530, 92, rx=18, shadow=False) +
                  T(1298, 46, '首部长度 20 ~ 60 字节', size=27, fill=INK, weight=800) +
                  T(1298, 80, '固定 20 字节 + 选项最多 40 字节', size=20, fill=MUT)))
    cards.append((1, hl(160, 4, 1080, 64)))
    cards.append((2, hl(160, 70, 1080, 132), 'fade'))
    cards.append((3, hl(160, 202, 1080, 64), 'fade'))
    cards.append((4, hl(160, 268, 1080, 64), 'fade'))
    cards.append((5, hl(160, 334, 1080, 132), 'fade'))

    # 右侧卡片
    rcards = {
        3: (panel(1270, 110, 530, 84, rx=18, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(1296, 148, 'rwnd：第 4 行，16 位', size=26, fill=AMBER, weight=800) +
            T(1296, 180, '接收方通告自己的空闲缓冲', size=19, fill=AMBER)),
        5: (panel(1270, 204, 530, 128, rx=18, fill=WHITE, stroke=LINE, shadow=False) +
            T(1296, 238, '常见选项（最多 40 字节）', size=21, fill=MUT, weight=700) +
            chip(1296, 252, 'MSS', BLUE, BLUE_BG, size=19, h=34) +
            chip(1410, 252, '窗口扩大', BLUE, BLUE_BG, size=19, h=34) +
            chip(1534, 252, 'SACK', BLUE, BLUE_BG, size=19, h=34) +
            chip(1640, 252, '时间戳', BLUE, BLUE_BG, size=19, h=34) +
            T(1296, 316, '选项让首部变长 → 首部长度字段说明几行', size=19, fill=MUT)),
        6: (panel(1270, 342, 530, 92, rx=18, fill=WHITE, stroke=LINE, shadow=False) +
            T(1296, 374, '速记', size=19, fill=MUT, weight=700) +
            T(1296, 414, 'seq 行 2 · ack 行 3 · rwnd 行 4', size=24, fill=INK, weight=800)),
        7: (panel(1270, 444, 530, 78, rx=18, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
            T(1296, 478, '首部长度 = 7 → 7 × 4 = 28 字节', size=23, fill=PURP, weight=800) +
            T(1296, 508, '其中选项：28 − 20 = 8 字节', size=20, fill=PURP)),
        8: (panel(1270, 532, 530, 58, rx=16, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
            T(1296, 568, '校验和同 UDP：加伪首部，16 位反码求和', size=21, fill=BLUE, weight=700)),
    }
    for k, v in rcards.items():
        cards.append((k, v, 'fade', 0.12))

    items = [(0, grid)]
    items += cards
    return dict(static='', items=items)


SCENES['1.3'] = s13


# --------------------------------------------------------------------------- 1.4
def s14():
    flags = [
        ('ACK', ['确认号有效'], BLUE, BLUE_BG, BLUE_BD),
        ('SYN', ['请求建立连接'], TEAL, TEAL_BG, TEAL_BD),
        ('FIN', ['关闭这一方向'], PURP, PURP_BG, PURP_BD),
        ('RST', ['复位：直接掐断连接'], RED, RED_BG, RED_BD),
        ('PSH', ['提示尽快上交应用'], AMBER, AMBER_BG, AMBER_BD),
        ('URG', ['紧急指针有效'], BLUE, BLUE_BG, BLUE_BD),
    ]
    cw = 265
    cards = []
    for i, (nm, lines, c, bg, bd) in enumerate(flags):
        x = 140 + i * (cw + 18)
        s = (panel(x, 8, cw, 136, rx=18, fill=WHITE, stroke=bd, sw=2, shadow=False) +
             T(x + cw / 2, 66, nm, size=38, fill=c, weight=800, anchor='middle', mono=True) +
             ''.join(T(x + cw / 2, 100 + k * 26, ln, size=19, fill=INK, weight=600, anchor='middle')
                     for k, ln in enumerate(lines)))
        cards.append((x, s))
    top4 = ''.join(c for i, (x, c) in enumerate(cards) if i < 4)
    last2 = ''.join(c for i, (x, c) in enumerate(cards) if i >= 4)

    # 字节流标尺
    BAR_Y, BAR_H = 300, 72
    bx = lambda byte: 220 + byte * 4.4
    ruler = (panel(220, BAR_Y, 1500, BAR_H, rx=14, fill='#f1f5f9', stroke='#cbd5e1', shadow=False))
    ticks = []
    for byte in (0, 100, 200, 300):
        ticks.append(hline(bx(byte), BAR_Y + BAR_H, bx(byte), BAR_Y + BAR_H + 12, '#94a3b8', 2))
        ticks.append(T(bx(byte), BAR_Y + BAR_H + 36, str(byte), size=19, fill=MUT, weight=700, anchor='middle',
                       mono=True))
    ticks_svg = ''.join(ticks)

    seg = (R(bx(100), BAR_Y, bx(200) - bx(100), BAR_H, rx=10, fill=AMBER, stroke=AMBER, sw=2.5,
             extra='fill-opacity="0.18"') +
           T((bx(100) + bx(200)) / 2, BAR_Y + 45, '100 – 199 · 100 字节', size=24, fill=AMBER, weight=800,
             anchor='middle'))
    nextseg = (R(bx(200), BAR_Y, bx(300) - bx(200), BAR_H, rx=10, fill='none', stroke=BLUE_BD, sw=2.5,
                 extra='stroke-dasharray="10 8"') +
               T((bx(200) + bx(300)) / 2, BAR_Y + 45, '下一段 seq = 200', size=22, fill=BLUE, weight=700,
                 anchor='middle'))

    items = [
        (0, top4),
        (1, last2 + chip(140, 154, 'C、E = ECN 拥塞通知位（和 ECN 配合）', GRAY, GRAY_BG, size=20, h=42, pad=18)),
        (2, ruler + ticks_svg + chip(140, 206, 'TCP 把数据看成有序字节流：序号按字节计，不按段计', BLUE, BLUE_BG,
                                     size=22, h=50, pad=22)),
        (3, seg + chip(140, 426, 'seq = 100：本段首字节在字节流中的编号', AMBER, AMBER_BG, size=22, h=50, pad=22)),
        (4, chip(140, 486, 'SYN、FIN 各消耗 1 个序号 → 握手 / 挥手时确认号 +1', PURP, PURP_BG, size=22, h=50, pad=22)),
        (5, nextseg + arrow_path(690, 286, 1094, 286, TEAL, sw=3, head=12) +
            T(1120, 278, '← ack = 200：期望对方下一个发的字节', size=21, fill=TEAL, weight=700) +
            chip(880, 426, 'ack = 200：199 及以前全部按序收到（累积确认）', TEAL, TEAL_BG, size=22, h=50, pad=22)),
        (6, chip(140, 544, 'ack = 已按序收到的最后字节 + 1；可捎带在数据段中，不必单独发', BLUE, BLUE_BG, size=21,
                 h=48, pad=20)),
    ]
    return dict(static='', items=items)


SCENES['1.4'] = s14


# --------------------------------------------------------------------------- 1.4a
def s14a():
    items = []
    # 车道上方的说明标签（静态）
    lanes_label = (T(140, 96, 'A → B', size=26, fill=INK, weight=800, mono=True) +
                   T(140, 300, '中途丢了一段', size=24, fill=INK, weight=800) +
                   T(140, 448, '反向 B → A', size=24, fill=INK, weight=800))
    # 车道1：段 100–199
    seg1 = (T(340, 150, '100', size=18, fill=MUT, weight=700, anchor='middle', mono=True) +
            T(840, 150, '199', size=18, fill=MUT, weight=700, anchor='end', mono=True) +
            R(340, 52, 500, 84, rx=12, fill=AMBER, stroke=AMBER, sw=2.5, extra='fill-opacity="0.16"') +
            T(590, 104, 'seq = 100 · 100 字节', size=27, fill=AMBER, weight=800, anchor='middle'))
    seg2 = (R(840, 52, 500, 84, rx=12, fill='none', stroke=BLUE_BD, sw=2.5, extra='stroke-dasharray="10 8"') +
            T(1090, 104, '下一段 seq = 200', size=24, fill=BLUE, weight=700, anchor='middle'))
    ack = (arrow_path(830, 202, 352, 202, TEAL, sw=3.5, head=13) +
           T(840, 184, 'B 回 ack = 200（期望下一次收到 200）', size=22, fill=TEAL, weight=700, anchor='end'))
    # 车道3：缺口
    got = (R(340, 262, 235, 80, rx=12, fill=TEAL, stroke=TEAL, sw=2.5, extra='fill-opacity="0.16"') +
           T(457, 310, '收到 100–146', size=22, fill='#0f5e55', weight=800, anchor='middle'))
    gap = (R(575, 262, 265, 80, rx=12, fill=RED, stroke=RED, sw=2.5,
             extra='fill-opacity="0.10" stroke-dasharray="9 7"') +
           T(708, 310, '缺 147–199', size=22, fill=RED, weight=800, anchor='middle') +
           hline(575, 246, 575, 258, RED, 2.5) +
           T(575, 238, 'ack 停在 147', size=22, fill=RED, weight=800, anchor='middle'))
    # 车道4：反向
    rev = (R(340, 400, 1000, 80, rx=12, fill=PURP, stroke=PURP, sw=2.5, extra='fill-opacity="0.14"') +
           T(840, 448, 'seq = 500 · 200 字节（500–699）', size=25, fill=PURP, weight=800, anchor='middle') +
           T(1358, 448, 'A 回 ack = 700', size=25, fill=PURP, weight=800))
    items = [
        (0, lanes_label + seg1),
        (1, seg2),
        (2, None),  # 占位：序号推算讲完后才出现 ack，用 at=2 时点在后面统一控制
        (3, ack),
        (4, got + gap),
        (5, rev),
        (6, chip(140, 516, '累积确认：后面的段到了，顺带确认前面的段', BLUE, BLUE_BG, size=22, h=50, pad=22)),
        (7, chip(880, 516, '确认号只前进、不后退', TEAL, TEAL_BG, size=22, h=50, pad=22)),
    ]
    # 去掉占位项
    items = [it for it in items if it[1] is not None]
    return dict(static='', items=items)


SCENES['1.4a'] = s14a
