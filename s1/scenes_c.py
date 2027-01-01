# -*- coding: utf-8 -*-
"""s1 场景 1.5 / 1.5a / 1.6 / 1.7 —— 序号空间与 MSS、MSS 算例、事件与重传、快速重传。"""
from kit import *

SCENES = {}


# --------------------------------------------------------------------------- 1.5
def s15():
    bands = [(140, 290, '已确认', '对方已确认', TEAL, TEAL_BG, TEAL_BD),
             (430, 310, '在途', '已发送 · 未确认', AMBER, AMBER_BG, AMBER_BD),
             (740, 550, '可用未发送', '窗口内可继续发', BLUE, BLUE_BG, BLUE_BD),
             (1290, 490, '不可用', '窗口外', GRAY, GRAY_BG, GRAY_BD)]
    rects, labels = [], []
    for x, w, t1, t2, c, bg, bd in bands:
        rects.append(R(x, 70, w, 110, rx=10, fill=c, stroke=bd, sw=2.5, extra='fill-opacity="0.14"'))
        labels.append(T(x + w / 2, 118, t1, size=25, fill=c, weight=800, anchor='middle'))
        labels.append(T(x + w / 2, 152, t2, size=17, fill=c, weight=600, anchor='middle'))
    marks = []
    for x, name in [(430, 'LastByteAcked'), (740, 'LastByteSent'), (1290, '窗口右沿')]:
        marks.append(hline(x, 56, x, 70, '#94a3b8', 2))
        marks.append(T(x, 46, name, size=18, fill=MUT, weight=700, anchor='middle', mono=True))
    bracket = ('<path d="M 430 188 L 430 208 L 1290 208 L 1290 188" fill="none" stroke="#2563eb" stroke-width="3"/>' +
               T(860, 240, '发送窗口 = min(cwnd, rwnd)', size=25, fill=BLUE, weight=800, anchor='middle'))

    frame = (panel(180, 356, 130, 100, rx=10, fill=GRAY_BG, stroke=GRAY_BD, shadow=False) +
             T(245, 414, 'IP 首部 20', size=20, fill=GRAY, weight=700, anchor='middle') +
             panel(310, 356, 130, 100, rx=10, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(375, 414, 'TCP 首部 20', size=20, fill=BLUE, weight=700, anchor='middle') +
             panel(440, 356, 720, 100, rx=10, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
             T(800, 414, 'MSS = 1460 B（应用数据）', size=28, fill='#0f5e55', weight=800, anchor='middle'))
    mtu = (T(180, 342, 'MTU = 1500 字节：链路层一帧能传的最大长度（以太网典型）', size=22, fill=INK, weight=700))
    mss_note = (panel(1196, 356, 584, 100, rx=18, fill=WHITE, stroke=LINE, shadow=False) +
                T(1220, 392, 'MSS 不是首部里的字段', size=22, fill=AMBER, weight=800) +
                T(1220, 424, '建连时由选项协商；避免 IP 分片', size=19, fill=MUT))
    items = [
        (0, ''.join(rects)),
        (1, ''.join(labels) + ''.join(marks)),
        (2, chip(140, 258, '在途 = LastByteSent − LastByteAcked ≤ cwnd', PURP, PURP_BG,
                 size=22, h=48, pad=20)),
        (3, bracket),
        (4, frame),
        (5, mss_note),
        (6, mtu),
        (7, chip(140, 506, '发送窗口随 ACK 回来往右滑 → 所以叫「滑动窗口」', BLUE, BLUE_BG, size=23, h=52, pad=22)),
    ]
    return dict(static='', items=items)


SCENES['1.5'] = s15


# --------------------------------------------------------------------------- 1.5a
def s15a():
    frame = (R(180, 100, 130, 100, rx=10, fill=GRAY_BG, stroke=GRAY_BD, sw=2) +
             T(245, 158, 'IP 20', size=23, fill=GRAY, weight=800, anchor='middle') +
             R(310, 100, 130, 100, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=2) +
             T(375, 158, 'TCP 20', size=23, fill=BLUE, weight=800, anchor='middle') +
             R(440, 100, 740, 100, rx=10, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
             T(810, 158, 'MSS = 1460 字节', size=30, fill='#0f5e55', weight=800, anchor='middle') +
             '<path d="M 180 82 L 180 68 L 1180 68 L 1180 82" fill="none" stroke="#64748b" stroke-width="3"/>' +
             T(680, 56, 'MTU = 1500（链路层一帧最大）', size=22, fill=INK, weight=700, anchor='middle'))
    eq = (T(180, 268, 'MSS = 1500 − 20 − 20 = 1460', size=42, fill=INK, weight=800, mono=True))
    exam = (chip(180, 296, '考点：MSS 不含 TCP 首部', AMBER, AMBER_BG, size=22, h=48, pad=20) +
            chip(540, 296, '建连时由选项协商 · 目的：避免 IP 分片', BLUE, BLUE_BG, size=22, h=48, pad=20))
    card = (panel(1240, 80, 540, 264, rx=20, fill=WHITE, stroke=LINE) +
            T(1272, 126, '考点卡', size=20, fill=MUT, weight=700) +
            TL(1272, 174, ['MSS = 单段最大应用数据量', '= MTU − IP 首部 − TCP 首部', '不含 TCP 首部'], size=24,
               fill=INK, dy=44) +
            T(1272, 318, 'MTU 1500 → MSS 1460', size=22, fill=TEAL, weight=800, mono=True))
    q = (T(180, 430, '应用数据 5000 字节，要分成几段？', size=24, fill=INK, weight=700) +
         R(180, 448, 1000, 80, rx=12, fill='#fbfcfe', stroke='#94a3b8', sw=2.5,
           extra='stroke-dasharray="10 8"'))
    segs3 = (R(180, 448, 292, 80, rx=12, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
             T(326, 498, '1460', size=27, fill='#0f5e55', weight=800, anchor='middle', mono=True) +
             R(472, 448, 292, 80, rx=12, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
             T(618, 498, '1460', size=27, fill='#0f5e55', weight=800, anchor='middle', mono=True) +
             R(764, 448, 292, 80, rx=12, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
             T(910, 498, '1460', size=27, fill='#0f5e55', weight=800, anchor='middle', mono=True) +
             T(1240, 480, '5000 ÷ 1460 = 3 余 620', size=27, fill=INK, weight=800, mono=True) +
             T(1240, 520, '→ 需要 4 段', size=24, fill=BLUE, weight=800))
    seg4 = (R(1056, 448, 124, 80, rx=12, fill=AMBER_BG, stroke=AMBER_BD, sw=2) +
            T(1118, 498, '620', size=24, fill=AMBER, weight=800, anchor='middle', mono=True) +
            chip(180, 540, '共 4 段：1460 / 1460 / 1460 / 620', TEAL, TEAL_BG, size=22, h=46, pad=20))
    items = [
        (0, frame),
        (1, eq),
        (2, exam + card),
        (3, q),
        (4, segs3),
        (5, seg4),
    ]
    return dict(static='', items=items)


SCENES['1.5a'] = s15a


# --------------------------------------------------------------------------- 1.6
def s16():
    ev = [('① 收到应用数据', ['按序号把段造出来', '定时器没跑就启动'], BLUE, BLUE_BG),
          ('② 超时', ['重传引起超时的那个段', '然后重启定时器'], AMBER, AMBER_BG),
          ('③ 收到 ACK', ['更新已确认状态', '还有未确认则重启定时器'], TEAL, TEAL_BG)]
    frames, bodies = [], []
    for i, (title, lines, c, bg) in enumerate(ev):
        x = 140 + i * 560
        frames.append(panel(x, 6, 520, 164, rx=20, fill=WHITE, stroke='#e4eaf2', shadow=False))
        frames.append(f'<rect x="{x}" y="{6}" width="520" height="8" rx="4" fill="{c}"/>')
        frames.append(T(x + 28, 62, title, size=30, fill=INK, weight=800))
        bodies.append(TL(x + 28, 108, lines, size=22, fill=MUT, dy=34))
    timer_note = (chip(140, 184, '定时器永远对应最老的未确认段；TimeoutInterval 比 RTT 估计大，留了余量',
                       AMBER, AMBER_BG, size=21, h=46, pad=20))

    sc = [('场景 1 · ACK 丢了', ['接收方其实已收到数据', '发送方超时重传 → 接收方按序号去重', '接收方再回一个 ACK'], TEAL),
          ('场景 2 · 过早超时', ['重传了已被确认过的段', '接收方照样按序号把重复丢掉'], BLUE),
          ('场景 3 · 累积确认', ['前面丢的 ACK 被后面的 ACK 覆盖', '不用逐个重传'], PURP)]
    scf, scb = [], []
    for i, (title, lines, c) in enumerate(sc):
        x = 140 + i * 560
        scf.append(panel(x, 272, 520, 154, rx=20, fill=WHITE, stroke='#e4eaf2', shadow=False))
        scf.append(T(x + 28, 316, title, size=26, fill=c, weight=800))
        scb.append(TL(x + 28, 352, lines, size=20, fill=INK, dy=30))

    items = [
        (0, ''.join(frames)),
        (1, bodies[0]),
        (2, timer_note),
        (3, bodies[1]),
        (4, bodies[2]),
        (5, T(140, 262, '三个经典场景', size=22, fill=MUT, weight=700) + ''.join(scf)),
        (6, scb[0]),
        (7, scb[1]),
        (8, scb[2]),
        (9, T(140, 466, '推论：丢一个 ACK 后果有限——发送方最多多重传一点，接收方能靠序号识别并丢弃重复',
              size=22, fill=MUT, weight=600)),
        (10, panel(140, 492, 1640, 76, rx=20, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(960, 541, 'TCP 的可靠 = 序号 + 确认 + 定时器 + 重传', size=33, fill=BLUE, weight=800,
               anchor='middle')),
    ]
    return dict(static='', items=items)


SCENES['1.6'] = s16


# --------------------------------------------------------------------------- 1.7
def s17():
    SX, RX = 236, 900

    def seg_arrow(y, color, label, label_color=None, sw=3.2, dashed=False, x1=SX, x2=RX, lx=None):
        return (arrow_path(x1, y, x2, y, color, sw=sw, head=11,
                           dash='8 6' if dashed else None) +
                T(lx if lx is not None else (x1 + x2) / 2, y - 10, label, size=19,
                  fill=label_color or color, weight=700, anchor='middle'))

    axes = (hline(SX, 34, SX, 452, '#cbd5e1', 2, '4 8') + hline(RX, 34, RX, 452, '#cbd5e1', 2, '4 8') +
            T(SX, 28, '发送方', size=20, fill=INK, weight=800, anchor='middle') +
            T(RX, 28, '接收方', size=20, fill=INK, weight=800, anchor='middle'))
    lost = (arrow_path(SX, 74, 556, 74, RED, sw=3.2, head=11) +
            f'<line x1="546" y1="62" x2="578" y2="86" stroke="{RED}" stroke-width="4"/>' +
            f'<line x1="578" y1="62" x2="546" y2="86" stroke="{RED}" stroke-width="4"/>' +
            T(600, 86, '段 1 丢失', size=20, fill=RED, weight=800) +
            T(SX + 34, 66, 'seg 1', size=19, fill=RED, weight=700))
    base_note = chip(140, 470, '每丢一个段都等超时才重传：太慢 → 快速重传', RED, RED_BG, size=21, h=46, pad=20)

    segs = (seg_arrow(140, TEAL, 'seg 2') + seg_arrow(214, TEAL, 'seg 3') + seg_arrow(288, TEAL, 'seg 4'))
    dups = []
    for i, y in enumerate([172, 246, 320]):
        dups.append(arrow_path(RX - 8, y, SX + 8, y, PURP, sw=2.4, head=10, dash='9 6'))
        dups.append(T((SX + RX) / 2, y - 9, 'dup ACK（ack = 1）', size=17, fill=PURP, weight=700, anchor='middle'))
    retrans = (arrow_path(SX, 392, RX, 392, BLUE, sw=3.4, head=12) +
               T((SX + RX) / 2, 382, '立即重传段 1（不等超时）', size=21, fill=BLUE, weight=800, anchor='middle'))

    rules_head = (T(1080, 46, '接收方 ACK 生成规则（RFC 5681）', size=25, fill=INK, weight=800))
    r_items = []
    rules = [('收到按序到达、正好是期望的段', '延迟 ACK：最多等 500 ms；每两个这样的段确认一次', TEAL, TEAL_BG),
             ('收到乱序段（序号比期望的大）', '立即发重复 ACK，重复确认当前期望的序号', PURP, PURP_BG),
             ('收到补齐缺口的段', '立即发新的累积 ACK，一次确认前面所有连续字节', BLUE, BLUE_BG)]
    for i, (t1, t2, c, bg) in enumerate(rules):
        y = 84 + i * 118
        r_items.append(panel(1064, y, 716, 102, rx=18, fill=WHITE, stroke='#e4eaf2', shadow=False) +
                       f'<rect x="1064" y="{y + 14}" width="6" height="74" rx="3" fill="{c}"/>' +
                       T(1094, y + 40, t1, size=23, fill=INK, weight=800) +
                       T(1094, y + 76, t2, size=19, fill=MUT, weight=600))
    out = [
        (0, axes + lost + base_note),
        (1, segs, 'fade', 0.25),
        (1, ''.join(dups), 'fade', 0.6),
        (2, retrans),
        (3, chip(140, 536, '只重传那一个缺失段；后面到达的段接收方早已缓存', TEAL, TEAL_BG, size=21, h=46, pad=20)),
        (4, rules_head),
        (5, r_items[0]),
        (6, r_items[1]),
        (7, r_items[2]),
    ]
    return dict(static='', items=out)


SCENES['1.7'] = s17
