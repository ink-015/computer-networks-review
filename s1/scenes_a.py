# -*- coding: utf-8 -*-
"""s1 场景 1.1 / 1.2 / 1.2a —— UDP 首部、校验和、校验和算例。"""
from kit import *

SCENES = {}


def hl(x, y, w, h, color=BLUE, rx=16, sw=3):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}" fill-opacity="0.12" '
            f'stroke="{color}" stroke-width="{sw}"/>')


# --------------------------------------------------------------------------- 1.1
def s11():
    st = []
    cells = [('源端口', '16 位', 150, 10, BLUE, BLUE_BD),
             ('目的端口', '16 位', 670, 10, TEAL, TEAL_BD),
             ('长度', '16 位', 150, 122, AMBER, AMBER_BD),
             ('校验和', '16 位', 670, 122, PURP, PURP_BD)]
    for name, sub, x, y, c, bd in cells:
        st.append(R(x, y, 520, 108, rx=16, fill=WHITE, stroke=bd, sw=2.5))
        st.append(T(x + 260, y + 52, name, size=32, fill=INK, weight=800, anchor='middle'))
        st.append(T(x + 260, y + 88, sub, size=20, fill=c, weight=700, anchor='middle', mono=True))
    grid = ''.join(st)

    info = (panel(1230, 10, 560, 222, rx=20, shadow=False) +
            T(1262, 54, 'UDP 首部总长', size=20, fill=MUT, weight=600) +
            T(1262, 148, '8', size=88, fill=INK, weight=800, mono=True) +
            T(1332, 148, '字节', size=34, fill=INK, weight=700) +
            T(1262, 200, '4 个 16 位字段 · 固定长度 · 无选项', size=20, fill=MUT))

    items = [
        (0, grid + info),
        (1, hl(670, 10, 520, 108, TEAL, rx=16) +
            chip(150, 252, '① 目的端口 → 解复用：决定交给哪个应用进程', BLUE, BLUE_BG, size=22, h=52, pad=22)),
        (2, hl(150, 122, 520, 108, AMBER, rx=16) +
            chip(150, 316, '② 长度 = 含首部的整个 UDP 段总字节数，最短 8', AMBER, AMBER_BG, size=22, h=52, pad=22)),
        (3, hl(670, 122, 520, 108, PURP, rx=16) +
            chip(820, 316, '③ 收端：校验和不符 → 直接丢弃；相符 → 按目的端口交套接字', PURP, PURP_BG, size=22, h=52, pad=22)),
    ]
    no_cards = [T(150, 410, 'UDP 没有这些东西：', size=21, fill=MUT, weight=600)]
    for i, name in enumerate(['序号', '确认号', '窗口', '拥塞控制']):
        x = 150 + i * 265
        no_cards.append(R(x, 424, 245, 82, rx=16, fill=WHITE, stroke='#e4eaf2', sw=2))
        no_cards.append(f'<circle cx="{x + 42}" cy="465" r="18" fill="{RED_BG}"/>')
        no_cards.append(T(x + 42, 473, '×', size=23, fill=RED, weight=800, anchor='middle'))
        no_cards.append(T(x + 76, 473, name, size=26, fill=INK, weight=700))
    items.append((4, ''.join(no_cards)))
    items.append((5, panel(150, 520, 1055, 60, rx=18, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
                  T(178, 559, '无连接：发前不握手 · 不维护连接状态 · 每个段独立转发', size=24, fill='#0f5e55', weight=700)))
    items.append((6, panel(1230, 424, 560, 156, rx=20, fill=WHITE, stroke=PURP_BD, shadow=False) +
                  T(1262, 462, '要可靠？交给应用层', size=21, fill=MUT, weight=600) +
                  T(1262, 512, 'HTTP/3 → QUIC', size=36, fill=PURP, weight=800, mono=True) +
                  T(1262, 552, '在 UDP 上自己实现可靠传输与拥塞控制', size=19, fill=MUT)))
    return dict(static='', items=items)


SCENES['1.1'] = s11


# --------------------------------------------------------------------------- 1.2
def s12():
    ps = panel(140, 16, 520, 152, rx=18, fill='#fbfcfe', stroke='#94a3b8', sw=2.5, shadow=False)
    ps = ps.replace('/>', ' stroke-dasharray="10 7"/>', 1)
    fields = (panel(152, 48, 242, 42, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=1.5, shadow=False) +
              T(273, 76, '源 IP 地址 32 位', size=19, fill=BLUE, weight=700, anchor='middle') +
              panel(408, 48, 242, 42, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=1.5, shadow=False) +
              T(529, 76, '目的 IP 地址 32 位', size=19, fill=BLUE, weight=700, anchor='middle') +
              panel(152, 102, 104, 42, rx=10, fill=AMBER_BG, stroke=AMBER_BD, sw=1.5, shadow=False) +
              T(204, 130, '0 · 8 位', size=18, fill=AMBER, weight=700, anchor='middle') +
              panel(264, 102, 104, 42, rx=10, fill=RED_BG, stroke=RED_BD, sw=1.5, shadow=False) +
              T(316, 130, '17 · 8 位', size=18, fill=RED, weight=700, anchor='middle') +
              panel(376, 102, 274, 42, rx=10, fill=TEAL_BG, stroke=TEAL_BD, sw=1.5, shadow=False) +
              T(513, 130, 'UDP 长度 · 16 位', size=19, fill=TEAL, weight=700, anchor='middle'))
    blocks = (ps + T(158, 40, '伪首部 Pseudo-header', size=17, fill=MUT, weight=700) + fields +
              T(694, 114, '+', size=44, fill=DIM, weight=400, anchor='middle') +
              panel(730, 16, 300, 152, rx=18, fill=WHITE, stroke=BLUE_BD, sw=2.5, shadow=False) +
              T(880, 88, 'UDP 首部', size=30, fill=INK, weight=800, anchor='middle') +
              T(880, 130, '8 字节', size=22, fill=MUT, anchor='middle') +
              T(1064, 114, '+', size=44, fill=DIM, weight=400, anchor='middle') +
              panel(1100, 16, 290, 152, rx=18, fill=WHITE, stroke=TEAL_BD, sw=2.5, shadow=False) +
              T(1245, 88, '数据', size=30, fill=INK, weight=800, anchor='middle') +
              T(1245, 130, '载荷', size=22, fill=MUT, anchor='middle'))
    e2e = (panel(1424, 16, 366, 152, rx=18, fill=WHITE, stroke=BLUE_BD, shadow=False) +
           T(1452, 56, '端到端校验', size=25, fill=BLUE, weight=800) +
           TL(1452, 96, ['中间路由器不修改校验和', '出错只能由两端发现'], size=20, fill=MUT, dy=32))
    items = [
        (0, blocks + e2e),
        (1, chip(140, 184, '只参与计算，不随报文传输', RED, RED_BG, size=21, h=44, pad=20)),
        (2, chip(800, 184, 'UDP 的协议号 = 17', AMBER, AMBER_BG, size=21, h=44, pad=20) +
            chip(1150, 184, '端到端：路由器不改它', BLUE, BLUE_BG, size=21, h=44, pad=20)),
        (3, '<path d="M 140 246 L 140 262 L 1390 262 L 1390 246" fill="none" stroke="#2563eb" stroke-width="3"/>' +
            T(765, 298, '三块一起算：全部看作 16 位的字', size=23, fill=BLUE, weight=700, anchor='middle')),
    ]
    steps = [('16 位字相加', ['把三块的 16 位字当成无符号数', '逐个相加'], BLUE, BLUE_BG),
             ('进位回卷', ['最高位产生的进位不能丢', '回卷加到最低位'], AMBER, AMBER_BG),
             ('按位取反 → 填入', ['把 16 位结果按位取反', '写进 UDP 的校验和字段'], PURP, PURP_BG)]
    for i, (t1, lines, c, bg) in enumerate(steps):
        x = 140 + i * 566
        svg = (panel(x, 320, 542, 112, rx=18, fill=WHITE, stroke='#e4eaf2', shadow=False) +
               badge(x + 42, 356, i + 1, c, bg, r=19, size=19) +
               T(x + 74, 366, t1, size=26, fill=INK, weight=800) +
               TL(x + 30, 398, lines, size=19, fill=MUT, dy=26))
        items.append((4, svg, 'fade', i * 0.35))
    items.append((5, panel(140, 444, 800, 76, rx=18, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
                  T(168, 478, '接收方重算（含校验和）= 0xFFFF', size=27, fill='#0f5e55', weight=800, mono=True) +
                  T(168, 508, '→ 未检出错误', size=21, fill='#0f5e55', weight=700)))
    items.append((6, panel(970, 444, 810, 76, rx=18, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
                  T(998, 478, '校验和字段 = 0x0000', size=26, fill=AMBER, weight=800, mono=True) +
                  T(998, 508, '→ 发送方没有计算校验和', size=21, fill=AMBER, weight=700)))
    items.append((7, panel(140, 530, 1640, 54, rx=16, fill=RED_BG, stroke=RED_BD, shadow=False) +
                  T(168, 565, '弱检错：只检错、不纠错；个别比特同时变化可能检不出 → 更强保护靠 TLS / CRC',
                    size=23, fill=RED, weight=700)))
    return dict(static='', items=items)


SCENES['1.2'] = s12


# --------------------------------------------------------------------------- 1.2a
def s12a():
    M = 34  # 竖式字号
    # ---- 左列：竖式加法 ----
    tag = 'font-size="19" font-weight="700" fill="#7d8a9b"'
    vert = (T(170, 62, '0x7A2B', size=M, fill=INK, weight=700, mono=True) +
            f'<text x="374" y="62" {tag}>← 源端口（首部第 1 行）</text>' +
            T(170, 110, '+ 0x9C4D', size=M, fill=INK, weight=700, mono=True) +
            f'<text x="374" y="110" {tag}>← 目的端口（首部第 1 行）</text>' +
            hline(170, 132, 560, 132, '#94a3b8', 2.5))
    r1 = (T(170, 186, '0x1 1678', size=M, fill=INK, weight=800, mono=True) +
          f'<circle cx="242" cy="172" r="21" fill="none" stroke="{AMBER}" stroke-width="3"/>' +
          T(242, 146, '进位 1', size=17, fill=AMBER, weight=700, anchor='middle'))
    r2 = T(170, 240, '回卷：0x1678 + 1 = 0x1679', size=26, fill=AMBER, weight=800, mono=True)
    r3 = (T(170, 298, '+ 0x0100', size=M, fill=INK, weight=700, mono=True) +
          f'<text x="374" y="298" {tag}>← 长度字段 = 256 字节（首部第 2 行）</text>' +
          hline(170, 320, 560, 320, '#94a3b8', 2.5) +
          T(170, 374, '= 0x1779', size=M, fill=PURP, weight=800, mono=True))

    # ---- 右列：按位取反 ----
    bits_before = '0001011101111001'  # 0x1779
    bits_after = '1110100010000110'   # 0xE886

    def bitrow(bits, y, color, bg, bd):
        out = []
        for i, b in enumerate(bits):
            x = 980 + i * 46
            out.append(R(x, y, 40, 42, rx=8, fill=bg, stroke=bd, sw=2))
            out.append(T(x + 20, y + 30, b, size=25, fill=color, weight=800, anchor='middle', mono=True))
        return ''.join(out)

    inv = (T(980, 48, '按位取反 ~0x1779', size=21, fill=MUT, weight=700) +
           bitrow(bits_before, 62, GRAY, GRAY_BG, GRAY_BD) +
           T(980, 138, '↓ 逐位翻转 0 ↔ 1', size=21, fill=BLUE, weight=700) +
           bitrow(bits_after, 152, BLUE, BLUE_BG, BLUE_BD) +
           T(980, 238, '= 0xE886', size=38, fill=BLUE, weight=800, mono=True))

    verify = (panel(960, 268, 840, 84, rx=18, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
              T(984, 302, '收端：0x7A2B + 0x9C4D + 0x0100 + 0xE886', size=21, fill='#0f5e55', weight=700, mono=True) +
              T(984, 338, '= 0xFFFF → 无误', size=26, fill='#0f5e55', weight=800, mono=True))

    src_note = (panel(960, 366, 840, 76, rx=18, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
                T(984, 396, '这三个字 = UDP 首部里的 源端口 / 目的端口 / 长度（0x0100 = 256 字节）',
                  size=19, fill=BLUE, weight=700) +
                T(984, 426, '真实校验和还含 伪首部 + 全部数据；本题只取首部三字练流程', size=19, fill=BLUE,
                  weight=700))
    note0 = (panel(140, 384, 800, 52, rx=16, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
             T(162, 418, '若算得 0x0000 → 发送 0xFFFF（0x0000 留给「未计算」）', size=21, fill=AMBER, weight=800))
    flow = (panel(140, 452, 1640, 54, rx=16, fill=WHITE, stroke=LINE, shadow=False) +
            T(166, 487, '流程：求和 → 进位回卷 → 按位取反 → 填入校验和；收端再算一遍，得 0xFFFF 通过',
              size=23, fill=INK, weight=700))
    items = [
        (0, vert + src_note),
        (1, r1),
        (2, r2),
        (3, r3 + inv),
        (4, verify),
        (5, note0),
        (6, flow),
        (7, chip(140, 520, '考法 1：给 3 个字求校验和', BLUE, BLUE_BG, size=22, h=52, pad=22) +
            chip(860, 520, '考法 2：给 4 个字判断是否出错', PURP, PURP_BG, size=22, h=52, pad=22)),
    ]
    return dict(static='', items=items)


SCENES['1.2a'] = s12a
