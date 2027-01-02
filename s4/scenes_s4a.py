# -*- coding: utf-8 -*-
"""s4 场景 4.1 / 4.2 / 4.3 / 4.4。"""
from kit import *

SCENES = {}


# --------------------------------------------------------------------- 小工具
def node(x, y, name, color=BLUE, r=24, fill=WHITE, size=21):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="3"/>' +
            T(x, y + size * 0.36, name, size=size, fill=color, weight=800, anchor='middle'))


def edge(x1, y1, x2, y2, color=GRAY, sw=3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{d}/>'


def elab(lx, ly, label, fill=WHITE, color=INK, size=17):
    w = tw(label, size) + 14
    return (R(round(lx - w / 2, 1), ly - 15, round(w, 1), 26, rx=8, fill=fill) +
            T(lx, ly + 5, label, size=size, fill=color, weight=800, anchor='middle', mono=True))


def grid_head(x, y, cols, widths, hh=44, size=18):
    W = sum(widths)
    out = R(x, y, W, hh, rx=10, fill='#eef2f7', stroke='#e4eaf2', sw=1.5)
    cx = x
    for c, w in zip(cols, widths):
        out += T(cx + w / 2, y + hh / 2 + 6, c, size=size, fill='#475569', weight=700, anchor='middle')
        cx += w
    return out


def grid_row(x, y, cells, widths, rh=44, ri=0, size=18, hl=False, fill=None, bold_first=True, mono=False):
    W = sum(widths)
    bg = fill or (AMBER_BG if hl else (WHITE if ri % 2 else '#fbfcfe'))
    out = R(x, y, W, rh, rx=8, fill=bg)
    cx = x
    for i, (c, w) in enumerate(zip(cells, widths)):
        out += T(cx + w / 2, y + rh / 2 + 6, c, size=size,
                 fill=(AMBER if hl else INK),
                 weight=(800 if (hl or (i == 0 and bold_first)) else 500), anchor='middle', mono=mono)
        cx += w
    return out


# --------------------------------------------------------------------------- 4.1
def s41():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '链路层 Link layer：把数据报从一台节点经一条链路送到物理相邻的下一跳（one hop）',
             size=19, fill=PURP, weight=800))

    # 左：端到端路径
    g = panel(140, 56, 780, 250)
    g += hline(232, 92, 336, 92, PURP, 2, dash='8 6')
    g += hline(694, 92, 800, 92, PURP, 2, dash='8 6')
    g += T(515, 84, '网络层：端到端（IP 数据报：源 → 目的不变）', size=15, fill=PURP, weight=700, anchor='middle')
    xs = {'H1': 230, 'R1': 415, 'R2': 600, 'H2': 785}
    g += edge(258, 150, 387, 150, GRAY, 4)
    g += edge(443, 150, 572, 150, GRAY, 4)
    g += edge(628, 150, 757, 150, GRAY, 4)
    g += elab(322, 196, 'WiFi', fill=TEAL_BG, color=TEAL, size=16)
    g += elab(507, 196, '以太网', fill=BLUE_BG, color=BLUE, size=16)
    g += elab(692, 196, '以太网', fill=BLUE_BG, color=BLUE, size=16)
    g += node(xs['H1'], 150, 'H1', TEAL, fill=TEAL_BG, r=28, size=17)
    g += node(xs['R1'], 150, 'R1', BLUE, fill=WHITE, r=28, size=17)
    g += node(xs['R2'], 150, 'R2', BLUE, fill=WHITE, r=28, size=17)
    g += node(xs['H2'], 150, 'H2', TEAL, fill=TEAL_BG, r=28, size=17)

    # 帧结构条
    fr = (T(196, 238, '帧 frame：首部 + 数据报 + 尾部', size=15, fill=BLUE, weight=800) +
          R(196, 246, 170, 44, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=2) +
          T(281, 274, '首部（MAC 等）', size=15, fill=BLUE, weight=700, anchor='middle') +
          R(370, 246, 344, 44, rx=10, fill=WHITE, stroke=GRAY_BD, sw=2) +
          T(542, 274, '网络层数据报（IP）', size=15, fill=INK, weight=700, anchor='middle') +
          R(718, 246, 150, 44, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=2) +
          T(793, 274, '尾部 CRC', size=15, fill=BLUE, weight=700, anchor='middle'))

    # 右：服务
    svc = panel(940, 56, 840, 250)
    svc += T(968, 92, '链路层提供的服务', size=20, fill=INK, weight=800)
    items6 = [
        ('成帧与链路访问', '共享介质上协调谁发、加首尾成帧'),
        ('MAC 寻址', '48 位地址，接口到接口交付'),
        ('相邻节点可靠交付', '只管这一跳；有线低误码链路常省略'),
        ('流量控制', '防止发送方淹没接收方'),
        ('检错', 'EDC 冗余位：奇偶、校验和、CRC'),
        ('纠错 / 双工', '纠错较少用；半双工或全双工'),
    ]
    for i, (name, desc) in enumerate(items6):
        cx = 968 + (i % 2) * 414
        cy = 128 + (i // 2) * 58
        svc += f'<circle cx="{cx}" cy="{cy - 6}" r="5" fill="{BLUE}"/>'
        svc += T(cx + 16, cy, name, size=18, fill=INK, weight=800)
        svc += T(cx + 16, cy + 22, desc, size=14, fill=MUT, weight=600)

    bar1 = (panel(140, 316, 1640, 44, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(164, 344, '注意「相邻节点」：链路层的可靠交付只管这一跳；端到端的可靠要靠 TCP',
              size=19, fill=AMBER, weight=800))
    bar2 = (panel(140, 366, 1640, 42, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
            T(164, 393, '低误码有线链路很少做链路层重传 ｜ 误码率高的无线链路才需要',
              size=18, fill='#334155', weight=700))

    nic = panel(140, 416, 800, 112)
    nic += T(166, 446, '适配器（网卡 NIC）：硬件 + 软件 + 固件', size=19, fill=TEAL, weight=800)
    nic += T(166, 474, '发送：封装成帧 → 加检错位 ｜ 接收：查错 → 错则丢 → 对则取数据报上交',
             size=15, fill='#334155', weight=700)
    nic += T(166, 504, '链路层 + 物理层实现在网卡上（不是操作系统里的纯软件）', size=15, fill=MUT, weight=700)

    stk = panel(960, 416, 820, 112)
    stk += T(986, 444, '协议栈中的位置', size=16, fill=MUT, weight=800)
    for i, (nm, col, fillc) in enumerate([('应用层', GRAY, GRAY_BG), ('运输层', GRAY, GRAY_BG), ('网络层', GRAY, GRAY_BG),
                                          ('链路层', BLUE, BLUE_BG), ('物理层', BLUE, BLUE_BG)]):
        stk += box(986 + i * 158, 456, 144, 42, nm, color=col, fill=fillc, size=17, tcol=col)
    stk += T(986, 518, '软件：应用 / 运输 / 网络', size=13, fill=MUT, weight=700)
    stk += T(1460, 518, '网卡（硬件）：链路 + 物理', size=13, fill=BLUE, weight=700)

    items = [
        (0, top),
        (1, g),
        (2, fr),
        (3, svc),
        (4, bar1),
        (5, bar2),
        (6, nic),
        (7, stk),
    ]
    return dict(static='', items=items)


SCENES['4.1'] = s41


# --------------------------------------------------------------------------- 4.2
def s42():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '差错检测 Error detection：数据 D 后加冗余位 EDC，接收方据此判断是否出错；EDC 越多越强，但不是 100% 可靠',
             size=18, fill=PURP, weight=800))

    # ① 单比特奇偶
    c1p = panel(140, 56, 530, 340) + T(164, 92, '① 单比特奇偶 parity', size=21, fill=BLUE, weight=800)
    vals = ['1', '0', '1', '1', '0', '0', '0', '1']
    bits = ''
    for i, v in enumerate(vals):
        bx = 158 + i * 50
        is_p = (i == 7)
        bits += R(bx, 112, 44, 44, rx=10, fill=(TEAL_BG if is_p else BLUE_BG),
                  stroke=(TEAL_BD if is_p else BLUE_BD), sw=2)
        bits += T(bx + 22, 143, v, size=23, fill=(TEAL if is_p else INK), weight=800, anchor='middle', mono=True)
    c1a = (bits +
           T(158, 182, '7 位数据 1 0 1 1 0 0 0（3 个 1）＋ 1 位奇偶位', size=15, fill=MUT, weight=700))
    c1b = (T(158, 212, '奇偶位 = 1 → 共 4 个 1（偶数）✓ 偶校验', size=16, fill=TEAL, weight=800) +
           T(158, 244, '错 1 位 → 1 的个数变奇数 → 能发现 ✓', size=16, fill=INK, weight=700) +
           T(158, 272, '错 2 位 → 仍是偶数 → 查不出 ✗', size=16, fill=RED, weight=700) +
           chip(158, 292, '只检错 · 1 位冗余', BLUE, BLUE_BG, size=15, h=30, pad=12))

    # ② 二维奇偶
    c2 = panel(695, 56, 530, 340)
    c2 += T(719, 92, '② 二维奇偶 2D parity', size=21, fill=TEAL, weight=800)
    c2 += chip(1206, 76, '能纠 1 位错', TEAL, TEAL_BG, size=14, h=28, pad=11, anchor='end')
    mat = [[1, 0, 1, 1, 1],
           [0, 1, 0, 1, 0],
           [1, 1, 0, 1, 1],
           [0, 0, 1, 0, 1],
           [0, 0, 0, 1, 1]]
    for r in range(5):
        for c in range(5):
            bx = 720 + c * 36
            by = 112 + r * 36
            is_chk = (r == 4 or c == 4)
            is_tot = (r == 4 and c == 4)
            c2 += R(bx, by, 32, 32, rx=7,
                    fill=(TEAL_BG if is_chk else WHITE),
                    stroke=(TEAL_BD if is_chk else GRAY_BD), sw=2)
            c2 += T(bx + 16, by + 23, str(mat[r][c]), size=18,
                    fill=(TEAL if is_tot else INK), weight=800, anchor='middle', mono=True)
    c2 += T(920, 130, '每行、每列各加', size=16, fill='#334155', weight=700)
    c2 += T(920, 154, '1 位奇偶位', size=16, fill='#334155', weight=700)
    c2 += T(920, 190, '单比特错 →', size=16, fill=INK, weight=800)
    c2 += T(920, 214, '该行 + 该列同时报错', size=16, fill=INK, weight=700)
    c2 += T(920, 238, '→ 交叉点 = 出错位', size=16, fill=TEAL, weight=800)
    c2 += T(920, 262, '→ 直接改正（能纠错）', size=16, fill=TEAL, weight=800)
    c2 += T(720, 312, '本例：出错位 = (第 2 行, 第 3 列) 的交叉点 → 把 0 翻回 1', size=14, fill=MUT, weight=600)
    c2b = T(720, 344, '双比特错：能检出，但定位不了（只知道有错）', size=15, fill=RED, weight=700) + \
          hlbox(720 + 2 * 36, 112 + 36, 34, 34, RED, rx=8, sw=3) + \
          hlbox(720, 112 + 4 * 36, 176, 34, TEAL, rx=8, sw=2.5) + \
          hlbox(720 + 2 * 36, 112, 34, 176, TEAL, rx=8, sw=2.5)

    # ③ Internet 校验和
    c3 = panel(1250, 56, 530, 340)
    c3 += T(1274, 92, '③ Internet 校验和 checksum', size=21, fill=AMBER, weight=800)
    c3 += T(1300, 138, '1F0C', size=24, fill=INK, weight=800, mono=True)
    c3 += T(1300, 170, '0100', size=24, fill=INK, weight=800, mono=True)
    c3 += T(1300, 202, '0080', size=24, fill=INK, weight=800, mono=True)
    c3 += hline(1296, 214, 1436, 214, INK, 2)
    c3 += T(1300, 246, '208C', size=24, fill=AMBER, weight=800, mono=True)
    c3 += T(1420, 246, '反码和', size=15, fill=MUT, weight=700)
    c3 += T(1300, 282, 'DF73', size=24, fill=AMBER, weight=800, mono=True)
    c3 += T(1420, 282, '取反 = 校验和', size=15, fill=MUT, weight=700)
    c3 += T(1300, 318, '208C + DF73 = FFFF ✓', size=19, fill=TEAL, weight=800, mono=True)
    c3 += T(1274, 342, '16 位字 → 反码和 → 取反；接收方含校验和重算应为 FFFF', size=13, fill='#334155', weight=700)

    concl = (panel(140, 408, 1640, 44, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
             T(164, 436, '三者都只检错（二维奇偶例外，可纠 1 位错）；EDC 位越多能力越强，但都不是 100% 可靠',
               size=19, fill='#0f5e55', weight=800))
    ladder = (chip(140, 466, '强度：奇偶（1 位）< 校验和（16 位）< CRC（r 位，检突发错强）', PURP, PURP_BG,
                   size=16, h=34, pad=14) +
              chip(700, 466, '共同点：只检错，不纠错', GRAY, GRAY_BG, size=16, h=34, pad=14))

    items = [
        (0, top),
        (1, c1p + c1a + c1b),
        (2, c2),
        (3, c2b),
        (4, c3),
        (5, chip(1274, 356, '接收方含校验和重算应为 FFFF（全 1）', AMBER, AMBER_BG, size=13, h=28, pad=10)),
        (6, chip(1180, 466, 'UDP / TCP / IP 首部都用它', AMBER, AMBER_BG, size=16, h=34, pad=14)),
        (7, concl + ladder),
    ]
    return dict(static='', items=items)


SCENES['4.2'] = s42


# --------------------------------------------------------------------------- 4.3
def s43():
    top = (panel(140, 0, 1640, 46, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 31, 'CRC：比特串看作多项式，用模 2 除法求余数 —— G = 1001（r = 3），D = 101110 → 补 3 个 0 得 101110000',
             size=18, fill=PURP, weight=800))

    TX, TY = 140, 64
    W = [64, 150, 64, 290, 252]
    cols = ['步', '当前 4 位', '商', '与 G 异或', '下一步窗口']
    head = grid_head(TX, TY, cols, W, hh=44, size=17)
    rows = [
        ['①', '1011', '1', '⊕ 1001 = 0010', '0101'],
        ['②', '0101', '0', '首位 0 → 不减', '1010'],
        ['③', '1010', '1', '⊕ 1001 = 0011', '0110'],
        ['④', '0110', '0', '首位 0 → 不减', '1100'],
        ['⑤', '1100', '1', '⊕ 1001 = 0101', '1010'],
        ['⑥', '1010', '1', '⊕ 1001 = 0011', '余 011 ✓'],
    ]
    RY = [TY + 44 + 42 * k for k in range(6)]
    row_svg = [grid_row(TX, RY[k], rows[k], W, rh=42, ri=k, size=18, hl=(k == 5), mono=True) for k in range(6)]
    hl_row = [hlbox(TX - 3, RY[k] - 3, sum(W) + 6, 48, AMBER, rx=8, sw=3) for k in range(6)]

    res1 = (panel(140, 366, 380, 100, rx=16, shadow=False) +
            T(164, 394, '余数 R（r = 3 位，最终保留）', size=15, fill=MUT, weight=700) +
            T(164, 446, '011', size=44, fill=BLUE, weight=800, mono=True))
    res2 = (panel(540, 366, 420, 100, rx=16, shadow=False) +
            T(564, 394, '发送帧 = D 接上 R（9 位）', size=15, fill=MUT, weight=700) +
            T(564, 446, '101110011', size=38, fill=PURP, weight=800, mono=True))
    rule = (panel(140, 478, 820, 44, rx=12, fill=GRAY_BG, stroke=GRAY_BD, shadow=False) +
            T(164, 506, '模 2 运算：不进位、不借位，异或就是加减；只留最终余数 3 位', size=16, fill='#334155', weight=700))

    # 右侧
    step = card(980, 64, 800, 96, '四步法',
                ['① 后补 r 个 0 → ② 模 2 除求余 R → ③ D 接 R 发出 → ④ 接收方同法验余'],
                color=BLUE, tsize=20, size=17, gap=30)
    chk = card(980, 172, 800, 92, '接收方验证',
               ['用同一 G 除 101110011 → 余数 0 → 未检测到差错 ✓'],
               color=TEAL, tsize=20, size=18, gap=30)
    err = card(980, 276, 800, 88, '错 1 位呢？',
               ['余数一般 ≠ 0 → 检测到差错；但余数为 0 ≠ 绝对无错（可能漏检）'],
               color=AMBER, tsize=20, size=17, gap=30)
    cap = card(980, 376, 800, 76, '检错能力',
               ['可检测所有长度 < r+1 位的突发错误（这里 ≤ 3 位连续错）'],
               color=PURP, tsize=20, size=17, gap=28)
    note = (panel(980, 464, 800, 56, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
            T(1000, 488, '实用：以太网 CRC-32（帧尾 FCS 4 字节）｜ 802.11 ｜ 只检错、不纠错',
              size=16, fill='#334155', weight=700))

    items = [
        (0, top),
        (2, step),
        (3, head),
        (4, row_svg[0] + hl_row[0]),
        (5, row_svg[1] + row_svg[2] + hl_row[2]),
        (6, row_svg[3] + row_svg[4] + hl_row[4]),
        (7, row_svg[5] + res1),
        (8, res2),
        (9, chk),
        (10, err),
        (11, cap),
        (12, note),
        (13, rule),
    ]
    return dict(static='', items=items)


SCENES['4.3'] = s43


# --------------------------------------------------------------------------- 4.4
def s44():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '链路两类：点到点（拨号、交换机—主机）｜ 广播（共享介质：以太网、HFC 上行、WiFi、4G/5G、卫星）',
             size=18, fill=PURP, weight=800))
    coll = chip(1760, 6, '同时发送 → 碰撞 collision', RED, RED_BG, size=15, h=30, pad=12, anchor='end')

    # TDMA
    t1 = panel(140, 54, 520, 330)
    t1 += T(164, 92, 'TDMA · 切时间', size=22, fill=BLUE, weight=800)
    t1 += T(636, 92, '时分多址', size=14, fill=MUT, weight=700, anchor='end')
    cols3 = [BLUE, TEAL, PURP]
    for i in range(6):
        bx = 164 + i * 78
        k = i % 3
        t1 += R(bx, 136, 70, 46, rx=10, fill=(BLUE_BG if k == 0 else TEAL_BG if k == 1 else PURP_BG),
                stroke=(BLUE_BD if k == 0 else TEAL_BD if k == 1 else PURP_BD), sw=2)
        t1 += T(bx + 35, 166, '帧 %d' % (k + 1), size=16, fill=cols3[k], weight=800, anchor='middle')
    t1 += T(164, 206, '轮 1', size=14, fill=MUT, weight=700)
    t1 += T(398, 206, '轮 2', size=14, fill=MUT, weight=700)
    t1 += T(164, 240, '时间分成轮，每轮再分成时隙', size=16, fill='#334155', weight=700)
    t1 += T(164, 266, '每个节点固定占 1 个时隙，轮到自己才能发', size=16, fill='#334155', weight=700)
    t1 += T(164, 292, '缺点：没轮到的时隙只能空着', size=15, fill=RED, weight=700)
    t1 += chip(164, 308, '高负载公平高效', BLUE, BLUE_BG, size=14, h=30, pad=12)

    # FDMA
    t2 = panel(700, 54, 520, 330)
    t2 += T(724, 92, 'FDMA · 切频率', size=22, fill=TEAL, weight=800)
    t2 += T(1196, 92, '频分多址', size=14, fill=MUT, weight=700, anchor='end')
    for i in range(3):
        by = 136 + i * 50
        k = i % 3
        t2 += R(724, by, 470, 40, rx=10, fill=(BLUE_BG if k == 0 else TEAL_BG if k == 1 else PURP_BG),
                stroke=(BLUE_BD if k == 0 else TEAL_BD if k == 1 else PURP_BD), sw=2)
        t2 += T(744, by + 26, '节点 %d' % (k + 1), size=16, fill=cols3[k], weight=800)
        t2 += T(1176, by + 26, '频带 %d' % (k + 1), size=15, fill=MUT, weight=700, anchor='end')
    t2 += T(724, 292, '频谱切成几段，每个节点一直占一段', size=16, fill='#334155', weight=700)
    t2 += T(724, 318, '缺点：没人用的频带空着', size=15, fill=RED, weight=700)
    t2 += chip(724, 326, '低负载浪费', TEAL, TEAL_BG, size=14, h=30, pad=12)

    # CDMA
    t3 = panel(1260, 54, 520, 330)
    t3 += T(1284, 92, 'CDMA · 靠编码区分', size=22, fill=PURP, weight=800)
    t3 += T(1284, 138, 'A 码片： +1  −1  +1  +1', size=21, fill=BLUE, weight=800, mono=True)
    t3 += T(1284, 178, 'B 码片： +1  +1  −1  +1', size=21, fill=TEAL, weight=800, mono=True)
    t3 += T(1284, 218, 'C 码片： +1  −1  −1  −1', size=21, fill=PURP, weight=800, mono=True)
    t3 += T(1284, 262, '接收方用 A 的码片做内积 → 只解出 A', size=15, fill='#334155', weight=700)
    t3 += T(1284, 288, '所有节点可同时发送，互不干扰', size=16, fill='#334155', weight=700)
    t3 += T(1284, 314, '不是分时间 / 分频率，而是靠码片', size=15, fill=MUT, weight=700)
    t3 += chip(1284, 326, '码分多址', PURP, PURP_BG, size=14, h=30, pad=12)

    bar1 = (panel(140, 398, 1640, 42, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(164, 425, '高负载时公平、高效：每个节点都有自己的一份', size=19, fill='#0f5e55', weight=800))
    bar2 = (panel(140, 448, 1640, 42, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(164, 475, '低负载时浪费：没轮到的时隙、没人用的频带，只能空着', size=19, fill=AMBER, weight=800))
    chips3 = (chip(140, 500, 'TDMA 切时间', BLUE, BLUE_BG, size=16, h=34, pad=14) +
              chip(360, 500, 'FDMA 切频率', TEAL, TEAL_BG, size=16, h=34, pad=14) +
              chip(580, 500, 'CDMA 靠编码区分', PURP, PURP_BG, size=16, h=34, pad=14))

    items = [
        (0, top),
        (1, coll),
        (2, t1),
        (4, t2),
        (5, t3),
        (6, bar1),
        (7, bar2),
        (8, chips3),
    ]
    return dict(static='', items=items)


SCENES['4.4'] = s44
