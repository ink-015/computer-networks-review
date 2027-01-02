# -*- coding: utf-8 -*-
"""s5 场景 5.1 —— 收尾：五段主线全亮 + 三个高频计算点 + 考前清单 + 祝福横幅。"""
from kit import *

SCENES = {}

# 五段主线：tag、名称、副题、颜色
SEGS = [('s1', 'UDP / TCP 补充', '第 3 章 · 20:06', BLUE),
        ('s2', '数据平面', '第 4 章 · 21:23', TEAL),
        ('s3', '控制平面', '第 5 章 · 14:20', PURP),
        ('s4', '链路层与局域网', '第 6 章 · 18:30', AMBER),
        ('s5', '收尾 · 复习地图', '三个计算点 + 结束卡', GRAY)]

BX, BW, BGAP, BY, BH = 140, 312, 20, 0, 76


def seg_x(i):
    return BX + i * (BW + BGAP)


def route_row():
    out = []
    for i, (tag, name, sub, c) in enumerate(SEGS):
        bg, bd = tone(c)
        x = seg_x(i)
        out.append(R(x, BY, BW, BH, rx=18, fill=bg, stroke=bd, sw=2))
        out.append(f'<circle cx="{x + 38}" cy="{BY + 38}" r="21" fill="{c}"/>')
        out.append(T(x + 38, BY + 44, tag, size=17, fill=WHITE, weight=800, anchor='middle'))
        out.append(T(x + 70, BY + 33, name, size=20, fill=INK, weight=800))
        out.append(T(x + 70, BY + 57, sub, size=14, fill=MUT, weight=700))
        out.append(T(x + 282, BY + 47, '✓', size=24, fill=c, weight=800, anchor='middle'))
    return ''.join(out)


def glow(i):
    c = SEGS[i][3]
    x = seg_x(i)
    return hlbox(x - 5, BY - 5, BW + 10, BH + 10, c, rx=22, sw=3, fo=0.08)


# ---------------- 三个计算点卡 ----------------
CY, CW, CH = 118, 520, 262
CARDS = [
    ('① 分片 IP Fragmentation', '第 4 章', BLUE,
     ['MTU − 20（IP 首部）→ 每片最大数据量',
      '数据长度按 8 的倍数向下取整',
      '偏移 = 已发数据 ÷ 8，单位是 8 字节',
      'MF = 1 还有片，最后一片 MF = 0'],
     '例：3980 B + MTU 1500 → 1480 / 1480 / 1020'),
    ('② 子网与 CIDR', '第 4 章', TEAL,
     ['/26 → 块大小 64，可用主机 62',
      '网络号 = 地址 & 掩码（按位与）',
      '主机数 = 2^h − 2（h = 主机位）',
      '最长前缀匹配：选最长（最具体）那条'],
     '例：192.168.1.130/26 → 网段 .128 · 主机 .129–.190'),
    ('③ CRC 模 2 除法', '第 6 章', AMBER,
     ['补 r 个 0，r = G 的位数 − 1',
      '最高位 1 → 商 1 并异或 G；0 → 商 0',
      '余数 r 位 → 接在数据后一起发送',
      '接收端除 G：余 0 → 无错'],
     '例：D=101110 · G=1001 → R=011 → 发 101110011'),
]


def card_x(i):
    return 140 + i * (CW + 40)


def card_shell(i):
    name, sub, c, lines, ex = CARDS[i]
    bg, bd = tone(c)
    x = card_x(i)
    return (R(x, CY, CW, CH, rx=20, fill=WHITE, stroke=bd, sw=2) +
            T(x + 26, CY + 40, name, size=23, fill=c, weight=800) +
            T(x + CW - 24, CY + 40, sub, size=14, fill=MUT, weight=700, anchor='end') +
            hline(x + 1, CY + 58, x + CW - 1, CY + 58, bd, 2))


def card_body(i):
    name, sub, c, lines, ex = CARDS[i]
    bg, bd = tone(c)
    x = card_x(i)
    out = [T(x + 28, CY + 90 + k * 30, lines[k], size=17, fill='#334155', weight=700)
           for k in range(len(lines))]
    out.append(R(x + 20, CY + 194, CW - 40, 48, rx=12, fill=bg, stroke=bd, sw=1.5))
    out.append(T(x + 36, CY + 224, ex, size=15, fill=c, weight=800))
    return ''.join(out)


# ---------------- 考前清单 / 祝福条 ----------------
def checklist():
    out = [chip(140, 398, '考前清单', GRAY, GRAY_BG, size=16, h=34, pad=14)]
    items = ['五页易混点清单过一遍', '公式自己推一遍', '例题遮住答案重做']
    x = 268.0
    for s in items:
        out.append(R(round(x), 399, 22, 22, rx=6, fill=WHITE, stroke='#94a3b8', sw=2))
        out.append(T(round(x) + 34, 418, s, size=18, fill='#334155', weight=700))
        x += 34 + tw(s, 18) + 46
    out.append(chip(1780, 397, '考试范围：前六章 · 本片全覆盖', BLUE, BLUE_BG, size=17, h=36, pad=14,
                    anchor='end'))
    return ''.join(out)


def banner():
    return (panel(140, 446, 1640, 80, rx=20, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
            T(180, 500, '祝考试顺利！', size=42, fill=BLUE, weight=800) +
            hline(486, 462, 486, 512, '#bfd3ff', 2) +
            T(514, 478, '先易后难 · 计算题写清步骤（公式 → 代入 → 结果 + 单位）',
              size=18, fill='#1e3a8a', weight=700) +
            T(514, 508, '概念题先写定义再写对比 · 易混点清单考前再扫一遍',
              size=18, fill='#1e3a8a', weight=700))


def s51():
    head = (T(140, 106, '三个最高频计算点', size=20, fill=INK, weight=800) +
            T(1780, 106, '遇到就先写步骤：步骤分最好拿', size=16, fill=MUT, weight=700, anchor='end'))

    shells = ''.join(card_shell(i) for i in range(3))

    items = [
        (0, route_row() + head),
        (1, glow(0)),
        (2, glow(1) + glow(2)),
        (3, glow(3) + shells),
        (4, card_body(0)),
        (5, card_body(1) + card_body(2)),
        (6, checklist()),
        (7, banner(), 'pop'),
    ]
    return dict(static='', items=items)


SCENES['5.1'] = s51
