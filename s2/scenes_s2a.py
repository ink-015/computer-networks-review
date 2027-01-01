# -*- coding: utf-8 -*-
"""s2 场景 2.1 / 2.2 / 2.3 / 2.4 / 2.6 / 2.7 / 2.7a。"""
from kit import *

SCENES = {}


# --------------------------------------------------------------------------- 2.1
def s21():
    cp = (panel(140, 0, 1640, 74, rx=16, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
          T(166, 46, '控制平面 Control plane：算转发表 —— 路由选择算法 / 路由协议（软件，秒级）',
            size=23, fill=PURP, weight=800))
    dp_lab = T(140, 166, '数据平面 Data plane：本地 · 逐包 · 硬件 · 纳秒', size=21, fill=MUT, weight=700)
    data = [('输入端口', '线路端接 · 链路处理 · 排队', BLUE),
            ('查转发表', '最长前缀匹配', PURP),
            ('交换结构', '内存 / 总线 / 互联', TEAL),
            ('输出端口', '排队 · 发送', AMBER)]
    boxes = ''.join(box(140 + i * 310, 190, 270, 100, t, s, c, size=26, ssize=16)
                    for i, (t, s, c) in enumerate(data))
    arrows = ''.join(arr(140 + i * 310 + 274, 240, 140 + (i + 1) * 310 - 4, 240, DIM, sw=3, head=10)
                     for i in range(3))
    down = arr(585, 80, 585, 184, PURP, sw=3, head=11, dash='8 6')
    c1 = card(140, 350, 800, 138, '方式一 · 每路由器控制（传统）',
              ['每台路由器各自运行路由算法、各自算表', '邻居之间交换报文，逐台收敛', '代表：OSPF、BGP（第 5 章）'],
              color=BLUE, tsize=22, size=18)
    c2 = card(980, 350, 800, 138, '方式二 · 逻辑集中式控制（SDN）',
              ['控制器统一算出流表，下发给各台交换机', '路由器只做「匹配 + 动作」的执行（2.15）', '代表：SDN 控制器 + OpenFlow（5.6）'],
              color=TEAL, tsize=22, size=18)
    strip = (panel(140, 494, 1640, 42, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
             T(170, 522, '一句话：转发是本地动作（纳秒），路由是网络范围的全局计算（秒级）',
               size=20, fill='#0f5e55', weight=800))
    items = [
        (0, cp + dp_lab + boxes),
        (1, arrows + chip(140, 300, '纳秒级 · 硬件 · 逐包', BLUE, BLUE_BG, size=19, h=38, pad=16)),
        (2, down + hlbox(450, 190, 270, 100, PURP) +
            chip(700, 300, '秒级 · 软件 · 全局', PURP, PURP_BG, size=19, h=38, pad=16)),
        (3, chip(1080, 300, '转发表：前缀 → 输出端口（最长前缀匹配）', PURP, PURP_BG, size=19, h=38, pad=16)),
        (4, c1, 'left'),
        (5, c2, 'left'),
        (6, strip),
    ]
    return dict(static='', items=items)


SCENES['2.1'] = s21


# --------------------------------------------------------------------------- 2.2
def s22():
    cards = (card(140, 0, 520, 144, '① 三要素', ['路径：源 → 目的主机', '路径上每条链路的 VC 号', '沿途每台路由器的转发表项'],
                  color=BLUE, tsize=23, size=17, gap=30) +
             card(700, 0, 520, 144, '② 三阶段', ['呼叫建立 → 数据传输 → 拆除', '靠信令完成，建立时才选路', '建好之后 VC 号固定不变'],
                  color=TEAL, tsize=23, size=17, gap=30) +
             card(1260, 0, 520, 144, '③ 转发表', ['入 VC 号 → 出 VC 号', 'VC 号只在单条链路有意义', '→ 逐跳换号'],
                  color=PURP, tsize=23, size=17, gap=30))
    nodes = (box(140, 228, 150, 76, '主机 A', color=BLUE, size=26) +
             box(440, 228, 150, 76, 'R1', color=PURP, size=28) +
             box(740, 228, 150, 76, 'R2', color=PURP, size=28) +
             box(1040, 228, 150, 76, 'R3', color=PURP, size=28) +
             box(1340, 228, 150, 76, '主机 B', color=BLUE, size=26))
    links = ''.join(arr(x, 270, x + 142, 270, GRAY, sw=3, head=11)
                    for x in (294, 594, 894, 1194))
    vc = ''.join(T(x, 256, s, size=27, fill=PURP, weight=800, anchor='middle', mono=True)
                 for x, s in zip((366, 666, 966, 1266), ('12', '22', '32', '16')))
    tables = ''.join(box(400 + i * 300, 332, 230, 54, 'R%d：入 %s → 出 %s' % (i + 1, a, b),
                         color=PURP, size=20)
                     for i, (a, b) in enumerate([('12', '22'), ('22', '32'), ('32', '16')]))
    walk = T(960, 430, '逐跳换号：12 —(R1)→ 22 —(R2)→ 32 —(R3)→ 16', size=24, fill=INK,
             weight=800, anchor='middle', mono=True)
    note = (panel(140, 494, 1640, 40, rx=12, fill=RED_BG, stroke=RED_BD, shadow=False) +
            T(170, 521, '虚电路 ≠ 电路交换：仍然按分组转发、仍要排队，只是路径与资源在建立时定下来了',
              size=20, fill=RED, weight=800))
    items = [
        (0, nodes + links),
        (1, cards, 'fade', 0.0),
        (3, vc + tables),
        (4, walk),
        (5, chip(140, 444, '分组头只带 VC 号（短字段）· 查表 = 直接索引', PURP, PURP_BG, size=20, h=40, pad=16)),
        (6, chip(905, 444, 'VC 号只在单条链路上有意义 → 逐跳换号', PURP, PURP_BG, size=20, h=40, pad=16)),
        (7, note),
    ]
    return dict(static='', items=items)


SCENES['2.2'] = s22


# --------------------------------------------------------------------------- 2.3
def s23():
    head = T(140, 34, '数据报网络：每个分组独立选路', size=25, fill=INK, weight=800)
    nodes = (box(140, 170, 120, 62, '主机 A', color=BLUE, size=24) +
             box(330, 76, 110, 58, 'R1', color=TEAL, size=24) +
             box(330, 262, 110, 58, 'R2', color=TEAL, size=24) +
             box(510, 170, 110, 62, 'R3', color=TEAL, size=24) +
             box(690, 170, 120, 62, '主机 B', color=BLUE, size=24))
    p1 = (arr(262, 186, 326, 112, BLUE, sw=3, head=10) + arr(442, 108, 506, 178, BLUE, sw=3, head=10) +
          arr(622, 190, 686, 190, BLUE, sw=3, head=10))
    p2 = (arr(262, 214, 326, 286, TEAL, sw=3, head=10) + arr(442, 286, 506, 222, TEAL, sw=3, head=10) +
          arr(622, 204, 686, 204, TEAL, sw=3, head=10))
    c_p1 = chip(140, 344, '分组 1：A → R1 → R3 → B', BLUE, BLUE_BG, size=20, h=40, pad=16)
    c_p2 = chip(140, 392, '分组 2：A → R2 → R3 → B', TEAL, TEAL_BG, size=20, h=40, pad=16)
    note = (panel(140, 440, 700, 46, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
            T(160, 470, '同一流可能乱序；但路由坏了后包能自动绕开', size=18, fill='#475569', weight=700))
    data = [
        ('① 呼叫建立', '需要（信令）', '不需要'),
        ('② 路由器状态', '每条 VC 存表项', '不存连接状态'),
        ('③ 分组地址', 'VC 号', '完整源、目的 IP'),
        ('④ 路由选择', '建立时算一次', '每包查最长前缀匹配'),
        ('⑤ 资源预留', '可做（建立 VC 时）', '不做'),
        ('⑥ 故障处理', '受影响 VC 需重建', '后续包自动绕开'),
        ('⑦ 服务质量', '易保证（路径固定）', '难保证（每包不同）'),
        ('⑧ 拥塞控制', '建立时准入控制', '交给出端 / 运输层'),
    ]
    tbl, ty = table(876, 0, ['对比项', '虚电路 VC', '数据报 Datagram'], data, [240, 330, 330], rh=36, size=17, hsize=17)
    mpls = (panel(876, 350, 904, 92, rx=16, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
            T(900, 382, 'MPLS：用短标签转发，像虚电路；但没有呼叫建立', size=18, fill=PURP, weight=700) +
            T(900, 414, '标签由控制平面提前分发 → 介于两者之间的折中', size=18, fill=PURP, weight=700))
    like = (chip(140, 490, '虚电路 ≈ 打电话', PURP, PURP_BG, size=20, h=40, pad=16) +
            chip(460, 490, '数据报 ≈ 寄信', TEAL, TEAL_BG, size=20, h=40, pad=16))
    items = [
        (0, head + nodes),
        (1, p1 + c_p1),
        (2, p2 + c_p2 + note),
        (3, tbl),
        (4, hlbox(874, 38, 908, 36, AMBER, rx=8, sw=2)),
        (5, hlbox(874, 74, 908, 72, AMBER, rx=8, sw=2)),
        (6, hlbox(874, 146, 908, 36, AMBER, rx=8, sw=2)),
        (7, hlbox(874, 182, 908, 144, AMBER, rx=8, sw=2) + like),
        (8, mpls),
    ]
    return dict(static='', items=items)


SCENES['2.3'] = s23


# --------------------------------------------------------------------------- 2.4
def s24():
    lab = T(160, 46, '输入端口：线路端接 → 链路处理 → 查转发表 → 排队', size=19, fill=MUT, weight=700)
    ins = ''.join(box(160, 72 + i * 66, 250, 56, '输入端口 %d' % (i + 1), color=BLUE, size=22) for i in range(4))
    ex = (R(470, 96, 330, 226, rx=18, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
          T(635, 132, '交换结构', size=25, fill=TEAL, weight=800, anchor='middle'))
    ex_lines = (T(492, 180, '① 经内存：CPU 中断搬一次', size=17, fill='#0f5e55', weight=700) +
                T(492, 222, '② 经总线：共享一条总线', size=17, fill='#0f5e55', weight=700) +
                T(492, 264, '③ 经互联网络：交叉开关', size=17, fill='#0f5e55', weight=700))
    outs = ''.join(box(860, 100 + i * 72, 240, 56, '输出端口 %d' % (i + 1), color=AMBER, size=22) for i in range(3))
    a_in = ''.join(arr(414, 100 + i * 66, 466, 100 + i * 66, DIM, sw=2.5, head=9) for i in range(4))
    a_out = ''.join(arr(804, 128 + i * 72, 856, 128 + i * 72, DIM, sw=2.5, head=9) for i in range(3))
    journey = card(1150, 62, 630, 260, '一个分组在路由器里的旅程',
                   ['① 进输入端口：查表得到输出口', '② 进交换结构：被送到那个口', '③ 出输出端口：排队 → 发上链路',
                    '队列满 → 这个包被丢弃'], color=BLUE, tsize=23, size=19, gap=32)
    chip_speed = chip(140, 336, '速度依次提高：经内存 < 经总线 < 经互联网络', TEAL, TEAL_BG, size=19, h=40, pad=16)
    chip_cross = chip(890, 336, '经互联网络 = 交叉开关，可并行转发（高速路由器）', TEAL, TEAL_BG, size=19, h=40, pad=16)
    c_in = card(140, 388, 520, 96, '输入排队 → 队首阻塞 HOL',
                ['队首要去忙的口，后面去空闲口也得等'], color=AMBER, tsize=21, size=17, gap=24)
    c_out = card(700, 388, 520, 96, '输出排队 → 丢弃（丢包点）',
                 ['多路同时到一个口 → 排队，满则丢弃'], color=RED, tsize=21, size=17, gap=24)
    c_sch = card(1260, 388, 520, 96, '调度（了解）',
                 ['FCFS / 优先级 / 加权公平 WFQ'], color=GRAY, tsize=21, size=17, gap=24)
    strip = (panel(140, 494, 1640, 40, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(170, 521, '数据平面三步：查转发表 → 交换结构 → 排队输出；队列满就丢包，不保证送达',
               size=19, fill=BLUE, weight=800))
    items = [
        (0, lab + ins + journey),
        (1, ex + ex_lines, 'fade', 0.25),
        (1, a_in + a_out + outs),
        (2, chip_speed),
        (3, chip_cross),
        (4, c_out),
        (5, c_in),
        (6, c_sch + strip),
    ]
    return dict(static='', items=items)


SCENES['2.4'] = s24


# --------------------------------------------------------------------------- 2.6
def _cell(x, y, w, h, name, sub, bg, bd, tc, ns=24, ss=15):
    out = [R(x, y, w, h, rx=10, fill=bg, stroke=bd, sw=2)]
    out.append(T(x + w / 2, y + h / 2 - 2, name, size=ns, fill=tc, weight=800, anchor='middle'))
    if sub:
        out.append(T(x + w / 2, y + h / 2 + ss + 6, sub, size=ss, fill='#526173', weight=600, anchor='middle'))
    return ''.join(out)


def s26():
    RH, GAP = 54, 4
    rows_def = [
        (0, [(205, '版本', '4 位', BLUE, BLUE_BG, BLUE_BD), (205, '首部长度', '4 位 · 单位 4B', BLUE, BLUE_BG, BLUE_BD),
             (410, '服务类型', '8 位', BLUE, BLUE_BG, BLUE_BD), (820, '总长度', '16 位（首部+数据）', BLUE, BLUE_BG, BLUE_BD)]),
        (1, [(820, '标识', '16 位 · 同一数据报的分片相同', AMBER, AMBER_BG, AMBER_BD), (154, '标志', '3 位', AMBER, AMBER_BG, AMBER_BD),
             (666, '片偏移', '13 位 · 单位 8 字节 ★', AMBER, AMBER_BG, AMBER_BD)]),
        (2, [(410, 'TTL', '8 位 · 每跳 −1', TEAL, TEAL_BG, TEAL_BD), (410, '协议', '8 位 · 6=TCP 17=UDP', TEAL, TEAL_BG, TEAL_BD),
             (820, '首部校验和', '16 位 · 只校首部', TEAL, TEAL_BG, TEAL_BD)]),
        (3, [(1640, '源 IP 地址', '32 位', PURP, PURP_BG, PURP_BD)]),
        (4, [(1640, '目的 IP 地址', '32 位', PURP, PURP_BG, PURP_BD)]),
    ]
    grid = []
    for ri, cells in rows_def:
        y = ri * (RH + GAP)
        x = 140
        for (w, name, sub, tc, bg, bd) in cells:
            ns = 21 if w < 260 else (22 if w <= 420 else 24)
            ss = 13 if w < 260 else 15
            grid.append(_cell(x, y, w, RH, name, sub, bg, bd, tc, ns=ns, ss=ss))
            x += w
    grid = ''.join(grid)
    opt = (R(140, 294, 1640, 44, rx=10, fill=WHITE, stroke='#94a3b8', sw=2,
             extra='stroke-dasharray="9 6"') +
           T(960, 323, '选项 + 填充（0 ~ 40 字节，可选）→ 首部长度 20 ~ 60 字节', size=19, fill=MUT,
             weight=700, anchor='middle'))
    chips = {
        'a1': chip(140, 348, '首部长度：单位 4 字节，值 5 → 20 字节', BLUE, BLUE_BG, size=21, h=42, pad=18),
        'a2': chip(740, 348, '总长度 = 首部 + 数据（字节，≤ 65535）', BLUE, BLUE_BG, size=21, h=42, pad=18),
        'a3': chip(1360, 348, '标识 / 标志 / 片偏移：分片三字段', AMBER, AMBER_BG, size=21, h=42, pad=18),
        'b1': chip(140, 396, 'DF 不许分片 · MF 后面还有分片', AMBER, AMBER_BG, size=21, h=42, pad=18),
        'b2': chip(640, 396, '片偏移单位 = 8 字节 ★', RED, RED_BG, size=21, h=42, pad=18),
        'b3': chip(1040, 396, 'TTL：每跳 −1，到 0 丢弃 + ICMP 超时', TEAL, TEAL_BG, size=21, h=42, pad=18),
        'c1': chip(140, 444, '协议：6 = TCP，17 = UDP', TEAL, TEAL_BG, size=21, h=42, pad=18),
        'c2': chip(600, 444, '首部校验和：只校验首部', TEAL, TEAL_BG, size=21, h=42, pad=18),
        'c3': chip(1080, 444, '源 IP / 目的 IP 各 32 位', PURP, PURP_BG, size=21, h=42, pad=18),
    }
    strip = (panel(140, 496, 1640, 40, rx=12, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(170, 523, '固定部分 20 字节 = 5 行；选项 + 填充可选；首部长度必须是 4 字节的倍数',
               size=19, fill=BLUE, weight=800))
    items = [
        (0, grid),
        (1, hlbox(345, 0, 205, RH, AMBER, rx=10) + chips['a1']),
        (2, hlbox(960, 0, 820, RH, BLUE, rx=10) + chips['a2']),
        (3, hlbox(140, 58, 1640, RH, AMBER, rx=10) + chips['a3']),
        (4, hlbox(1114, 58, 666, RH, RED, rx=10) + chips['b1'] + chips['b2']),
        (5, hlbox(140, 116, 1640, RH, TEAL, rx=10) + chips['b3'] + chips['c1'] + chips['c2']),
        (6, hlbox(140, 174, 1640, RH, PURP, rx=10) + hlbox(140, 232, 1640, RH, PURP, rx=10) + chips['c3']),
        (7, opt + strip),
    ]
    return dict(static='', items=items)


SCENES['2.6'] = s26


# --------------------------------------------------------------------------- 2.7
def s27():
    bar = (R(140, 0, 90, 46, rx=10, fill=BLUE, stroke=BLUE) +
           T(185, 30, '20', size=21, fill=WHITE, weight=800, anchor='middle', mono=True) +
           R(232, 0, 1548, 46, rx=10, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
           T(1006, 30, '数据 3980 字节', size=22, fill='#0f5e55', weight=800, anchor='middle'))
    qchip = chip(140, 60, '① 数据部分 = 4000 − 20 = 3980 字节', BLUE, BLUE_BG, size=21, h=42, pad=18)
    c2 = chip(760, 60, '② 每片数据 ≤ MTU − 20 = 1480（须为 8 的倍数）', AMBER, AMBER_BG, size=21, h=42, pad=18)
    frs = ['片 1 · 数据 1480 · 总长 1500', '片 2 · 1480 · 总长 1500', '片 3 · 1020 · 总长 1040']
    fx = [(140, 590), (750, 590), (1360, 420)]
    cols = [TEAL, TEAL, AMBER]
    fr_boxes = ''
    for i, ((x, w), txt, c) in enumerate(zip(fx, frs, cols)):
        fr_boxes += box(x, 128, w, 58, txt, color=c, size=21)
    data = [
        ('片 1', '1480', '1500', '0', '0 ÷ 8 = 0', '1'),
        ('片 2', '1480', '1500', '1480', '1480 ÷ 8 = 185', '1'),
        ('片 3', '1020', '1040', '2960', '2960 ÷ 8 = 370', '0'),
    ]
    tbl, ty = table(140, 206, ['分片', '数据长度', '总长度', '起始字节', '片偏移字段 = 起始 ÷ 8', 'MF'],
                    data, [150, 230, 230, 240, 430, 220], rh=48, size=22, hsize=19)
    hl_off = hlbox(140 + 150 + 230 + 230 + 240 - 2, 206 + 42, 432, 144, AMBER, rx=10, sw=2)
    hl_mf = hlbox(1420, 206 + 42, 220, 144, RED, rx=10, sw=2)
    c5 = chip(140, 420, '⑤ 标志：MF = 1, 1, 0', RED, RED_BG, size=21, h=42, pad=18)
    c6 = chip(560, 420, '⑥ 每片总长度 = 数据 + 20', TEAL, TEAL_BG, size=21, h=42, pad=18)
    ans = (panel(140, 480, 1640, 50, rx=14, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
           T(170, 513, '答：3 片；数据 1480 / 1480 / 1020；片偏移 0 / 185 / 370；MF = 1 / 1 / 0',
             size=23, fill='#0f5e55', weight=800))
    items = [
        (0, bar),
        (1, qchip),
        (2, c2),
        (3, fr_boxes),
        (4, tbl + hl_off, 'fade', 0.2),
        (5, hl_mf + c5),
        (6, c6),
        (7, ans),
    ]
    return dict(static='', items=items)


SCENES['2.7'] = s27


# --------------------------------------------------------------------------- 2.7a
def s27a():
    bar = (R(140, 0, 1540, 46, rx=10, fill=TEAL_BG, stroke=TEAL_BD, sw=2) +
           T(910, 30, '数据 2800 字节（MTU = 1000）', size=22, fill='#0f5e55', weight=800, anchor='middle'))
    c1 = chip(140, 62, '每片上限 = 1000 − 20 = 980', TEAL, TEAL_BG, size=21, h=42, pad=18)
    c2 = chip(560, 62, '但偏移以 8 字节为单位 → 向下取 8 的倍数：976 ★', RED, RED_BG, size=21, h=42, pad=18)
    frs = ['片 1 · 976 · 总长 996', '片 2 · 976 · 总长 996', '片 3 · 848 · 总长 868']
    fx = [(140, 590), (750, 590), (1360, 420)]
    cols = [TEAL, TEAL, AMBER]
    fr_boxes = ''.join(box(x, 128, w, 58, txt, color=c, size=21)
                       for (x, w), txt, c in zip(fx, frs, cols))
    data = [
        ('片 1', '976', '996', '0', '0 ÷ 8 = 0', '1'),
        ('片 2', '976', '996', '976', '976 ÷ 8 = 122', '1'),
        ('片 3', '848', '868', '1952', '1952 ÷ 8 = 244', '0'),
    ]
    tbl, ty = table(140, 206, ['分片', '数据长度', '总长度', '起始字节', '片偏移字段 = 起始 ÷ 8', 'MF'],
                    data, [150, 230, 230, 240, 430, 220], rh=48, size=22, hsize=19)
    strip = (panel(140, 420, 1640, 50, rx=14, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
             T(170, 453, '关键：先算出上限 980，再向下取整到 8 的倍数 976；否则偏移算出来不是整数',
               size=22, fill=AMBER, weight=800))
    ans = (panel(140, 482, 1640, 50, rx=14, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
           T(170, 515, '答：3 片；976 / 976 / 848；偏移 0 / 122 / 244；总长 996 / 996 / 868；MF = 1 / 1 / 0',
             size=22, fill='#0f5e55', weight=800))
    items = [
        (0, bar),
        (1, c1 + c2),
        (2, fr_boxes),
        (3, tbl),
        (4, strip),
        (5, ans),
    ]
    return dict(static='', items=items)


SCENES['2.7a'] = s27a
