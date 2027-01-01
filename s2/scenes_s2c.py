# -*- coding: utf-8 -*-
"""s2 场景 2.12 / 2.13 / 2.13a / 2.14 / 2.15 / 2.16。"""
from kit import *

SCENES = {}


# --------------------------------------------------------------------------- 2.12
def s212():
    client = box(170, 50, 230, 78, '客户端', sub='0.0.0.0:68', color=BLUE, size=26, ssize=17)
    server = box(790, 50, 240, 78, 'DHCP 服务器', sub='0.0.0.0:67', color=PURP, size=24, ssize=17)
    steps = [
        ('① Discover：客户端广播「谁是 DHCP 服务器？」', '广播', BLUE, BLUE_BG),
        ('② Offer：服务器广播/单播，给 IP、掩码、网关、DNS、租期', '广播 / 单播', PURP, PURP_BG),
        ('③ Request：客户端广播「我选这台服务器」', '广播', BLUE, BLUE_BG),
        ('④ ACK：服务器确认，租期开始计时', '单播 / 广播', TEAL, TEAL_BG),
    ]
    cards = ''.join(card(1150, 48 + i * 84, 630, 74, t, [s], color=c, tsize=19, size=16, gap=24)
                    for i, (t, s, c, _) in enumerate(steps))
    cards = ''.join(card(1150, 48 + i * 84, 630, 76, t[0], [t[1]], color=steps[i][2], tsize=20, size=16, gap=26)
                    for i, t in enumerate([('① Discover', '客户端广播：「谁是 DHCP 服务器？」'), ('② Offer', '服务器广播 / 单播：IP、掩码、网关、DNS、租期'),
                                           ('③ Request', '客户端广播：「我选这台服务器」'), ('④ ACK', '服务器确认，租期开始计时')]))
    arrs = []
    labs = []
    for i in range(4):
        y = 168 + i * 52
        if i % 2 == 0:
            arrs.append(arr(404, y, 786, y, BLUE if i == 0 else BLUE, sw=3.5, head=12))
        else:
            arrs.append(arr(786, y, 404, y, PURP, sw=3.5, head=12))
    labs = [T(595, 156, 'DHCP Discover（广播）', size=19, fill=BLUE, weight=800, anchor='middle'),
            T(595, 208, 'DHCP Offer（广播 / 单播）', size=19, fill=PURP, weight=800, anchor='middle'),
            T(595, 260, 'DHCP Request（广播）', size=19, fill=BLUE, weight=800, anchor='middle'),
            T(595, 312, 'DHCP ACK（确认）', size=19, fill=TEAL, weight=800, anchor='middle')]
    s1 = (panel(140, 400, 960, 40, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
          T(160, 427, '第 3 步也广播：让其他发过 Offer 的服务器知道自己被拒了', size=18, fill=AMBER, weight=800))
    s2 = (panel(140, 448, 960, 40, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
          T(160, 475, 'DHCP 是应用层协议：客户端 UDP 68 · 服务器 UDP 67', size=18, fill=BLUE, weight=800))
    s3 = (panel(140, 496, 960, 40, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
          T(160, 523, '租期过半 → 续租请求；跨网段 → DHCP 中继代理', size=18, fill='#0f5e55', weight=800))
    items = [(0, client + server + card(1150, 48, 630, 76, '四步拿到 IP 配置', ['IP · 掩码 · 默认网关 · DNS · 租期'], color=BLUE, tsize=20, size=16, gap=26)),
             (1, arrs[0] + labs[0] + card(1150, 132, 630, 76, '① Discover', ['客户端广播：「谁是 DHCP 服务器？」'], color=BLUE, tsize=20, size=16, gap=26)),
             (2, arrs[1] + labs[1] + card(1150, 216, 630, 76, '② Offer', ['服务器广播 / 单播：IP、掩码、网关、DNS、租期'], color=PURP, tsize=20, size=16, gap=26)),
             (3, arrs[2] + labs[2] + card(1150, 300, 630, 76, '③ Request', ['客户端广播：「我选这台服务器」'], color=BLUE, tsize=20, size=16, gap=26)),
             (4, arrs[3] + labs[3] + card(1150, 384, 630, 76, '④ ACK', ['服务器确认，租期开始计时'], color=TEAL, tsize=20, size=16, gap=26)),
             (5, s1), (6, s2), (7, s3)]
    return dict(static='', items=items)


SCENES['2.12'] = s212


# --------------------------------------------------------------------------- 2.13
def s213():
    host = box(140, 10, 220, 100, '内网主机', sub='10.0.0.1:3345', color=BLUE, size=25, ssize=17)
    nat = box(500, 10, 260, 100, 'NAT 路由器', sub='公网口 138.76.29.7', color=AMBER, size=25, ssize=17)
    srv = box(900, 10, 260, 100, '外网服务器', sub='128.119.40.186:80', color=PURP, size=25, ssize=17)
    out1 = arr(364, 42, 496, 42, BLUE, sw=3.2, head=11)
    out2 = arr(764, 42, 896, 42, BLUE, sw=3.2, head=11)
    back2 = arr(896, 86, 764, 86, TEAL, sw=3.2, head=11)
    back1 = arr(496, 86, 364, 86, TEAL, sw=3.2, head=11)
    data = [('138.76.29.7:5001', '10.0.0.1:3345'), ('138.76.29.7:5002', '10.0.0.2:3345')]
    tbl, ty = table(140, 136, ['WAN 侧（公网 IP : 端口）', 'LAN 侧（内网 IP : 端口）'], data, [430, 430],
                    rh=50, hh=44, size=21, hsize=18)
    hl = hlbox(138, 136 + 44, 864, 50, AMBER, rx=8, sw=2.5)
    napt = card(1040, 136, 740, 144, '端口复用 NAPT',
                ['用端口号区分不同内网主机', '端口 16 位 → 一个公网地址可带 6 万多条连接'], color=TEAL,
                tsize=22, size=19, gap=32)
    c1 = chip(140, 296, '① 外出：源 10.0.0.1:3345 → 138.76.29.7:5001，同时记表', BLUE, BLUE_BG, size=20, h=46, pad=18)
    c2 = chip(140, 354, '② 回包：目的 138.76.29.7:5001 → 查表 → 10.0.0.1:3345', TEAL, TEAL_BG, size=20, h=46, pad=18)
    c3 = chip(140, 412, '争议：破坏端到端透明，P2P 要打洞；但缓解了 IPv4 枯竭', RED, RED_BG, size=20, h=46, pad=18)
    strip = (panel(140, 476, 1640, 46, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(166, 506, '考点：查表 → 改源 / 改目的 → 端口复用的理由 ｜ 外网只看得到 NAT 路由器的公网地址',
               size=20, fill=BLUE, weight=800))
    items = [
        (0, host + nat + srv),
        (1, out1 + out2 + tbl),
        (2, hl + c1),
        (3, back1 + back2 + c2),
        (4, napt, 'left'),
        (5, c3),
        (6, strip),
    ]
    return dict(static='', items=items)


SCENES['2.13'] = s213


# --------------------------------------------------------------------------- 2.13a
def s213a():
    out_a = box(140, 20, 640, 92, '10.0.0.1:3345 → 128.119.40.186:80', sub='内网主机发出（改前）', color=BLUE, size=23, ssize=16)
    out_arrow = arr(796, 52, 876, 52, GRAY, sw=4, head=12)
    out_b = box(890, 20, 700, 92, '138.76.29.7:5001 → 128.119.40.186:80', sub='NAT 改后（源 IP 与源端口都换）', color=AMBER, size=23, ssize=16)
    tbl, ty = table(890, 130, ['WAN 侧', 'LAN 侧'], [('138.76.29.7:5001', '10.0.0.1:3345')], [320, 320],
                    rh=46, hh=38, size=19, hsize=17)
    tbl = hlbox(888, 130 + 38, 644, 46, AMBER, rx=8, sw=2) + tbl
    in_a = box(890, 262, 700, 92, '128.119.40.186:80 → 138.76.29.7:5001', sub='外网服务器回包（改前）', color=PURP, size=23, ssize=16)
    in_arrow = arr(876, 296, 796, 296, GRAY, sw=4, head=12)
    in_b = box(140, 262, 640, 92, '128.119.40.186:80 → 10.0.0.1:3345', sub='查表命中 → 改回 → 交给内网主机（改后）', color=TEAL, size=23, ssize=16)
    s1 = (panel(140, 384, 1640, 48, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
          T(166, 415, '外网服务器的 IP 和端口一直没变；变的只有内网这一侧的主机和端口', size=21, fill='#0f5e55', weight=800))
    s2 = (panel(140, 446, 1640, 48, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
          T(166, 477, '答：外出改源 → 138.76.29.7:5001；回包改目的 → 10.0.0.1:3345；NAT 表 5001 ↔ 3345',
            size=21, fill=BLUE, weight=800))
    lab1 = T(836, 40, '① 改源', size=17, fill=AMBER, weight=800, anchor='middle')
    lab2 = T(836, 284, '② 改目的', size=17, fill=TEAL, weight=800, anchor='middle')
    items = [
        (0, out_a),
        (1, lab1 + out_arrow + out_b, 'fade', 0.15),
        (2, tbl),
        (3, in_a),
        (4, lab2 + in_arrow + in_b, 'fade', 0.15),
        (5, s1 + s2),
    ]
    return dict(static='', items=items)


SCENES['2.13a'] = s213a


# --------------------------------------------------------------------------- 2.14
def s214():
    v4 = card(140, 0, 520, 158, 'IPv4 首部',
              ['地址 32 位', '20 字节、12 个字段（含选项）', '有首部校验和', '路由器可分片'], color=GRAY,
              tsize=22, size=18, gap=28)
    v6 = card(700, 0, 520, 158, 'IPv6 首部',
              ['地址 128 位', '固定 40 字节、8 个字段', '无校验和、无选项（扩展首部）', '路由器不分片，只在源端分片'],
              color=TEAL, tsize=22, size=18, gap=28)
    dual = card(1260, 0, 520, 158, '过渡：双栈（dual stack）', ['一台主机同时跑 IPv4 与 IPv6 两套协议栈', '看目的地址决定用哪一套'],
                color=PURP, tsize=22, size=18, gap=36)
    A = box(140, 230, 180, 74, 'IPv6 主机', color=TEAL, size=23)
    R1 = box(400, 230, 210, 74, '隧道路由器', color=AMBER, size=23)
    R2 = box(1310, 230, 210, 74, '隧道路由器', color=AMBER, size=23)
    B = box(1590, 230, 180, 74, 'IPv6 主机', color=TEAL, size=23)
    cloud = (R(680, 196, 560, 142, rx=71, fill=BLUE_BG, stroke=BLUE_BD, sw=2.5) +
             T(960, 222, 'IPv4 网络', size=20, fill=BLUE, weight=800, anchor='middle'))
    a1 = arr(324, 267, 396, 267, TEAL, sw=3.2, head=11)
    a2 = arr(614, 267, 676, 267, TEAL, sw=3.2, head=11)
    a3 = arr(1244, 267, 1306, 267, TEAL, sw=3.2, head=11)
    a4 = arr(1524, 267, 1586, 267, TEAL, sw=3.2, head=11)
    inner = (R(760, 240, 400, 76, rx=12, fill=AMBER_BG, stroke=AMBER_BD, sw=2.5) +
             T(960, 268, 'IPv4 首部：协议号 = 41', size=19, fill=AMBER, weight=800, anchor='middle') +
             R(840, 280, 300, 30, rx=8, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
             T(990, 301, 'IPv6 数据报（整包）', size=17, fill='#0f5e55', weight=800, anchor='middle'))
    lab = T(960, 366, '隧道：把整个 IPv6 数据报当成 IPv4 的载荷，穿过 IPv4 网络', size=20, fill=MUT, weight=700, anchor='middle')
    s1 = (panel(140, 388, 1640, 44, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
          T(166, 417, '简化：无校验和 · 无选项（改扩展首部）· 路由器不分片（只能在源端分片）', size=20, fill='#0f5e55', weight=800))
    s2 = (panel(140, 440, 1640, 44, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
          T(166, 469, '首部更短 → 转发更快；中间路由器不再校验首部', size=20, fill=BLUE, weight=800))
    s3 = (panel(140, 492, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
          T(166, 521, '隧道 = 把一种协议当作另一种协议的载荷 → 广义转发思想的例子', size=20, fill=PURP, weight=800))
    items = [
        (0, v4 + v6),
        (1, s1),
        (2, s2),
        (3, dual, 'left'),
        (4, A + R1 + R2 + B + cloud + a1 + a2 + a3 + a4),
        (5, inner + lab),
        (6, s3),
    ]
    return dict(static='', items=items)


SCENES['2.14'] = s214


# --------------------------------------------------------------------------- 2.15
def s215():
    cmp_a = box(140, 0, 800, 92, '传统：基于目的转发', sub='只看目的 IP：前缀 → 输出端口', color=GRAY, size=27, ssize=18)
    cmp_b = box(1000, 0, 800, 92, '广义转发：匹配 + 动作', sub='按任意字段匹配，再执行动作', color=BLUE, size=28, ssize=18)
    data = [('入端口 1 · 目的 MAC …', '1240 包', '转发到端口 3'),
            ('目的 IP 10.1.2.3', '88 包', '改源 MAC → 端口 2'),
            ('TCP 目的端口 80', '512 包', '送控制器')]
    tbl, ty = table(140, 156, ['匹配字段', '计数器', '动作'], data, [440, 190, 420], rh=44, hh=38, size=19, hsize=18)
    tl = chip(140, 108, '基于流的转发：流表每行 = 匹配字段 + 计数器 + 动作', BLUE, BLUE_BG, size=20, h=40, pad=16)
    c2 = chip(140, 344, '匹配字段（L1–L4）：入端口 / 源目的 MAC / 源目的 IP / TCP 端口', GRAY, GRAY_BG, size=19, h=42, pad=16)
    c3a = chip(140, 396, '计数器：包数、字节数', PURP, PURP_BG, size=19, h=42, pad=16)
    c3b = chip(470, 396, '动作：转发 / 丢弃 / 改字段 / 送控制器', PURP, PURP_BG, size=19, h=42, pad=16)
    sdn_lab = T(1230, 146, 'SDN 控制平面：逻辑集中', size=19, fill=TEAL, weight=800)
    sdn = (box(1230, 156, 550, 54, '应用层：路由 / 防火墙 / 负载均衡', color=PURP, size=20) +
           box(1230, 220, 550, 54, '控制层：SDN 控制器（网络操作系统）', color=TEAL, size=20) +
           box(1230, 284, 550, 54, '数据层：交换机（流表＝匹配 + 动作）', color=BLUE, size=20))
    strip = (panel(140, 450, 1640, 42, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
             T(166, 478, '南向接口：控制器 → 交换机，下发流表 ｜ 北向接口：应用层 → 控制器，编程调用',
               size=20, fill='#0f5e55', weight=800))
    c6 = chip(140, 500, '4.4.3 的具体 OpenFlow 例子只做了解', GRAY, GRAY_BG, size=19, h=40, pad=16)
    c7 = chip(660, 500, '一句话：传统按目的转发 → 广义按「匹配 + 动作」', BLUE, BLUE_BG, size=19, h=40, pad=16)
    items = [
        (0, cmp_a + cmp_b),
        (1, tl + tbl),
        (2, c2),
        (3, c3a + c3b),
        (4, sdn_lab + sdn),
        (5, strip),
        (6, c6),
        (7, c7),
    ]
    return dict(static='', items=items)


SCENES['2.15'] = s215


# --------------------------------------------------------------------------- 2.16
def s216():
    heads = ['易混点 ① 转发 ≠ 路由', '易混点 ② 虚电路 ≠ 电路交换', '易混点 ③ 片偏移 / MF / 总长度',
             '易混点 ④ 地址别乱用', '易混点 ⑤ NAT 是工程手段', '易混点 ⑥ IPv6 的两个「没有」',
             '易混点 ⑦ 最长前缀匹配']
    lines = ['转发：本地查表（纳秒）｜ 路由：全局计算（秒级）',
             '仍是分组交换、仍要排队；路径与资源在建立时定死',
             '片偏移单位 8 字节；MF = 1 后面还有；总长度 = 首部 + 数据',
             '网络地址、广播地址不能分配；/n 是前缀长度，不是子网数',
             '破坏端到端透明、P2P 要打洞；是缓解 IPv4 短缺的工程手段，不是协议',
             '无校验和；路由器不分片（只能在源端分片）',
             '不是先查到的赢，是最长的赢；队列满即丢包']
    cols = [BLUE, PURP, AMBER, RED, TEAL, TEAL, BLUE]
    title = (panel(140, 0, 1640, 44, rx=12, fill=GRAY_BG, stroke=GRAY_BD, shadow=False) +
             T(168, 29, '第 4 章 · 易混点清单（考前直接翻这一页）', size=21, fill='#475569', weight=800))
    items = [(0, title)]
    pos = [(140, 56), (140, 160), (140, 264), (140, 368), (960, 56), (960, 160), (960, 264)]
    for i, ((x, y), h, l, c) in enumerate(zip(pos, heads, lines, cols)):
        items.append((i + 1, card(x, y, 800, 94, h, [l], color=c, tsize=21, size=18, gap=30), 'left', 0.1))
    return dict(static='', items=items)


SCENES['2.16'] = s216
