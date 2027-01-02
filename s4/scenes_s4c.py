# -*- coding: utf-8 -*-
"""s4 场景 4.9 / 4.9a / 4.10 / 4.11 / 4.12。"""
from kit import *
from scenes_s4a import node, edge, elab, grid_head, grid_row

SCENES = {}


def fblk(x, y, w, h, name, size_txt, color, fill):
    bg, bd = tone(color)
    return (R(x, y, w, h, rx=10, fill=fill, stroke=bd, sw=2) +
            T(x + w / 2, y + 21, name, size=14, fill=color, weight=800, anchor='middle') +
            T(x + w / 2, y + 41, size_txt, size=13, fill=MUT, weight=700, anchor='middle', mono=True))


# --------------------------------------------------------------------------- 4.9
def s49():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '以太网 Ethernet：无连接 ｜ 不可靠（不发 ACK/NAK，错帧丢弃）｜ MAC = 非时隙 CSMA/CD + 二进制指数回退',
             size=18, fill=PURP, weight=800))

    # 帧格式
    fp = panel(140, 56, 1640, 150)
    fp += T(164, 86, '以太网帧格式（从左到右发送）', size=17, fill=INK, weight=800)
    f_a = (fblk(164, 100, 130, 48, '前导码', '8B', GRAY, GRAY_BG) +
           fblk(294, 100, 150, 48, '目的 MAC', '6B', BLUE, BLUE_BG) +
           fblk(444, 100, 150, 48, '源 MAC', '6B', BLUE, BLUE_BG) +
           fblk(594, 100, 96, 48, '类型', '2B', TEAL, TEAL_BG))
    f_b = (fblk(690, 100, 310, 48, '数据', '46 ~ 1500B', AMBER, AMBER_BG) +
           fblk(1000, 100, 110, 48, 'CRC', '4B', RED, RED_BG))
    f_note = T(164, 178, '前导码 = 7B 10101010 + 1B 10101011（时钟同步）｜ type 多为 IP ｜ 数据出错帧由 CRC 查出后直接丢弃',
               size=15, fill=MUT, weight=700)
    c_conn = chip(1150, 74, '无连接：网卡之间不握手', GRAY, GRAY_BG, size=14, h=30, pad=11)
    c_unrel = chip(1150, 108, '不可靠：不发 ACK/NAK，错帧直接丢', RED, RED_BG, size=14, h=30, pad=11)
    c_type = chip(1150, 142, 'type → 上层协议（多为 IP）', TEAL, TEAL_BG, size=14, h=30, pad=11)
    c_tcp = chip(1150, 176, '丢了交给上层：TCP 重传', BLUE, BLUE_BG, size=14, h=30, pad=11)

    # 交换机 + 交换表
    sw = panel(140, 212, 810, 196)
    sw += T(164, 240, '交换机（链路层设备）', size=17, fill=INK, weight=800)
    for i, nm in enumerate(['A', 'B', 'C']):
        sw += box(170, 252 + i * 46, 90, 36, nm, color=BLUE, fill=BLUE_BG, size=16, tcol=BLUE)
        sw += hline(260, 270 + i * 46, 380, 270 + i * 46, GRAY_BD, 2, dash='5 4')
        sw += T(312, 262 + i * 46, '端口 %d' % (i + 1), size=12, fill=MUT, weight=700, anchor='middle')
    sw += R(380, 248, 170, 136, rx=14, fill=BLUE_BG, stroke=BLUE_BD, sw=2)
    sw += T(465, 312, '交换机', size=19, fill=BLUE, weight=800, anchor='middle')
    sw += T(465, 336, '第 2 层 · 看 MAC', size=13, fill=MUT, weight=700, anchor='middle')
    tb, _ = table(590, 262, ['MAC 地址', '端口'], [['A 的 MAC', '1'], ['B 的 MAC', '2']],
                  [200, 80], rh=32, hh=32, size=14, hsize=14)
    sw += T(590, 256, '交换表（自学习得来）', size=14, fill=MUT, weight=700)
    sw += tb
    sw += T(590, 388, '不用配置：从到达帧的源 MAC 自动学', size=13, fill=MUT, weight=600)

    # 三步
    st = panel(970, 212, 800, 196)
    st += T(994, 244, '交换机收到一帧时的三步', size=18, fill=INK, weight=800)
    s1 = T(994, 280, '① 自学习：记下（源 MAC → 入端口）', size=16, fill=BLUE, weight=800)
    s2 = T(994, 312, '② 查表：用 目的 MAC 查交换表', size=16, fill=TEAL, weight=800)
    s3 = (T(994, 344, '③ 结果：查到且在入端口 → 丢弃（过滤 filtering）', size=15, fill=AMBER, weight=800) +
          T(994, 370, '              查到在别的端口 → 从该端口转发', size=15, fill=AMBER, weight=800) +
          T(994, 396, '              查不到 → 洪泛（除入端口外所有端口）', size=15, fill=AMBER, weight=800))

    bar1 = (panel(140, 418, 1640, 40, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(164, 444, '即插即用、对主机透明 ｜ 每条链路是独立碰撞域，可全双工并行',
              size=18, fill='#0f5e55', weight=800))
    bar2 = (panel(140, 462, 1640, 40, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(164, 488, '交换机（第 2 层，看 MAC）vs 路由器（第 3 层，看 IP、重封装帧头）—— 都是存储转发、都维护表',
              size=17, fill=AMBER, weight=800))
    c_mac = chip(1760, 240, 'MAC 协议：非时隙 CSMA/CD + 二进制回退', PURP, PURP_BG, size=14, h=30, pad=11, anchor='end')

    items = [
        (0, top + fp + T(164, 86, '以太网帧格式（从左到右发送）', size=17, fill=INK, weight=800)),
        (1, f_a),
        (2, f_b + f_note),
        (3, c_conn + c_unrel),
        (4, c_tcp),
        (5, c_type + c_mac),
        (6, sw),
        (7, s1),
        (8, s2),
        (9, s3),
        (10, bar1),
        (11, bar2),
    ]
    return dict(static='', items=items)


SCENES['4.9'] = s49


# --------------------------------------------------------------------------- 4.9a
def s49a():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '例：一台交换机 3 个端口，分别接 A / B / C —— 刚开机，交换表是空的',
             size=19, fill=PURP, weight=800))

    g = panel(140, 56, 760, 330)
    for i, nm in enumerate(['A', 'B', 'C']):
        g += box(170, 92 + i * 98, 110, 44, nm, color=BLUE, fill=BLUE_BG, size=18, tcol=BLUE)
    g += R(420, 84, 150, 262, rx=14, fill=BLUE_BG, stroke=BLUE_BD, sw=2)
    g += T(495, 224, '交换机', size=19, fill=BLUE, weight=800, anchor='middle')
    for i in range(3):
        yy = 114 + i * 98
        g += hline(280, yy, 420, yy, GRAY_BD, 2, dash='5 4')

    a_in = arr(292, 102, 414, 102, BLUE, 3)
    a_flood = arr(414, 226, 292, 226, RED, 3) + arr(414, 322, 292, 322, RED, 3)
    a_in_b = arr(292, 202, 414, 202, TEAL, 3)
    a_uni = arr(414, 126, 292, 126, TEAL, 3)

    # 交换表
    tx = 920
    hd = grid_head(tx, 104, ['MAC 地址', '端口', '学自哪一帧'], [230, 100, 430], hh=38, size=15)
    row_e = grid_row(tx, 142, ['（空）', '—', '刚开机，什么都不学'], [230, 100, 430], rh=40, size=15)
    row_a = grid_row(tx, 142, ['A 的 MAC', '1', '帧 1：A → B'], [230, 100, 430], rh=40, size=15, hl=True)
    row_b = grid_row(tx, 182, ['B 的 MAC', '2', '帧 2：B → A'], [230, 100, 430], rh=40, size=15, hl=True)
    hd2 = grid_head(tx, 104, ['MAC 地址', '端口', '学自哪一帧'], [230, 100, 430], hh=38, size=15)

    cur1 = (R(tx, 240, 800, 56, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=2) +
            T(tx + 16, 264, '第 1 帧：A → B，从端口 1 进来', size=15, fill=BLUE, weight=800) +
            T(tx + 16, 286, '先学源：A 在端口 1；再查目的 B：表中没有 → 洪泛到端口 2、3', size=14, fill='#334155', weight=600))
    cur2 = (R(tx, 302, 800, 56, rx=10, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
            T(tx + 16, 326, '第 2 帧：B → A，从端口 2 进来', size=15, fill=TEAL, weight=800) +
            T(tx + 16, 348, '学源：B 在端口 2；查目的 A：表中有、在端口 1 → 只从端口 1 转发', size=14, fill='#334155', weight=600))
    c_key = chip(tx, 372, '学的是源 MAC，查的是目的 MAC', PURP, PURP_BG, size=15, h=32, pad=12)
    c_more = chip(tx, 412, '以后发给 A / B 单播直达；发给没见过的 D 仍要洪泛', GRAY, GRAY_BG, size=14, h=30, pad=11)

    bar1 = (panel(140, 404, 1640, 42, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(164, 431, '学源、查目的 ｜ 查不到 → 洪泛 ｜ 查到同口 → 丢弃 ｜ 查到别口 → 转发',
              size=18, fill='#0f5e55', weight=800))
    bar2 = (panel(140, 456, 1640, 42, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
            T(164, 483, '表项有老化时间：过期删除 → 主机换了位置，交换机也能自己适应',
              size=18, fill=AMBER, weight=800))

    items = [
        (0, top + g + hd),
        (1, a_in + row_a + cur1),
        (2, a_flood),
        (3, a_in_b + row_b + cur2),
        (4, a_uni),
        (5, c_key),
        (6, c_more),
        (7, bar1 + bar2),
    ]
    return dict(static='', items=items)


SCENES['4.9a'] = s49a


# --------------------------------------------------------------------------- 4.10
def s410():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '本页三项均为「只做了解」：VLAN（802.1Q）｜ MPLS 标签交换 ｜ 数据中心网络',
             size=19, fill=PURP, weight=800))

    # ---- VLAN
    c1 = panel(140, 56, 520, 396)
    c1 += T(164, 92, '① VLAN（802.1Q）', size=21, fill=PURP, weight=800)
    c1 += R(164, 106, 472, 112, rx=14, fill=WHITE, stroke=GRAY_BD, sw=2)
    for i in range(4):
        c1 += R(258 + i * 60, 122, 48, 32, rx=8, fill=BLUE_BG, stroke=BLUE_BD, sw=2)
        c1 += T(282 + i * 60, 143, str(i + 1), size=15, fill=BLUE, weight=800, anchor='middle')
        c1 += R(258 + i * 60, 168, 48, 32, rx=8, fill=TEAL_BG, stroke=TEAL_BD, sw=2)
        c1 += T(282 + i * 60, 189, str(i + 5), size=15, fill=TEAL, weight=800, anchor='middle')
    c1 += T(176, 143, 'VLAN 1', size=14, fill=BLUE, weight=800)
    c1 += T(176, 189, 'VLAN 2', size=14, fill=TEAL, weight=800)
    c1 += T(164, 244, '按端口把一台物理交换机划成多个虚拟局域网', size=15, fill='#334155', weight=700)
    c1 += T(164, 270, '每个 VLAN 是一个独立的广播域', size=15, fill='#334155', weight=700)
    c1b = T(164, 300, '不同 VLAN 之间要通信 → 必须经过路由器', size=15, fill=RED, weight=800)

    # 802.1Q 标签
    c1c = R(164, 326, 472, 48, rx=10, fill=PURP_BG, stroke=PURP_BD, sw=2)
    c1c += T(164 + 55, 346, 'TPI', size=13, fill=PURP, weight=800, anchor='middle')
    c1c += T(164 + 55, 366, '81-00', size=13, fill=PURP, weight=800, anchor='middle', mono=True)
    c1c += hline(274, 326, 274, 374, PURP_BD, 2)
    c1c += T(274 + 44, 346, '优先级', size=13, fill=PURP, weight=800, anchor='middle')
    c1c += T(274 + 44, 366, '3 位', size=13, fill=MUT, weight=700, anchor='middle')
    c1c += hline(362, 326, 362, 374, PURP_BD, 2)
    c1c += T(362 + 22, 346, 'CFI', size=12, fill=PURP, weight=800, anchor='middle')
    c1c += T(362 + 22, 366, '1 位', size=12, fill=MUT, weight=700, anchor='middle')
    c1c += hline(406, 326, 406, 374, PURP_BD, 2)
    c1c += T(406 + 113, 346, 'VLAN ID', size=13, fill=PURP, weight=800, anchor='middle')
    c1c += T(406 + 113, 366, '12 位（1~4095）', size=13, fill=MUT, weight=700, anchor='middle')
    c1c += T(164, 392, '跨交换机用 trunk 链路，帧里插 4 字节 802.1Q 标签', size=14, fill='#334155', weight=700)
    c1c += T(164, 414, '插了标签 → 必须重新计算 CRC', size=14, fill=RED, weight=700)
    c1c += chip(164, 420, 'VLAN：二层的广播域隔离', PURP, PURP_BG, size=14, h=28, pad=11)

    # ---- MPLS
    c2 = panel(700, 56, 520, 396)
    c2 += T(724, 92, '② MPLS 标签交换', size=21, fill=BLUE, weight=800)
    c2 += R(724, 108, 472, 46, rx=10, fill=BLUE_BG, stroke=BLUE_BD, sw=2)
    c2 += T(724 + 105, 128, '标签 Label', size=14, fill=BLUE, weight=800, anchor='middle')
    c2 += T(724 + 105, 148, '20 位', size=13, fill=MUT, weight=700, anchor='middle')
    c2 += hline(934, 108, 934, 154, BLUE_BD, 2)
    c2 += T(934 + 33, 128, 'Exp', size=13, fill=BLUE, weight=800, anchor='middle')
    c2 += T(934 + 33, 148, '3 位', size=12, fill=MUT, weight=700, anchor='middle')
    c2 += hline(1000, 108, 1000, 154, BLUE_BD, 2)
    c2 += T(1000 + 22, 128, 'S', size=13, fill=BLUE, weight=800, anchor='middle')
    c2 += T(1000 + 22, 148, '1 位', size=12, fill=MUT, weight=700, anchor='middle')
    c2 += hline(1044, 108, 1044, 154, BLUE_BD, 2)
    c2 += T(1044 + 76, 128, 'TTL', size=13, fill=BLUE, weight=800, anchor='middle')
    c2 += T(1044 + 76, 148, '8 位', size=12, fill=MUT, weight=700, anchor='middle')

    c2 += T(724, 192, 'MPLS 帧：在 IP 首部之前插入 4 字节标签', size=15, fill='#334155', weight=700)
    c2 += R(724, 206, 472, 44, rx=10, fill=WHITE, stroke=GRAY_BD, sw=2)
    c2 += R(724, 206, 130, 44, rx=10, fill=PURP_BG, stroke=PURP_BD, sw=2)
    c2 += T(789, 234, 'MPLS 标签', size=14, fill=PURP, weight=800, anchor='middle')
    c2 += R(860, 212, 130, 32, rx=8, fill=BLUE_BG, stroke=BLUE_BD, sw=2)
    c2 += T(925, 234, 'IP 首部', size=14, fill=BLUE, weight=800, anchor='middle')
    c2 += T(1070, 234, 'IP 数据 …', size=14, fill=INK, weight=700, anchor='middle')

    c2b = T(724, 286, '· LSR 只看标签转发（标签交换），不再做最长前缀匹配', size=14, fill='#334155', weight=700)
    c2b += T(724, 312, '· 支持流量工程（按源 / 目的选路）与快速重路由', size=14, fill='#334155', weight=700)
    c2b += T(724, 338, '· 靠 RSVP-TE 信令 + 扩展 OSPF / IS-IS 建立标签路径', size=14, fill='#334155', weight=700)
    c2b += T(724, 370, '· 借鉴虚电路思想，但 IP 地址仍保留 →', size=14, fill=PURP, weight=800)
    c2b += T(724, 394, '   不是真虚电路（数据报仍在）', size=14, fill=PURP, weight=800)
    c2b += chip(724, 414, 'MPLS：标签交换 + 流量工程', BLUE, BLUE_BG, size=14, h=28, pad=11)

    # ---- 数据中心
    c3 = panel(1260, 56, 520, 396)
    c3 += T(1284, 92, '③ 数据中心网络', size=21, fill=TEAL, weight=800)
    layers = ['机架：20~40 台刀片', 'TOR 接入交换机', 'Tier-2 汇聚', 'Tier-1 核心', '边界路由器']
    for i, nm in enumerate(layers):
        yy = 108 + i * 40
        c3 += box(1330, yy, 380, 32, nm, color=TEAL, fill=(TEAL_BG if i in (1, 3) else WHITE), size=14, tcol=TEAL)
        if i < 4:
            c3 += hline(1520, yy + 32, 1520, yy + 40, TEAL_BD, 2)
    c3b = T(1284, 336, '数万台主机分层：每层都靠多条路径做冗余', size=14, fill='#334155', weight=700)
    c3b += T(1284, 360, '现代做法：leaf-spine 两层全互联', size=14, fill='#334155', weight=700)
    c3b += T(1284, 386, '负载均衡器做应用层路由', size=14, fill='#334155', weight=700)
    c3b += T(1284, 410, 'SDN / ECN / DCTCP 是常见创新', size=14, fill='#334155', weight=700)
    c3b += chip(1284, 418, '数据中心：了解即可', TEAL, TEAL_BG, size=14, h=28, pad=11)

    bar = (panel(140, 464, 1640, 40, rx=12, fill=GRAY_BG, stroke=GRAY_BD, shadow=False) +
           T(164, 490, '三项都只做了解：知道「是什么、为什么」即可（VLAN 与子网的区别、MPLS 与 IP 转发的区别常作选择题）',
             size=17, fill='#334155', weight=700))

    items = [
        (0, top),
        (1, c1),
        (2, c1b),
        (3, c1c),
        (4, c2),
        (5, c2b),
        (6, c3),
        (7, c3b),
        (8, bar),
    ]
    return dict(static='', items=items)


SCENES['4.10'] = s410


# --------------------------------------------------------------------------- 4.11
def s411():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '一台刚开机、没有 IP 的笔记本要访问网页 —— 把第 6 章与前面各章串成一条链',
             size=19, fill=PURP, weight=800))

    steps = [
        ('①', 'DHCP', ['拿自己的 IP、网关、', 'DNS 服务器、子网掩码'], BLUE),
        ('②', 'ARP', ['广播请求 → 应答', '拿到默认网关的 MAC'], AMBER),
        ('③', 'DNS', ['域名 → IP（UDP 查询）', '经路由器送到 DNS 服务器'], TEAL),
        ('④', 'TCP', ['向服务器 80 端口发 SYN', '三次握手建立连接'], PURP),
        ('⑤', 'HTTP', ['发 GET 请求', '服务器响应 → 拿到网页'], BLUE),
    ]
    sboxes = ''
    for i, (no, nm, lines, col) in enumerate(steps):
        bx = 140 + i * 312
        bg, bd = tone(col)
        sboxes += R(bx, 56, 292, 130, rx=16, fill=WHITE, stroke=bd, sw=2)
        sboxes += badge(bx + 34, 84, no, col, bg, 17, 15)
        sboxes += T(bx + 58, 92, nm, size=24, fill=col, weight=800)
        sboxes += T(bx + 20, 130, lines[0], size=14, fill='#334155', weight=700)
        sboxes += T(bx + 20, 156, lines[1], size=14, fill=MUT, weight=600)
        if i < 4:
            sboxes += arr(bx + 294, 120, bx + 308, 120, GRAY_BD, 3, 9)

    c_seq = chip(140, 198, '顺序要点：ARP 在 DNS 之前 —— 发 DNS 帧前必须先知道第一跳网关的 MAC',
                 RED, RED_BG, size=16, h=34, pad=14)

    # 分工 chips
    duty = [('DHCP：UDP + 广播', BLUE), ('DNS：UDP', TEAL), ('TCP：可靠交付', PURP),
            ('HTTP：内容', BLUE), ('IP：端到端寻址', AMBER)]
    duty_svg = ''
    xx = 140
    for txt, col in duty:
        bg, bd = tone(col)
        duty_svg += chip(xx, 240, txt, col, bg, size=15, h=32, pad=12)
        xx += int(tw(txt, 15)) + 24 + 14

    # 链路拓扑
    tp = panel(140, 284, 1640, 150)
    tp += T(170, 312, 'IP 端到端：笔记本 → 服务器（源 / 目的 IP 不变）', size=15, fill=PURP, weight=800)
    tp += hline(170, 322, 1746, 322, PURP, 2, dash='8 6')
    hosts = [('笔记本', 170, BLUE, BLUE_BG), ('交换机', 520, TEAL, TEAL_BG), ('路由器', 790, TEAL, TEAL_BG),
             ('服务器', 1470, BLUE, BLUE_BG)]
    for nm, hx, col, bg in hosts:
        tp += box(hx, 340, 260 if nm == '笔记本' or nm == '服务器' else 190, 52, nm, color=col, fill=bg, size=18, tcol=col)
    tp += hline(430, 366, 520, 366, GRAY, 3)
    tp += hline(710, 366, 790, 366, GRAY, 3)
    tp += hline(980, 366, 1470, 366, GRAY, 2, dash='8 8')
    tp += T(1225, 356, '… 可能还有多台路由器', size=13, fill=MUT, weight=700, anchor='middle')
    tp += T(170, 418, '链路层每一跳：用 MAC + ARP 把帧送到下一跳（源 / 目的 MAC 每跳改写）', size=15, fill=TEAL, weight=800)

    bar1 = (panel(140, 444, 1640, 42, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(164, 471, '一次点击，五层协议全部用上 —— 学到这里，整本书串成一条线',
              size=18, fill='#0f5e55', weight=800))
    bar2 = (panel(140, 490, 1640, 42, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
            T(164, 517, '顺序再背一遍：DHCP → ARP → DNS → TCP 握手 → HTTP',
              size=18, fill=PURP, weight=800))

    items = [
        (0, top),
        (1, sboxes[:len(sboxes)] and ''),  # placeholder
    ]
    # 逐句：①…⑤ 各自出现
    boxes_one = []
    for i, (no, nm, lines, col) in enumerate(steps):
        bx = 140 + i * 312
        bg, bd = tone(col)
        one = (R(bx, 56, 292, 130, rx=16, fill=WHITE, stroke=bd, sw=2) +
               badge(bx + 34, 84, no, col, bg, 17, 15) +
               T(bx + 58, 92, nm, size=24, fill=col, weight=800) +
               T(bx + 20, 130, lines[0], size=14, fill='#334155', weight=700) +
               T(bx + 20, 156, lines[1], size=14, fill=MUT, weight=600))
        boxes_one.append(one)

    items = [
        (0, top),
        (1, boxes_one[0]),
        (2, boxes_one[1]),
        (3, boxes_one[2]),
        (4, c_seq),
        (5, boxes_one[3]),
        (6, boxes_one[4]),
        (7, duty_svg),
        (8, tp),
        (9, bar1),
        (10, bar2),
    ]
    return dict(static='', items=items)


SCENES['4.11'] = s411


# --------------------------------------------------------------------------- 4.12
def s412():
    top = (panel(140, 0, 1640, 38, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 26, '第 6 章易混点（7 条）：考试最爱在这里设陷阱', size=18, fill=PURP, weight=800))

    cards = [
        (140, 48, BLUE, 'MAC 地址 vs IP 地址',
         ['MAC：48 位 · 扁平 · 烧在网卡 · 可移植 · 逐跳变',
          'IP：32 位 · 层次化 · 随子网变 · 端到端不变']),
        (140, 158, TEAL, 'ARP vs DNS',
         ['ARP：IP → MAC，限同一子网，广播查询、单播应答',
          'DNS：域名 → IP，跨全球层次查询']),
        (140, 268, AMBER, '奇偶 / 校验和 / CRC',
         ['三者都只检错；二维奇偶可纠 1 位错',
          'CRC 不纠错，也不能保证 100% 不漏检']),
        (140, 378, PURP, '时隙 ALOHA vs 纯 ALOHA',
         ['时隙 ALOHA 1/e ≈ 0.37（需同步）；纯 ALOHA 1/(2e) ≈ 0.18',
          '效率 37% 已是最好情况，不是总能达到']),
        (960, 48, BLUE, 'CSMA vs CSMA/CD',
         ['CSMA：先听后发；CSMA/CD：再多一个边发边听、撞了立刻停',
          '无线不能 CD（发时收不到）→ WiFi 用 CSMA/CA']),
        (960, 158, GRAY, '自学习「学的是谁」',
         ['学源 MAC（记入端口），查目的 MAC（决定去向）',
          '查不到 → 洪泛，不是丢弃；查到同口 → 丢弃（过滤）']),
        (960, 268, PURP, 'VLAN vs 子网',
         ['VLAN：二层广播域隔离（802.1Q 标签，插标签重算 CRC）',
          '子网：三层 IP 编址划分；VLAN 间通信必须过路由']),
    ]
    csvg = [card(x, y, 800, 100, title, lines, color=col, tsize=19, size=15, gap=27) for x, y, col, title, lines in cards]

    summ = (panel(140, 490, 1640, 44, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(164, 518, '一句话：CRC 保帧不出错 ｜ MAC + ARP 找到下一跳 ｜ 多路访问解决争用 ｜ 交换机把冲突域切开',
              size=18, fill='#0f5e55', weight=800))

    items = [
        (0, top),
        (1, csvg[0]),
        (2, csvg[1]),
        (3, csvg[2]),
        (4, csvg[3] + csvg[4]),
        (5, csvg[5]),
        (6, csvg[6]),
        (7, summ),
    ]
    return dict(static='', items=items)


SCENES['4.12'] = s412
