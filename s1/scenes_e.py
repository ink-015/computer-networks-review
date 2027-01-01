# -*- coding: utf-8 -*-
"""s1 场景 1.11 / 1.12 / 1.12a / 1.13 / 1.14 —— 四次挥手、AIMD、AIMD 算例、公平性、速查。"""
import math
from kit import *
from scenes_d import darrow, DRAW_JS

SCENES = {}


# --------------------------------------------------------------------------- 1.11
def s111():
    base = ('<line x1="520" y1="60" x2="520" y2="502" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="4 8"/>'
            '<line x1="1400" y1="60" x2="1400" y2="502" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="4 8"/>'
            '<rect x="370" y="2" width="300" height="58" rx="16" fill="#ffffff" stroke="#bfd3ff" stroke-width="2" filter="url(#shadowSm)"/>'
            f'<circle cx="404" cy="31" r="6" fill="{BLUE}"/>'
            '<text x="537" y="39" font-size="23" font-weight="700" fill="#17212e" text-anchor="middle">客户端 · 主动关闭方</text>'
            '<rect x="1250" y="2" width="300" height="58" rx="16" fill="#ffffff" stroke="#a7e3d9" stroke-width="2" filter="url(#shadowSm)"/>'
            f'<circle cx="1284" cy="31" r="6" fill="{TEAL}"/>'
            '<text x="1417" y="39" font-size="23" font-weight="700" fill="#17212e" text-anchor="middle">服务器 · 被动关闭方</text>')
    a1 = darrow('sc15_a1', 548, 140, 1342, 140, PURP, 'FIN：我这边不再发数据了', 945, 122)
    a2 = darrow('sc15_a2', 1372, 214, 548, 214, TEAL, 'ACK', 945, 198)
    a3 = darrow('sc15_a3', 1372, 322, 548, 322, PURP, 'FIN：我也发完了', 945, 306)
    a4 = darrow('sc15_a4', 578, 396, 1342, 396, TEAL, 'ACK', 945, 380)
    half = chip(720, 244, '半关闭：客户端不再发，服务器还能继续发完剩下的数据', AMBER, AMBER_BG, size=21, h=46, pad=20)
    bar = (panel(120, 442, 360, 120, rx=18, fill=WHITE, stroke=TEAL_BD, shadow=False) +
           T(142, 476, 'TIME_WAIT：等 2MSL', size=21, fill=TEAL, weight=800) +
           f'<rect id="sc15_bar" x="142" y="498" width="300" height="14" rx="7" fill="{TEAL}" fill-opacity="0.35"/>' +
           T(142, 544, '最长报文段寿命 MSL 的两倍', size=18, fill=MUT, weight=600))
    items = [
        (0, base + a1 + a2 + a3 + a4),
        (0, chip(120, 84, '两个方向各自关闭 → 四次挥手', BLUE, BLUE_BG, size=22, h=48, pad=22), 'fade', 0.15),
        (1, half),
        (3, chip(1300, 430, '实际抓包可能只见 3 条：FIN 与 ACK 可合并', PURP, PURP_BG, size=21, h=46, pad=20)),
        (4, chip(120, 380, 'TIME_WAIT 只在主动关闭方', TEAL, TEAL_BG, size=21, h=46, pad=20)),
        (5, bar),
        (6, chip(560, 446, '① 最后的 ACK 丢了还能重传', BLUE, BLUE_BG, size=21, h=44, pad=18) +
            chip(560, 500, '② 让本连接残留的旧报文自然消亡', BLUE, BLUE_BG, size=21, h=44, pad=18)),
    ]
    js = DRAW_JS % "[['sc15_a1',S[1],0.0,1.0],['sc15_a2',S[1],0.5,0.9],['sc15_a3',S[2],0.0,1.0],['sc15_a4',S[2],0.55,0.9]]"
    js += '''
  const p = cl((lt - S[5] + 0.1)/Math.max(1.0, (S[6] - S[5]) + 1.2), 0, 1);
  g('sc15_bar').setAttribute('width', Math.max(0, 300*(1-p)).toFixed(1));
'''
    return dict(static='', items=items, custom=js)


SCENES['1.11'] = s111


# --------------------------------------------------------------------------- 1.12
def s112():
    px = lambda t: 200 + 58 * t
    py = lambda c: 460 - 24 * c

    axis = (f'<line x1="200" y1="460" x2="1060" y2="460" stroke="#94a3b8" stroke-width="2.5"/>'
            f'<line x1="200" y1="460" x2="200" y2="56" stroke="#94a3b8" stroke-width="2.5"/>'
            + T(200, 44, 'cwnd（MSS）', size=20, fill=MUT, weight=700)
            + T(1064, 492, 'RTT', size=19, fill=MUT, weight=700)
            + ''.join(hline(px(t), 460, px(t), 468, '#94a3b8', 2) +
                      T(px(t), 492, str(t), size=17, fill=MUT, weight=600, anchor='middle', mono=True)
                      for t in range(0, 15, 2))
            + ''.join(T(192, py(c) + 6, str(c), size=17, fill=MUT, weight=600, anchor='end', mono=True)
                      for c in (4, 8, 12, 16)))

    def P(pts, color=BLUE, sw=4, dash=None):
        d = ' '.join(('M' if i == 0 else 'L') + ' %.1f %.1f' % (px(t), py(c)) for i, (t, c) in enumerate(pts))
        da = f' stroke-dasharray="{dash}"' if dash else ''
        return (f'<path class="it" data-at="{P.at}" data-anim="draw" d="{d}" fill="none" stroke="{color}" '
                f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" pathLength="1"{da} opacity="0"/>')

    items = [(0, axis)]
    # 慢启动 1-2-4-8
    items.append((3, '<path class="it" data-at="3" data-anim="draw" '
                     'd="M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="#2563eb" stroke-width="4.5" '
                     'stroke-linecap="round" stroke-linejoin="round" pathLength="1" opacity="0"/>' % (
                         px(0), py(1), px(1), py(2), px(2), py(4), px(3), py(8))))
    items.append((3, T(212, 250, '慢启动', size=22, fill=BLUE, weight=800), 'fade', 0.4))
    # 拥塞避免 8-9-10-11
    items.append((4, '<path class="it" data-at="4" data-anim="draw" '
                     'd="M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="#0d9488" stroke-width="4.5" '
                     'stroke-linecap="round" stroke-linejoin="round" pathLength="1" opacity="0"/>' % (
                         px(3), py(8), px(4), py(9), px(5), py(10), px(6), py(11))))
    items.append((4, T(388, 168, '拥塞避免（线性）', size=21, fill=TEAL, weight=800), 'fade', 0.4))
    # 三个冗余 ACK：垂直减半 + 快速恢复平台
    items.append((5, '<path class="it" data-at="5" data-anim="draw" '
                     'd="M %.1f %.1f L %.1f %.1f" fill="none" stroke="#b91c1c" stroke-width="4.5" '
                     'stroke-linecap="round" pathLength="1" opacity="0"/>' % (px(6), py(11), px(6.2), py(5.5))))
    items.append((5, '<path class="it" data-at="5" data-anim="draw" data-delay="0.35" '
                     'd="M %.1f %.1f L %.1f %.1f" fill="none" stroke="#b91c1c" stroke-width="4.5" '
                     'stroke-linecap="round" pathLength="1" opacity="0"/>' % (px(6.2), py(5.5), px(6.95), py(5.5))))
    items.append((5, T(570, 224, '3 个冗余 ACK → 减半', size=21, fill=RED, weight=800), 'fade', 0.3))
    items.append((5, f'<circle cx="{px(6):.1f}" cy="{py(11):.1f}" r="7" fill="{RED}"/>', 'pop', 0.2))
    # 超时：垂直陡降回 1
    items.append((6, '<path class="it" data-at="6" data-anim="draw" '
                     'd="M %.1f %.1f L %.1f %.1f" fill="none" stroke="#64748b" stroke-width="4.5" '
                     'stroke-dasharray="10 8" stroke-linecap="round" pathLength="1" opacity="0"/>' % (
                         px(9.1), py(7.7), px(9.1), py(1))))
    items.append((6, T(716, 430, '超时 → cwnd 降回 1', size=20, fill=GRAY, weight=800, anchor='end'), 'fade', 0.3))
    # 快速恢复退出，回到拥塞避免
    items.append((8, '<path class="it" data-at="8" data-anim="draw" '
                     'd="M %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="#0d9488" stroke-width="4.5" '
                     'stroke-linecap="round" stroke-linejoin="round" pathLength="1" opacity="0"/>' % (
                         px(6.95), py(5.5), px(7.0), py(5.5), px(9.1), py(7.7))))
    items.append((8, T(718, 358, '新 ACK → 拥塞避免', size=19, fill=TEAL, weight=700, anchor='end'), 'fade', 0.4))
    # 重新慢启动
    items.append((9, '<path class="it" data-at="9" data-anim="draw" '
                     'd="M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="#2563eb" '
                     'stroke-width="4" stroke-linecap="round" stroke-linejoin="round" pathLength="1" opacity="0.75"/>' % (
                         px(9.4), py(1), px(10.4), py(2), px(11.4), py(4), px(12.2), py(5.5), px(14.2), py(7.3))))

    # 右侧说明
    r = []
    r.append((0, chip(1180, 24, 'LastByteSent − LastByteAcked ≤ cwnd', BLUE, BLUE_BG, size=21, h=46, pad=18, mono=True)))
    r.append((1, chip(1180, 82, '速率 ≈ cwnd / RTT；发送窗口 = min(cwnd, rwnd)', TEAL, TEAL_BG, size=20, h=46, pad=18)))
    r.append((2, chip(1180, 140, 'cwnd 管网络', AMBER, AMBER_BG, size=20, h=42, pad=16) +
                  chip(1420, 140, 'rwnd 管接收方', BLUE, BLUE_BG, size=20, h=42, pad=16) +
                  T(1660, 169, '谁小谁说了算', size=20, fill=MUT, weight=700)))
    S3 = (panel(1180, 200, 600, 58, rx=16, fill=WHITE, stroke=BLUE_BD, shadow=False) +
          T(1202, 237, '① 慢启动：每个新 ACK +1 MSS → 每 RTT 翻倍', size=21, fill=BLUE, weight=700))
    S4 = (panel(1180, 266, 600, 58, rx=16, fill=WHITE, stroke=TEAL_BD, shadow=False) +
          T(1202, 303, '② 拥塞避免：每 RTT 只 +1 MSS（线性）', size=21, fill=TEAL, weight=700))
    S5 = (panel(1180, 332, 600, 58, rx=16, fill=WHITE, stroke=RED_BD, shadow=False) +
          T(1202, 369, '③ 3 个冗余 ACK：ssthresh=cwnd/2，cwnd=ssthresh+3', size=20, fill=RED, weight=700))
    S6 = (panel(1180, 398, 600, 58, rx=16, fill=WHITE, stroke=GRAY_BD, shadow=False) +
          T(1202, 435, '超时：ssthresh=cwnd/2，cwnd = 1 MSS → 慢启动', size=20, fill=GRAY, weight=700))
    S8 = (panel(1180, 464, 600, 54, rx=16, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
          T(1202, 499, '快速恢复收到新 ACK：cwnd = ssthresh → 拥塞避免', size=19, fill='#0f5e55', weight=700))
    for i, sv in enumerate([S3, S4, S5, S6, S8]):
        r.append(([3, 4, 5, 6, 8][i], sv))
    r.append((9, chip(180, 520, '锯齿 = 加性增、乘性减（AIMD）', PURP, PURP_BG, size=23, h=54, pad=24)))
    return dict(static='', items=items + r)


SCENES['1.12'] = s112


# --------------------------------------------------------------------------- 1.12a
def s112a():
    px = lambda t: 220 + 80 * t
    py = lambda c: 440 - 36 * c
    axis = (f'<line x1="220" y1="440" x2="980" y2="440" stroke="#94a3b8" stroke-width="2.5"/>'
            f'<line x1="220" y1="440" x2="220" y2="60" stroke="#94a3b8" stroke-width="2.5"/>'
            + T(220, 48, 'cwnd（MSS）', size=20, fill=MUT, weight=700)
            + T(984, 470, 'RTT', size=19, fill=MUT, weight=700)
            + ''.join(hline(px(t), 440, px(t), 448, '#94a3b8', 2) +
                      T(px(t), 470, str(t), size=17, fill=MUT, weight=600, anchor='middle', mono=True)
                      for t in range(0, 10))
            + ''.join(T(210, py(c) + 6, str(c), size=17, fill=MUT, weight=600, anchor='end', mono=True)
                      for c in (1, 2, 4, 5, 8, 10)))

    def path(pts, color, sw=4.5, dash=None, at=0, delay=0, op=1):
        d = ' '.join(('M' if i == 0 else 'L') + ' %.1f %.1f' % (px(t), py(c)) for i, (t, c) in enumerate(pts))
        da = f' stroke-dasharray="{dash}"' if dash else ''
        return (f'<path class="it" data-at="{at}" data-anim="draw" data-delay="{delay}" d="{d}" fill="none" '
                f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" '
                f'pathLength="1" opacity="0"{da}/>')

    # 慢启动 1-2-4-8，拥塞避免 8-9-10
    slow = path([(0, 1), (1, 2), (2, 4), (3, 8)], BLUE, at=2)
    ca = path([(3, 8), (4, 9), (5, 10)], TEAL, at=3)
    extra = []
    # ssthresh 线
    extra.append((1, f'<line x1="220" y1="{py(8):.0f}" x2="980" y2="{py(8):.0f}" stroke="{AMBER}" stroke-width="2.5" '
                     f'stroke-dasharray="10 8"/>' + T(232, py(8) - 10, 'ssthresh = 8', size=20, fill=AMBER, weight=800)))
    extra.append((2, T(240, 430, '1 → 2 → 4 → 8', size=22, fill=BLUE, weight=800)))
    extra.append((3, T(468, py(10) - 14, '8 → 9 → 10', size=22, fill=TEAL, weight=800)))
    # s4：ssthresh 降到 5
    extra.append((4, f'<line x1="620" y1="{py(5):.0f}" x2="980" y2="{py(5):.0f}" stroke="{AMBER}" stroke-width="3" '
                     f'stroke-dasharray="10 8"/>' + T(760, 250, 'ssthresh = 10 / 2 = 5', size=21, fill=AMBER,
                                                      weight=800)))
    # s5：3 dupACK → cwnd = 5+3 = 8 快速恢复
    extra.append((5, path([(5, 10), (5.12, 8)], RED, sw=4.5, at=5) +
                     f'<circle cx="{px(5):.0f}" cy="{py(10):.0f}" r="7" fill="{RED}"/>' +
                     path([(5.12, 8), (5.72, 8)], RED, sw=4.5, at=5, delay=0.3) +
                     T(650, py(8) - 12, 'cwnd = 5 + 3 = 8（快速恢复）', size=20, fill=RED, weight=800)))
    # s6：新 ACK → cwnd = 5，回拥塞避免
    extra.append((6, path([(5.72, 8), (5.72, 5)], BLUE, sw=4.5, at=6) +
                     path([(5.72, 5), (6.72, 6), (7.72, 7)], BLUE, sw=4.5, at=6, delay=0.3) +
                     T(700, 424, '新 ACK → cwnd = 5', size=20, fill=BLUE, weight=800)))
    # s7：超时分支（灰虚线）
    extra.append((7, path([(5, 10), (5.5, 1)], GRAY, sw=4, at=7) +
                     path([(5.5, 1), (6.5, 2), (7.5, 4), (8.05, 5)], GRAY, sw=4, at=7, delay=0.3) +
                     T(600, 502, '若超时：ssthresh = 5，cwnd = 1 → 慢启动', size=19, fill=GRAY, weight=800)))

    cards = [
        (0, '考法：慢启动几个 RTT 到门限？单位 = MSS', BLUE, BLUE_BG),
        (1, '设 ssthresh = 8 MSS，cwnd 从 1 MSS 起步', GRAY, GRAY_BG),
        (2, '慢启动：1 → 2 → 4 → 8（每 RTT 翻倍）', BLUE, BLUE_BG),
        (3, '拥塞避免：8 → 9 → 10（每 RTT +1）', TEAL, TEAL_BG),
        (4, '3 个冗余 ACK：ssthresh = 10 / 2 = 5', AMBER, AMBER_BG),
        (5, 'cwnd = 5 + 3 = 8 → 快速恢复', RED, RED_BG),
        (6, '收到新 ACK：cwnd = ssthresh = 5 → 拥塞避免', TEAL, TEAL_BG),
        (7, '若改为超时：ssthresh = 5，cwnd = 1 → 慢启动', GRAY, GRAY_BG),
    ]
    r = []
    for i, (at, txt, fg, bg) in enumerate(cards):
        r.append((at, chip(1040, 20 + i * 56, txt, fg, bg, size=21, h=46, pad=20)))
    r.append((8, panel(180, 512, 1600, 62, rx=18, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
                 T(960, 552, '判断题最爱考：冗余 ACK → 快速恢复；超时 → 慢启动', size=28, fill=PURP, weight=800,
                   anchor='middle')))

    items = [(0, axis), (2, slow), (3, ca)]
    items += extra
    items += r
    return dict(static='', items=items)


SCENES['1.12a'] = s112a


# --------------------------------------------------------------------------- 1.13
def s113():
    formula = (panel(140, 8, 1640, 74, rx=20, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
               T(960, 56, 'K 条连接共享瓶颈带宽 R → 每条平均分到 R / K', size=30, fill=BLUE, weight=800,
                 anchor='middle'))
    pre = [('① RTT 相同', '各条连接的往返时延一样'), ('② 流数固定', '参与分享的连接数不变'),
           ('③ 都在拥塞避免', '同一阶段，不在慢启动')]
    pre_cards = []
    for i, (t1, t2) in enumerate(pre):
        x = 140 + i * 560
        pre_cards.append(panel(x, 104, 520, 130, rx=20, fill=WHITE, stroke='#e4eaf2', shadow=False) +
                         f'<rect x="{x}" y="104" width="520" height="8" rx="4" fill="{TEAL}"/>' +
                         T(x + 28, 156, t1, size=28, fill=INK, weight=800) +
                         T(x + 28, 202, t2, size=21, fill=MUT, weight=600))
    bad = (panel(140, 254, 800, 92, rx=18, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
           T(168, 290, '反例 ①：UDP 不做拥塞控制', size=23, fill=AMBER, weight=800) +
           T(168, 326, '它会一直抢，把带宽占得更狠', size=20, fill=AMBER, weight=600) +
           panel(980, 254, 800, 92, rx=18, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
           T(1008, 290, '反例 ②：浏览器开多条并行 TCP', size=23, fill=AMBER, weight=800) +
           T(1008, 326, '同一个网站开多个连接，等于多占份额', size=20, fill=AMBER, weight=600))
    alg = [('CUBIC', ['Linux 默认 · 丢包驱动', '窗口按「距上次拥塞的时间」的三次方增长'], BLUE, BLUE_BG),
           ('BBR', ['模型驱动：量出瓶颈带宽与最小 RTT', '目标 = 瓶颈带宽 × 最小 RTT（BDP）'], TEAL, TEAL_BG),
           ('ECN', ['网络帮忙：路由器在 IP 首部打标记', '不丢包，靠 ACK 的 ECE 位通知发送方'], PURP, PURP_BG)]
    alg_cards = []
    for i, (nm, lines, c, bg) in enumerate(alg):
        x = 140 + i * 560
        alg_cards.append(panel(x, 380, 520, 176, rx=20, fill=WHITE, stroke='#e4eaf2', shadow=False) +
                         badge(x + 46, 424, '', c, bg) +
                         T(x + 76, 436, nm, size=32, fill=c, weight=800, mono=True) +
                         TL(x + 30, 486, lines, size=20, fill=INK, dy=32))
    items = [(0, formula)]
    for i, c in enumerate(pre_cards):
        items.append((1, c))
    items.append((2, bad))
    for i, c in enumerate(alg_cards):
        items.append((3 + i, c))
    items.append((5, chip(140, 566, '以上三条算法了解即可；结论与三前提才是考点', GRAY, GRAY_BG, size=20, h=42, pad=18)))
    return dict(static='', items=items)


SCENES['1.13'] = s113


# --------------------------------------------------------------------------- 1.14
def s114():
    def check(x, y, color=TEAL):
        return (f'<path d="M {x} {y} l 7 8 l 13 -15" fill="none" stroke="{color}" stroke-width="3.5" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    nest = (R(140, 8, 800, 170, rx=20, fill=WHITE, stroke='#e4eaf2', shadow=False) +
            T(168, 46, '分组交换', size=27, fill=INK, weight=800) +
            T(168, 82, '每个分组独立寻址、层层封装 → 首部开销更大', size=20, fill=RED, weight=700) +
            ''.join(chip(168 + i * 186, 108, nm, c, bg, size=20, h=44, pad=14)
                    for i, (nm, c, bg) in enumerate([('报文', GRAY, GRAY_BG), ('段', TEAL, TEAL_BG),
                                                     ('数据报', BLUE, BLUE_BG), ('帧', PURP, PURP_BG)])))
    circuit = (R(980, 8, 800, 170, rx=20, fill=WHITE, stroke='#e4eaf2', shadow=False) +
               T(1008, 46, '电路交换', size=27, fill=INK, weight=800) +
               T(1008, 82, '建好通路后沿固定路径连续传输', size=20, fill=MUT, weight=600) +
               T(1008, 118, '不用给每个数据单元加寻址信息 → 首部开销小', size=20, fill=TEAL, weight=700))
    ports = [('21', 'FTP'), ('22', 'SSH'), ('23', 'Telnet'), ('25', 'SMTP'), ('53', 'DNS'), ('80', 'HTTP'),
             ('110', 'POP3'), ('143', 'IMAP'), ('443', 'HTTPS')]
    pc = []
    for i, (p, nm) in enumerate(ports):
        x = 140 + i * 184
        pc.append(R(x, 226, 172, 112, rx=16, fill=WHITE, stroke=BLUE_BD, sw=2))
        pc.append(T(x + 86, 284, p, size=38, fill=BLUE, weight=800, anchor='middle', mono=True))
        pc.append(T(x + 86, 318, nm, size=21, fill=INK, weight=700, anchor='middle', mono=True))
    port_block = T(140, 214, '常用端口速查', size=20, fill=MUT, weight=700) + ''.join(pc)

    L = ['流控 → 接收方 ｜ 拥塞控制 → 网络',
         'rwnd 第 4 行 16 位 ｜ MSS 不含 TCP 首部',
         '序号按字节算，不按段算']
    Rr = ['3 个冗余 ACK → 快速恢复 ｜ 超时 → 慢启动',
          'UDP 无连接、不可靠（要可靠靠自己）',
          'UDP 校验和只是弱检错（只检不纠）']
    l_items = ''.join(f'<g class="it" data-at="4">{check(150, 408 + i * 52)}' +
                      T(188, 418 + i * 52, s, size=23, fill=INK, weight=700) + '</g>'
                      for i, s in enumerate(L))
    r4 = (f'<g class="it" data-at="4">{check(984, 408)}' +
          T(1022, 418, Rr[0], size=23, fill=INK, weight=700) + '</g>')
    r5 = (''.join(f'<g class="it" data-at="5">{check(984, 408 + (i + 1) * 52)}' +
                  T(1022, 418 + (i + 1) * 52, Rr[i + 1], size=23, fill=INK, weight=700) + '</g>'
                  for i in range(2)))
    items = [
        (1, nest),
        (2, circuit),
        (3, port_block),
        (4, ''),
    ]
    # l_items / r4 / r5 是手写 class=it，直接当 raw 静态内容放入
    items = [(1, nest), (2, circuit), (3, port_block)]
    raw = l_items + r4 + r5 + T(140, 370, '易混点最后一次过一遍：', size=20, fill=MUT, weight=700)
    return dict(static=raw, items=items)


SCENES['1.14'] = s114
