# -*- coding: utf-8 -*-
"""s3 场景 3.8 / 3.9 / 3.10 / 3.11。"""
from kit import *
from scenes_s3a import node, edge, elab, grid_head, grid_row

SCENES = {}


# --------------------------------------------------------------------------- 3.8
def s38():
    top = (panel(140, 0, 1640, 44, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
           T(164, 29, 'SDN（software-defined networking）：把控制平面整体搬到远端控制器 —— 本节只做了解',
             size=19, fill='#0f5e55', weight=800))

    app_p = (panel(140, 50, 760, 92, rx=16, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(160, 78, '应用层 Application layer', size=18, fill=BLUE, weight=800))
    app_c = (chip(170, 92, '路由', BLUE, WHITE, size=16, h=34, pad=12) +
             chip(240, 92, '流量工程', BLUE, WHITE, size=16, h=34, pad=12) +
             chip(348, 92, '访问控制', BLUE, WHITE, size=16, h=34, pad=12) +
             chip(456, 92, '负载均衡', BLUE, WHITE, size=16, h=34, pad=12))
    api_n = T(162, 160, '▲ 北向 API（控制应用 ↔ 控制器）', size=15, fill=PURP, weight=700)

    ctrl_p = (panel(140, 172, 760, 100, rx=16, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
              T(160, 200, '控制层 Control layer', size=18, fill=PURP, weight=800))
    ctrl_c = (box(300, 208, 420, 50, 'SDN 控制器（网络操作系统）', color=PURP, size=19, fill=WHITE))
    api_s = T(162, 292, '▼ 南向 API（OpenFlow，控制器 ↔ 交换机）', size=15, fill=TEAL, weight=700)

    data_p = (panel(140, 302, 760, 122, rx=16, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
              T(160, 330, '数据层 Data layer（交换机只做「匹配 + 动作」）', size=18, fill=TEAL, weight=800))
    data_c = (box(180, 346, 210, 58, '交换机 1', '流表：匹配 + 动作', TEAL, size=20, ssize=14) +
              box(415, 346, 210, 58, '交换机 2', '流表：匹配 + 动作', TEAL, size=20, ssize=14) +
              box(650, 346, 210, 58, '交换机 3', '流表：匹配 + 动作', TEAL, size=20, ssize=14))

    a = card(940, 50, 840, 156, 'SDN 四要素',
             ['① 基于流的通用转发（匹配 + 动作，OpenFlow）',
              '② 控制平面与数据平面分离',
              '③ 控制功能放在数据平面交换机之外',
              '④ 可编程的网络控制应用'],
             color=BLUE, tsize=20, size=17, gap=24)
    b = card(940, 218, 840, 106, '控制器 = 网络操作系统',
             ['维护网络状态：链路 / 交换机 / 主机 / 统计 / 流表',
              '北向 API 给控制应用；南向 API（OpenFlow）给交换机'],
             color=PURP, tsize=20, size=17, gap=26)
    flow = (panel(940, 336, 840, 92, rx=16, fill=WHITE, stroke=LINE, shadow=False) +
            T(960, 370, '链路故障时的流程：', size=17, fill=MUT, weight=700) +
            T(960, 406, '交换机 port-status 上报 → 控制器更新拓扑 → 应用重算 → 下发新流表',
              size=17, fill=INK, weight=700))

    concl = (panel(140, 448, 1640, 50, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
             T(164, 480, '逻辑集中 ≠ 单点：控制器本身通常是分布式系统（性能 / 可扩展 / 容错）｜ 本节要求：只做了解',
               size=18, fill='#334155', weight=700))

    items = [
        (0, top + app_p + ctrl_p + data_p),
        (1, a, 'left'),
        (2, app_c),
        (3, ctrl_c),
        (4, data_c),
        (5, api_n + api_s + b, 'fade', 0.0),
        (6, flow),
        (7, concl),
    ]
    return dict(static='', items=items)


SCENES['3.8'] = s38


# --------------------------------------------------------------------------- 3.9
def s39():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, 'ICMP（Internet Control Message Protocol）：主机与路由器交换网络层信息，报文装在 IP 数据报里',
             size=19, fill=PURP, weight=800))

    cap = (panel(140, 56, 760, 112, rx=16, fill=WHITE, stroke=LINE) +
           T(162, 84, '封装：ICMP 报文装在 IP 数据报的数据部分', size=17, fill=MUT, weight=700) +
           box(166, 94, 250, 56, 'IP 首部', '协议号 = 1', BLUE, size=22, ssize=15) +
           box(426, 94, 450, 56, 'ICMP 报文', 'type · code · 校验和 · 数据（差错时带原 IP 首部 + 8 字节）',
               PURP, size=22, ssize=14))
    cap_note = chip(880, 62, '位于 IP 之上 · 不是传输层协议', TEAL, TEAL_BG, size=15, h=28, pad=12,
                    anchor='end')

    TX, TY = 140, 186
    W = [170, 330, 260]
    head = grid_head(TX, TY, ['类型 / 代码', '含义', '用途'], W, hh=42, size=17)
    rows = [
        ['0 / 0', 'echo reply（回显应答）', 'ping 的应答'],
        ['8 / 0', 'echo request（回显请求）', 'ping 的请求'],
        ['3 / 3', 'destination port unreachable', 'Traceroute 的停止条件'],
        ['11 / 0', 'TTL expired（TTL 到期）', 'Traceroute 逐跳回包'],
        ['3 / 0、3 / 1', '网络不可达、主机不可达', '差错报告'],
    ]
    RH = 40
    RY = [TY + 42 + RH * k for k in range(5)]
    row_svg = [grid_row(TX, RY[k], rows[k], W, rh=RH, ri=k, size=16) for k in range(5)]

    use = (panel(140, 434, 760, 62, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
           T(162, 462, '两类用途：差错报告（目的网络 / 主机 / 端口不可达）', size=17, fill=BLUE, weight=700) +
           T(162, 486, '查询（ping 的 echo 请求与应答）→ 测通不通 + 往返时间 RTT', size=17, fill=BLUE, weight=700))

    # 右：Traceroute
    tp = panel(940, 56, 840, 340, rx=16, fill=WHITE, stroke=LINE)
    tp += T(962, 86, 'Traceroute：用 TTL 逐跳探测（每跳 3 个探测）', size=18, fill=INK, weight=800)
    chain = (box(960, 104, 110, 54, '源主机', color=BLUE, size=20) +
             box(1120, 104, 84, 54, 'R1', color=TEAL, size=21) +
             box(1250, 104, 84, 54, 'R2', color=TEAL, size=21) +
             box(1380, 104, 84, 54, 'R3', color=TEAL, size=21) +
             box(1510, 104, 140, 54, '目的主机', color=BLUE, size=20))
    for x in (1074, 1208, 1338, 1468):
        chain += arr(x, 131, x + 42, 131, GRAY, sw=3, head=10)
    # TTL=4 直达目的（目的在 R3 之后）
    rows_tr = [
        (194, '第 1 组：TTL = 1，3 个探测', 'R1 把 TTL 减到 0 → 丢弃 → 回 11/0 → 记下 R1 的 IP 与 3 个 RTT', BLUE),
        (242, '第 2 组：TTL = 2，3 个探测', 'R2 回 11/0 → 记下 R2 的 IP 与 3 个 RTT', BLUE),
        (290, '第 3 组：TTL = 3，3 个探测', 'R3 回 11/0 → 记下 R3 的 IP 与 3 个 RTT', BLUE),
        (338, '到目的主机：回 3/3', '端口不可达 → 探测结束（停止条件）', TEAL),
    ]
    tr = ''
    for yy, a, b, col in rows_tr:
        tr += chip(960, yy, a, col, TEAL_BG if col == TEAL else BLUE_BG, size=15, h=34, pad=12)
        tr += T(1290, yy + 23, b, size=15, fill=INK, weight=700)

    ping = (panel(940, 408, 840, 66, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
            T(962, 436, 'ping：发 echo request（8/0）→ 等 echo reply（0/0）', size=17, fill='#0f5e55', weight=800) +
            T(962, 462, '看通不通 + 测往返时间 RTT（不经过传输层端口）', size=16, fill='#0f5e55', weight=700))

    items = [
        (0, top + cap),
        (1, cap_note),
        (2, use),
        (3, head + ''.join(row_svg)),
        (4, tp + chain),
        (5, tr, 'fade', 0.0),
        (6, hlbox(958, 330, 760, 50, TEAL, rx=10, sw=3)),
        (7, ping),
    ]
    return dict(static='', items=items)


SCENES['3.9'] = s39


# --------------------------------------------------------------------------- 3.10
def s310():
    top = (panel(140, 0, 1640, 44, rx=12, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
           T(164, 29, '网络管理（需了解）：知道组成、两种模式、MIB 的作用 —— 不深究报文细节',
             size=19, fill=AMBER, weight=800))

    g = panel(140, 56, 760, 250, rx=16, fill=WHITE, stroke=LINE)
    g += R(176, 100, 214, 84, rx=14, fill=BLUE_BG, stroke=BLUE_BD, sw=2)
    g += T(283, 134, '管理站', size=22, fill=BLUE, weight=800, anchor='middle')
    g += T(283, 160, 'manager（网管软件）', size=14, fill=MUT, anchor='middle', weight=700)
    g += R(540, 96, 330, 160, rx=16, fill=TEAL_BG, stroke=TEAL_BD, sw=2)
    g += T(560, 122, '被管设备（主机 / 路由器 / 交换机）', size=15, fill=TEAL, weight=800)
    g += box(560, 138, 130, 50, 'agent', color=TEAL, size=20, fill=WHITE)
    g += box(710, 138, 140, 50, 'MIB 数据', color=PURP, size=19, fill=WHITE)
    g += T(560, 224, '状态 · 配置 · 统计（如接口收发包计数）', size=14, fill=MUT, weight=700)
    g += T(560, 244, '管理协议：SNMP / NETCONF', size=14, fill=MUT, weight=700)

    snmp_arrows = (arr(392, 120, 536, 120, BLUE, sw=3, head=11) +
                   T(464, 108, 'Get / Set', size=15, fill=BLUE, weight=800, anchor='middle', mono=True) +
                   arr(536, 164, 392, 164, TEAL, sw=3, head=11) +
                   T(464, 186, 'Response', size=15, fill=TEAL, weight=800, anchor='middle', mono=True) +
                   arr(536, 212, 392, 212, RED, sw=3, head=11, dash='8 6') +
                   T(464, 234, 'Trap（主动上报）', size=15, fill=RED, weight=800, anchor='middle'))
    g += snmp_arrows

    mib = card(140, 320, 760, 118, 'MIB 与 OID',
               ['MIB = 管理信息库：被管对象（状态 / 配置 / 统计）的数据集合',
                'OID 树形命名：如 1.3.6.1.2.1.7.1 = UDP 入数据报计数',
                'SMI：定义 MIB 对象的语言；SNMP 负责读写这些对象'],
               color=PURP, tsize=20, size=16, gap=25)

    TX, TY = 940, 56
    W = [230, 220, 390]
    head = grid_head(TX, TY, ['SNMP 报文', '方向', '作用'], W, hh=44, size=17)
    rows = [
        ['GetRequest', '管理站 → 代理', '取一个 MIB 对象的值'],
        ['GetNextRequest', '管理站 → 代理', '取下一个对象（遍历 MIB 树）'],
        ['GetBulkRequest', '管理站 → 代理', '批量取（大块数据）'],
        ['SetRequest', '管理站 → 代理', '写 / 改一个 MIB 对象'],
        ['Response', '代理 → 管理站', '返回结果或错误'],
        ['Trap', '代理 → 管理站', '主动上报异常事件（不请自来）'],
    ]
    RY = [TY + 44 + 40 * k for k in range(6)]
    row_svg = [grid_row(TX, RY[k], rows[k], W, rh=40, ri=k, size=16) for k in range(6)]

    nc = card(940, 352, 840, 152, 'NETCONF + YANG（新一代）',
              ['NETCONF：XML 编码的 RPC，管理服务器 ↔ 被管设备，走安全传输（如 TLS）',
               '支持多设备原子提交：get-config / edit-config / lock / notification',
               'YANG：数据建模语言，规定配置数据的结构、语法与约束 —— 不是协议'],
              color=TEAL, tsize=20, size=15, gap=25)
    yang_hl = hlbox(958, 446, 800, 28, AMBER, rx=8, sw=2.5)

    cmp_ = (panel(140, 452, 760, 56, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
            T(162, 487, '对比：SNMP 面向逐设备 MIB 查询/设置；NETCONF 面向网络范围配置',
              size=17, fill=PURP, weight=800))

    items = [
        (0, top),
        (1, g),
        (2, mib, 'left'),
        (3, snmp_arrows),
        (4, head + ''.join(row_svg)),
        (5, nc, 'left'),
        (6, yang_hl),
        (7, cmp_),
    ]
    return dict(static='', items=items)


SCENES['3.10'] = s310


# --------------------------------------------------------------------------- 3.11
def s311():
    cards_def = [
        (140, 0, 'LS vs DV', ['LS：全局拓扑 + 链路状态广播 + Dijkstra',
                               'DV：只知邻居代价 + 迭代交换 + Bellman-Ford｜自终止，不是周期广播'], BLUE),
        (960, 0, 'Dijkstra vs Bellman-Ford', ['Dijkstra：单源到所有目的地的最短路径树（全局）',
                                               'BF：对邻居逐项取 min 的递推；取到最小值的邻居 = 下一跳'], TEAL),
        (140, 128, '好消息 vs 坏消息', ['代价变小 → 传得快；代价变大 → 计数到无穷 + 路由环',
                                       '毒性逆转 = 通告「经你到达为 ∞」，不是「不通告」'], AMBER),
        (960, 128, 'eBGP vs iBGP', ['eBGP：跨 AS 取可达性；iBGP：散布到本 AS 内所有路由器',
                                    '网关路由器两者都跑；怎么到网关仍靠域内 OSPF'], PURP),
        (140, 256, 'OSPF vs BGP', ['OSPF：域内链路状态，性能优先（洪泛 LSA + Dijkstra）',
                                   'BGP：域间路径向量，策略优先（AS-PATH + NEXT-HOP）'], BLUE),
        (960, 256, 'ICMP 与 Traceroute', ['ICMP 报文装在 IP 里（位于 IP 之上），不是传输层',
                                          'Traceroute：TTL 到期回 11/0；终点端口不可达 3/3 结束'], TEAL),
        (140, 384, 'SNMP vs NETCONF / YANG', ['SNMP：逐设备 MIB 查询 / 设置（Get / Set / Trap）',
                                              'NETCONF：网络范围配置；YANG 不是协议，是数据建模语言'], AMBER),
    ]
    items = []
    for i, (x, y, title, lines, col) in enumerate(cards_def):
        c = card(x, y, 800, 112, title, lines, color=col, tsize=20, size=15, gap=25)
        items.append((i + 1, c, 'left', 0.0))
    summ = (panel(960, 384, 800, 112, rx=18, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
            T(984, 418, '一句话串起第 5 章', size=20, fill=PURP, weight=800) +
            T(984, 450, '控制平面 = 把拓扑与策略变成每台设备里的转发表：', size=15, fill=PURP, weight=700) +
            T(984, 476, 'LS/DV 算 → AS 分层（OSPF/BGP）→ SDN 搬走 → ICMP/SNMP 看护', size=15, fill=PURP, weight=700))
    items.append((7, summ, 'left', 0.0))
    items.sort(key=lambda it: it[0])
    return dict(static='', items=items)


SCENES['3.11'] = s311
