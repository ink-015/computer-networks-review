# -*- coding: utf-8 -*-
"""s2 场景 2.8 / 2.9 / 2.9a / 2.9b / 2.10 / 2.10a / 2.11。"""
from kit import *

SCENES = {}


def bits_row(x0, y, s, w=40, h=40, gap=5, grp=8, ggap=30, fill=BLUE_BG, stroke=BLUE_BD, tc=BLUE,
             size=20, hi=None, hi_fill=AMBER_BG, hi_stroke=AMBER_BD, hi_tc=AMBER):
    """把 0/1 串画成小格；hi 为高亮的位下标集合。"""
    out = []
    for i, ch in enumerate(s):
        g = i // grp
        x = x0 + g * (grp * (w + gap) - gap + ggap) + (i % grp) * (w + gap)
        f, st, c = (hi_fill, hi_stroke, hi_tc) if (hi and i in hi) else (fill, stroke, tc)
        out.append(R(x, y, w, h, rx=7, fill=f, stroke=st, sw=1.6))
        out.append(T(x + w / 2, y + h / 2 + size * 0.36, ch, size=size, fill=c, weight=800,
                     anchor='middle', mono=True))
    return ''.join(out)


def grid_w(grp=4, w=40, gap=5, ggap=30, n=8):
    one = n * (w + gap) - gap
    return grp * one + (grp - 1) * ggap


# --------------------------------------------------------------------------- 2.8
def s28():
    label = T(140, 20, 'IPv4 地址 = 32 位 = 4 个八位组，点分十进制（每段 0–255）', size=22, fill=INK, weight=800)
    W = grid_w()
    x0 = (1920 - W) // 2
    skeleton = ''.join(bits_row(x0, 60, '0' * 32, fill=WHITE, stroke=LINE, tc=DIM, size=18))
    bits = bits_row(x0, 60, '11000000101010000000000110000010', size=19)
    decs = ''.join(T(x0 + g * (8 * 45 - 5 + 30) + (8 * 45 - 5) / 2, 52, s, size=26, fill=INK, weight=800,
                     anchor='middle', mono=True) for g, s in enumerate(('192', '168', '1', '130')))
    xsplit = x0 + 3 * (8 * 45 - 5 + 30)
    nethost = (R(x0, 112, xsplit - 30 - x0, 8, rx=4, fill=BLUE) +
               R(xsplit, 112, 8 * 45 - 5, 8, rx=4, fill=AMBER) +
               T((x0 + xsplit - 30) / 2, 146, '网络位 24 位（/24）', size=19, fill=BLUE, weight=700, anchor='middle') +
               T(xsplit + (8 * 45 - 5) / 2, 146, '主机位 8 位', size=19, fill=AMBER, weight=700, anchor='middle'))
    data = [
        ('A', '1 – 126', '/8', '0xxxxxxx', '255.0.0.0'),
        ('B', '128 – 191', '/16', '10xxxxxx', '255.255.0.0'),
        ('C', '192 – 223', '/24', '110xxxxx', '255.255.255.0'),
        ('D', '224 – 239', '组播', '1110xxxx', '不划分网络'),
        ('E', '240 – 255', '保留', '1111xxxx', '实验保留'),
    ]
    tbl, ty = table(140, 170, ['类', '首段范围', '前缀', '首字节开头', '默认掩码'], data, [100, 220, 140, 220, 300],
                    rh=38, hh=40, size=19, hsize=17)
    priv = card(1230, 170, 550, 230, '私有地址块（不能在公网路由）',
                ['10.0.0.0/8', '172.16.0.0/12（172.16 – 172.31）', '192.168.0.0/16'], color=TEAL,
                tsize=21, size=19, gap=60)
    specials = (chip(140, 412, '127.0.0.0/8：环回（本机）', BLUE, BLUE_BG, size=20, h=42, pad=18) +
                chip(520, 412, '0.0.0.0：本机 / 未知', GRAY, GRAY_BG, size=20, h=42, pad=18) +
                chip(880, 412, '255.255.255.255：受限广播', PURP, PURP_BG, size=20, h=42, pad=18))
    strip = (panel(140, 470, 1640, 44, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
             T(170, 499, '有类编址已过时（现在都用 CIDR）；但考题还会让判断类别 → 第一段区间要背牢',
               size=20, fill=AMBER, weight=800))
    items = [
        (0, label + skeleton),
        (1, bits + decs + nethost),
        (2, tbl, 'fade', 0.1),
        (3, hlbox(138, 170 + 40, 982, 76, BLUE, rx=8, sw=2)),
        (4, hlbox(138, 170 + 40 + 76, 982, 114, BLUE, rx=8, sw=2)),
        (5, priv, 'left'),
        (6, specials),
        (7, strip),
    ]
    return dict(static='', items=items)


SCENES['2.8'] = s28


# --------------------------------------------------------------------------- 2.9
def s29():
    bar24 = (R(140, 0, 1640, 54, rx=12, fill=BLUE_BG, stroke=BLUE_BD, sw=2) +
             T(960, 35, '192.168.1.0/24 ｜ 主机位 8 位 → 256 个地址（可用 254 台）', size=22, fill=BLUE,
               weight=800, anchor='middle'))
    split = (R(140, 0, 810, 54, rx=12, fill=BLUE_BG, stroke=BLUE_BD, sw=2) +
             T(545, 35, '192.168.1.0/25 ｜ 可用 .1 – .126', size=22, fill=BLUE, weight=800, anchor='middle') +
             R(950, 0, 830, 54, rx=12, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
             T(1365, 35, '192.168.1.128/25 ｜ 可用 .129 – .254', size=22, fill=TEAL, weight=800, anchor='middle') +
             T(545, 80, '网络 .0 · 广播 .127', size=18, fill=BLUE, weight=700, anchor='middle') +
             T(1365, 80, '网络 .128 · 广播 .255', size=18, fill=TEAL, weight=700, anchor='middle'))
    mask = (T(140, 132, '前缀 /25 → 掩码：25 个 1 + 7 个 0', size=21, fill=MUT, weight=700) +
            T(140, 172, '11111111.11111111.11111111.10000000 = 255.255.255.128', size=25, fill=PURP,
              weight=800, mono=True))
    c3 = (chip(140, 196, 'IP 按位与 掩码 → 网络地址（主机位全 0）', BLUE, BLUE_BG, size=20, h=42, pad=18) +
          chip(830, 196, '主机位全 1 → 广播地址', RED, RED_BG, size=20, h=42, pad=18))
    data = [('/24', '256', '254', '255.255.255.0'),
            ('/25', '128', '126', '255.255.255.128'),
            ('/26', '64', '62', '255.255.255.192'),
            ('/27', '32', '30', '255.255.255.224')]
    tbl, ty = table(140, 262, ['前缀', '地址数 2^(32−n)', '可用主机 2^(32−n) − 2', '子网掩码'], data,
                    [140, 280, 330, 420], rh=40, hh=42, size=20, hsize=18)
    card_cidr = card(1340, 262, 440, 202, 'CIDR 主机数',
                     ['主机数 = 2^(32−n) − 2', '/24 → 254 台', '/26 → 62 台'], color=PURP,
                     tsize=21, size=19, gap=32)
    hl = hlbox(138, 262 + 42 + 2 * 40, 1174, 40, AMBER, rx=8, sw=2)
    strip = (panel(140, 484, 1640, 42, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
             T(170, 512, 'CIDR：前缀长度任意；还能把多条小路由聚合成一条大路由 → 减小转发表（下一小节 2.9b）',
               size=19, fill=PURP, weight=800))
    items = [
        (0, bar24),
        (1, split),
        (2, mask),
        (3, c3),
        (4, hlbox(140, 0, 810, 54, BLUE, rx=12, sw=3) + hlbox(950, 0, 830, 54, TEAL, rx=12, sw=3),
         'fade', 0.1),
        (5, tbl + card_cidr),
        (6, hl),
        (7, strip),
    ]
    return dict(static='', items=items)


SCENES['2.9'] = s29


# --------------------------------------------------------------------------- 2.9a
def s29a():
    q = T(140, 26, '末段 130 = 10000010 ｜ /26 → 前 26 位网络：末段的前 2 位属网络，后 6 位是主机位',
          size=21, fill=INK, weight=800)
    bits = bits_row(140, 44, '10000010', w=58, h=58, gap=6, grp=99, ggap=0, size=24, fill=AMBER_BG,
                    stroke=AMBER_BD, tc=AMBER, hi={0, 1})
    brk = (T(203, 130, '网络位（/26 的末 2 位）', size=17, fill=BLUE, weight=700, anchor='middle') +
           T(468, 130, '主机位 6 位', size=17, fill=AMBER, weight=700, anchor='middle'))
    rng = (panel(760, 44, 1020, 74, rx=14, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
           T(782, 76, '128（网络）', size=19, fill=AMBER, weight=800) +
           T(1760, 76, '191（广播）', size=19, fill=AMBER, weight=800, anchor='end') +
           T(1270, 108, '块大小 64：130 落在 128 – 191 → 属于 .128 这个 /26 子网', size=20, fill=AMBER,
             weight=700, anchor='middle'))
    steps = [
        ('① 块大小 2^6 = 64', '130 ∈ [128, 191] → .128 子网'),
        ('② 网络地址：主机位全 0', '→ 192.168.1.128'),
        ('③ 广播地址：主机位全 1', '128 + 63 = 191 → 192.168.1.191'),
        ('④ 可用主机：129 – 190', '2^6 − 2 = 62 台'),
    ]
    step_cards = ''.join(card(140, 154 + i * 92, 820, 84, t, [s2], color=c, tsize=22, size=18, gap=28)
                         for i, ((t, s2), c) in enumerate(zip(steps, (BLUE, BLUE, RED, TEAL))))
    res_net = box(1000, 154, 780, 96, '192.168.1.128', sub='网络地址（主机位全 0）', color=BLUE, size=36, ssize=18)
    res_bc = box(1000, 262, 780, 96, '192.168.1.191', sub='广播地址（主机位全 1）', color=RED, size=36, ssize=18)
    res_host = box(1000, 370, 780, 96, '129 – 190', sub='可用主机 62 台', color=TEAL, size=36, ssize=18)
    formula = chip(1640, 474, '✓ 2^6 − 2 = 62', TEAL, TEAL_BG, size=19, h=38, pad=14, anchor='end')
    items = [
        (0, q + bits + brk),
        (1, rng + step_cards[:0] + card(140, 154, 820, 84, steps[0][0], [steps[0][1]], color=BLUE,
                                         tsize=22, size=18, gap=28)),
        (2, card(140, 246, 820, 84, steps[1][0], [steps[1][1]], color=BLUE, tsize=22, size=18, gap=28) +
            res_net, 'fade', 0.1),
        (3, card(140, 338, 820, 84, steps[2][0], [steps[2][1]], color=RED, tsize=22, size=18, gap=28) +
            res_bc, 'fade', 0.1),
        (4, card(140, 430, 820, 84, steps[3][0], [steps[3][1]], color=TEAL, tsize=22, size=18, gap=28) +
            res_host, 'fade', 0.1),
        (5, formula),
    ]
    return dict(static='', items=items)


SCENES['2.9a'] = s29a


# --------------------------------------------------------------------------- 2.9b
def s29b():
    head = T(140, 26, '题：把 10.0.0.0/24 ~ 10.0.3.0/24 四条路由聚合成一条', size=23, fill=INK, weight=800)
    rows = ''
    for i, (suffix, bits) in enumerate([('0', '00000000'), ('1', '00000001'), ('2', '00000010'), ('3', '00000011')]):
        y = 52 + i * 68
        rows += T(140, y + 36, '10.0.%s.0/24' % suffix, size=23, fill=INK, weight=700, mono=True)
        rows += bits_row(360, y, bits, w=48, h=54, gap=6, grp=99, ggap=0, size=22, fill=WHITE,
                         stroke=LINE, tc=INK)
    amber = ''.join(R(360 + 6 * 54, 52 + i * 68 - 4, 2 * 54 - 6 + 8, 62, rx=9, fill=AMBER,
                      stroke=AMBER, sw=2.5, extra='fill-opacity="0.12"') for i in range(4))
    common = hlbox(354, 48, 6 * 54 - 6 + 12, 4 * 68 + 62 - 68 + 8, BLUE, rx=12, sw=2.5, fo=0.08)
    chip22 = chip(140, 330, '共同前缀 = 前两段 16 位 + 第三段前 6 位 = 22 位', PURP, PURP_BG, size=21, h=44, pad=18)
    chip1024 = chip(720, 330, '地址数 2^(32−22) = 2^10 = 1024 个', TEAL, TEAL_BG, size=21, h=44, pad=18)
    res = box(1090, 70, 680, 140, '10.0.0.0/22', sub='恰好覆盖 .0 – .3（1024 个地址）', color=PURP, size=56, ssize=19)
    arrow = arr(950, 140, 1080, 140, PURP, sw=4, head=14)
    strip = (panel(140, 396, 1640, 50, rx=14, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
             T(170, 429, '聚合条件：块大小对齐 + 覆盖恰好 —— 若只合 10.0.0.0 ~ 10.0.2.0 这 3 个 /24，就写不成一条前缀',
               size=21, fill=AMBER, weight=800))
    ans = (panel(140, 464, 1640, 50, rx=14, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
           T(170, 497, '答：10.0.0.0/22 ｜ 覆盖 10.0.0.0 – 10.0.3.255 ｜ 共 1024 个地址',
             size=22, fill='#0f5e55', weight=800))
    items = [
        (0, head + rows),
        (1, amber),
        (2, common),
        (3, chip22),
        (4, arrow + res, 'pop'),
        (5, chip1024),
        (6, strip + ans),
    ]
    return dict(static='', items=items)


SCENES['2.9b'] = s29b


# --------------------------------------------------------------------------- 2.10
def s210():
    data = [
        ('206.0.64.0/18', '0', '206.0.64.0 – 206.0.127.255'),
        ('206.0.68.0/22', '1', '206.0.68.0 – 206.0.71.255'),
        ('206.0.71.128/25', '2', '206.0.71.128 – 206.0.71.255'),
        ('0.0.0.0/0（默认）', '3', '所有地址'),
    ]
    tbl, ty = table(140, 0, ['前缀', '输出端口', '覆盖的地址范围'], data, [360, 180, 540], rh=54, hh=44,
                    size=20, hsize=18)
    rule = card(1220, 0, 560, 156, '规则：取最长的那条匹配', ['前缀越长 → 范围越小 → 越具体', '逐行比对，列出所有匹配行', '挑前缀位数最多的一行'],
                color=BLUE, tsize=22, size=18, gap=30)
    chip_trie = chip(1220, 176, '实现：前缀组织成 Trie，硬件一次查完（了解）', GRAY, GRAY_BG, size=18, h=40, pad=16)
    chip_met = chip(1220, 228, '前缀相同 → 比路由度量 / BGP 策略（第 5 章）', GRAY, GRAY_BG, size=18, h=40, pad=16)
    defp = (panel(1220, 280, 560, 62, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(1240, 306, '默认路由 0.0.0.0/0（长度 0）', size=19, fill=AMBER, weight=800) +
            T(1240, 330, '匹配所有地址，只在没有更具体前缀时兜底', size=17, fill=AMBER, weight=700))
    chip_ord = chip(1220, 356, '顺序：永远先取最长的，不是先查到的', RED, RED_BG, size=18, h=40, pad=16)
    bars = (R(140, 300, 1020, 42, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=2) +
            T(160, 328, '/18 → 206.0.64.0 – 206.0.127.255：16384 个地址', size=19, fill=BLUE, weight=700) +
            R(140, 350, 640, 42, rx=10, fill=AMBER_BG, stroke=AMBER_BD, sw=2) +
            T(160, 378, '/22 · 1024 个地址', size=19, fill=AMBER, weight=700) +
            R(140, 400, 320, 42, rx=10, fill=RED_BG, stroke=RED_BD, sw=2) +
            T(160, 428, '/25 · 128 个地址', size=19, fill=RED, weight=700))
    strip = (panel(140, 486, 1640, 42, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(170, 514, '做题：逐行比对 → 列出全部匹配行 → 挑前缀最长的那一行；默认路由最后兜底',
               size=19, fill=BLUE, weight=800))
    items = [
        (0, tbl),
        (1, rule, 'left'),
        (2, chip_trie),
        (3, chip_met),
        (4, defp + hlbox(138, 44 + 3 * 54, 1082, 54, AMBER, rx=8, sw=2)),
        (5, chip_ord + bars),
        (6, strip),
    ]
    return dict(static='', items=items)


SCENES['2.10'] = s210


# --------------------------------------------------------------------------- 2.10a
def s210a():
    dst = box(140, 0, 560, 76, '目的地址 206.0.71.130', color=AMBER, size=27)
    data = [
        ('206.0.64.0/18', '0', '', '前 18 位相同（范围到 .127.255）'),
        ('206.0.68.0/22', '1', '', '前 22 位相同'),
        ('206.0.71.128/25', '2', '', '前 25 位相同，末段 128–191 含 130'),
        ('0.0.0.0/0（默认）', '3', '', '默认路由：长度 0，兜底'),
    ]
    tbl, ty = table(140, 104, ['前缀', '输出端口', '匹配？', '说明'], data, [320, 170, 180, 530], rh=52, hh=42,
                    size=19, hsize=18)
    marks = ''.join(T(140 + 320 + 170 + 90, 104 + 42 + i * 52 + 34, '✓', size=28, fill=TEAL, weight=800,
                      anchor='middle') for i in range(4))
    res = box(1400, 150, 380, 110, '接口 2', sub='/25 最长前缀', color=TEAL, size=48, ssize=19)
    arrow = arr(1344, 104 + 42 + 2 * 52 + 26, 1394, 104 + 42 + 2 * 52 + 26, TEAL, sw=4, head=13)
    c4 = chip(140, 372, '三行都匹配 → 取最长前缀 /25 → 接口 2', TEAL, TEAL_BG, size=22, h=46, pad=20)
    c5 = chip(140, 428, '默认路由（/0）也匹配，但长度 0 最短，不选', AMBER, AMBER_BG, size=21, h=44, pad=18)
    strip = (panel(140, 486, 1640, 42, rx=12, fill=RED_BG, stroke=RED_BD, shadow=False) +
             T(170, 514, '要点：不是先查到的赢，是最长的那一条赢', size=20, fill=RED, weight=800))
    items = [
        (0, dst + tbl),
        (1, hlbox(138, 104 + 42, 1202, 52, BLUE, rx=8, sw=2) + T(720, 104 + 42 + 34, '✓', size=28, fill=TEAL, weight=800, anchor='middle')),
        (2, hlbox(138, 104 + 42 + 52, 1202, 52, BLUE, rx=8, sw=2) + T(720, 104 + 42 + 52 + 34, '✓', size=28, fill=TEAL, weight=800, anchor='middle')),
        (3, hlbox(138, 104 + 42 + 104, 1202, 52, BLUE, rx=8, sw=2) + T(720, 104 + 42 + 104 + 34, '✓', size=28, fill=TEAL, weight=800, anchor='middle')),
        (4, hlbox(138, 104 + 42 + 104, 1202, 52, TEAL, rx=8, sw=3) + arrow + res + c4),
        (5, T(720, 104 + 42 + 156 + 34, '✓', size=28, fill=DIM, weight=800, anchor='middle') + c5),
        (6, strip),
    ]
    return dict(static='', items=items)


SCENES['2.10a'] = s210a


# --------------------------------------------------------------------------- 2.11
def s211():
    q = (panel(140, 0, 1640, 50, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
         T(168, 33, '题：192.168.1.0/24 借 3 位划分子网 → 求子网数，并列出各子网的网络地址 / 广播地址 / 可用范围',
           size=21, fill=BLUE, weight=800))
    steps = [
        ('① 前缀：/24 → /27（借 3 位）', ['子网数 2^3 = 8 个', '每子网 2^5 = 32 地址', '可用 30 台'], BLUE),
        ('② 块大小 = 32', ['网络号：.0 .32 .64 .96', '.128 .160 .192 .224'], TEAL),
        ('③ 广播 = 下一个网络号 − 1', ['.31 .63 .95 .127', '.159 .191 .223 .255'], AMBER),
        ('④ 可用 = 网络号 + 1 ~ 广播 − 1', ['.0 → 可用 1–30', '.224 → 可用 225–254'], PURP),
    ]
    data = []
    for i in range(8):
        base = i * 32
        data.append((str(i + 1), '192.168.1.%d' % base, '%d – %d' % (base + 1, base + 30), str(base + 31)))
    tbl, ty = table(140, 214, ['子网', '网络地址', '可用主机范围', '广播地址'], data, [120, 260, 260, 220],
                    rh=33, hh=38, size=19, hsize=17)
    errs = card(1040, 214, 740, 176, '常错点（三处）',
                ['① 网络地址、广播地址不能分给主机', '② 第一个子网的网络号是原网络号 .0，不是 .1', '③ /27 是前缀长度，不是子网数：2^3 = 8 才是'],
                color=RED, tsize=22, size=19, gap=32)
    chip8 = chip(1040, 402, '子网数 = 2^借位数 = 2^3 = 8 ｜ 可用 = 8 × 30 = 240 台', RED, RED_BG, size=19, h=42, pad=16)
    tpl = (panel(1040, 452, 740, 46, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
           T(1058, 482, '四步模板：新前缀 → 块大小 → 列网络号 → 写广播与范围', size=18, fill='#0f5e55', weight=800))
    # 逐张卡片按句出现：句子 1..4 分别对应 ①..④
    cards_list = [card(140 + i * 420, 62, 380, 138, t, ls, color=c, tsize=20, size=17, gap=30)
                  for i, (t, ls, c) in enumerate(steps)]
    items = [
        (0, q),
        (1, cards_list[0]),
        (2, cards_list[1]),
        (3, cards_list[2]),
        (4, cards_list[3]),
        (5, tbl, 'fade', 0.1),
        (6, hlbox(138, 214 + 38 + 33, 862, 33, AMBER, rx=6, sw=2) +
            hlbox(138, 214 + 38 + 7 * 33, 862, 33, AMBER, rx=6, sw=2)),
        (7, errs, 'fade', 0.1),
        (8, chip8),
        (9, tpl),
    ]
    return dict(static='', items=items)


SCENES['2.11'] = s211
