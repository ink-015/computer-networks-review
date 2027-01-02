# -*- coding: utf-8 -*-
"""s3 场景 3.1 / 3.2 / 3.3 / 3.4 / 3.5。"""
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


def grid_row(x, y, cells, widths, rh=44, ri=0, size=18, hl=False, fill=None, bold_first=True):
    W = sum(widths)
    bg = fill or (AMBER_BG if hl else (WHITE if ri % 2 else '#fbfcfe'))
    out = R(x, y, W, rh, rx=8, fill=bg)
    cx = x
    for i, (c, w) in enumerate(zip(cells, widths)):
        out += T(cx + w / 2, y + rh / 2 + 6, c, size=size,
                 fill=(AMBER if hl else INK),
                 weight=(800 if (hl or (i == 0 and bold_first)) else 500), anchor='middle')
        cx += w
    return out


# --------------------------------------------------------------------------- 3.1
def s31():
    strip = (panel(140, 0, 1640, 68, rx=16, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
             T(164, 42, '控制平面 Control plane：网络范围的全局计算 —— 路由器之间交换信息，算出每台路由器的转发表（软件 · 秒级）',
               size=22, fill=PURP, weight=800))
    strip_r = chip(1760, 17, '软件 · 秒级 · 网络范围', PURP, WHITE, size=18, h=34, pad=14, anchor='end')

    # 图抽象
    pts = {'u': (230, 210), 'v': (440, 150), 'w': (440, 246), 'x': (660, 198)}
    es = [('u', 'v', '2', 322, 170), ('u', 'w', '5', 322, 226), ('v', 'w', '1', 440, 202),
          ('v', 'x', '3', 560, 162), ('w', 'x', '2', 560, 218)]
    g = panel(140, 80, 720, 208)
    g += T(162, 114, '图抽象 G = (N, E)：节点 = 路由器，边 = 链路，边权 = 代价', size=19, fill=MUT, weight=700)
    for a, b, c, lx, ly in es:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        g += edge(x1, y1, x2, y2)
    for a, b, c, lx, ly in es:
        g += elab(lx, ly, c)
    g += node(*pts['u'], 'u', BLUE, fill=BLUE_BG)
    g += node(*pts['v'], 'v', BLUE)
    g += node(*pts['w'], 'w', BLUE)
    g += node(*pts['x'], 'x', BLUE)
    g += T(238, 250, '源', size=16, fill=MUT, weight=700, anchor='start')

    c_ls = card(880, 80, 440, 208, '全局式 · 链路状态 LS',
                ['每个节点掌握完整拓扑与链路代价', '链路状态广播 → 各自跑 Dijkstra', '代表：OSPF、IS-IS'],
                color=BLUE, tsize=21, size=16, gap=27)
    c_dv = card(1340, 80, 440, 208, '分散式 · 距离向量 DV',
                ['只知到邻居的代价 + 邻居的向量', '迭代交换 → Bellman-Ford 方程', '代表：RIP、EIGRP（DV 型）'],
                color=TEAL, tsize=21, size=16, gap=27)

    goal = (panel(140, 298, 1640, 44, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
            T(166, 327, '路由算法目标：找一条「好」路径 —— 代价最低 / 最快 / 最不拥塞；图里非邻居 c(x,y) = ∞',
              size=19, fill='#334155', weight=700))

    c_st = card(140, 352, 810, 106, '静态 vs 动态',
                ['静态：路由变化很慢，主要靠人工配置', '动态：周期性更新，或随链路代价变化而更新'],
                color=AMBER, tsize=21, size=17, gap=27)
    c_dy = card(970, 352, 810, 106, '负载敏感 vs 负载迟钝',
                ['代价随流量变化 → 重算 → 流量再分布 → 路由振荡 oscillation',
                 '负载迟钝：代价只看静态指标（例如带宽、时延）'],
                color=RED, tsize=21, size=17, gap=27)

    concl = (panel(140, 468, 1640, 46, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
             T(166, 498, '两条主线：全局 LS → Dijkstra ｜ 分散 DV → Bellman-Ford（第 5 章最常考的两个算法）',
               size=20, fill='#0f5e55', weight=800))

    items = [
        (0, strip),
        (1, strip_r),
        (2, g),
        (3, goal),
        (4, c_ls, 'left'),
        (5, c_dv, 'left'),
        (6, c_st, 'left'),
        (7, c_dy, 'left'),
        (8, concl),
    ]
    return dict(static='', items=items)


SCENES['3.1'] = s31


# --------------------------------------------------------------------------- 3.2
def s32():
    top = (panel(140, 0, 1640, 44, rx=12, fill=PURP_BG, stroke=PURP_BD, shadow=False) +
           T(164, 29, '链路状态 LS：前提是每个节点都掌握完整拓扑与链路代价 → 各自跑 Dijkstra 算最短路径树',
             size=19, fill=PURP, weight=800))

    pts = {'u': (205, 196), 'v': (345, 120), 'w': (345, 276), 'x': (540, 120), 'y': (540, 276)}
    es = [('u', 'v', '2', 262, 150), ('u', 'w', '3', 262, 232), ('v', 'w', '4', 345, 200),
          ('v', 'x', '2', 442, 113), ('w', 'y', '2', 442, 280), ('x', 'y', '3', 540, 200)]
    g = panel(140, 56, 600, 266)
    for a, b, c, lx, ly in es:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        g += edge(x1, y1, x2, y2)
    for a, b, c, lx, ly in es:
        g += elab(lx, ly, c)
    g += node(*pts['u'], 'u', BLUE, fill=BLUE_BG)
    for k in ('v', 'w', 'x', 'y'):
        g += node(*pts[k], k, BLUE)
    g += T(205, 232, '源', size=16, fill=MUT, weight=700)

    # 表
    TX, TY = 810, 56
    W = [110, 240, 150, 150, 150, 150]
    cols = ['步骤', "N′", 'D(v)', 'D(w)', 'D(x)', 'D(y)']
    head = grid_head(TX, TY, cols, W)
    rows = [
        ['初始', '{u}', '2, u', '3, u', '∞', '∞'],
        ['第 1 轮', '{u, v}', '2, u', '3, u', '4, v', '∞'],
        ['第 2 轮', '{u, v, w}', '2, u', '3, u', '4, v', '5, w'],
        ['第 3 轮', '{u, v, w, x}', '2, u', '3, u', '4, v', '5, w'],
        ['第 4 轮', '{u, v, w, x, y}', '2, u', '3, u', '4, v', '5, w'],
    ]
    RY = [TY + 44 + 44 * k for k in range(5)]
    row_svg = [grid_row(TX, RY[k], rows[k], W, ri=k) for k in range(5)]
    hl_row = [hlbox(TX - 4, RY[k] - 3, sum(W) + 8, 50, AMBER, rx=8, sw=3) for k in range(5)]

    steps = card(810, 332, 950, 116, '每轮三步',
                 ['① 在 N′ 外挑 D 最小的节点 w',
                  '② 把 w 加入 N′，标记为已确定',
                  '③ 松弛 w 的邻居：D(v) = min( D(v), D(w) + c(w,v) )'],
                 color=BLUE, tsize=20, size=17, gap=25)
    hint = (panel(810, 456, 950, 44, rx=12, fill=WHITE, stroke=LINE, shadow=False) +
            T(830, 484, '加粗 = 本轮新确定；∞ = 暂不可达；并列最小可任取', size=17, fill=MUT, weight=700))

    lab1 = T(140, 362, '回溯（沿前驱 p(v)）：最短代价路径', size=18, fill=MUT, weight=700)
    ch1 = (chip(140, 372, 'u→v 代价 2', PURP, PURP_BG, size=17, h=38, pad=14) +
           chip(280, 372, 'u→w 代价 3', PURP, PURP_BG, size=17, h=38, pad=14))
    ch2 = (chip(420, 372, 'u→v→x 代价 4', PURP, PURP_BG, size=17, h=38, pad=14) +
           chip(580, 372, 'u→w→y 代价 5', PURP, PURP_BG, size=17, h=38, pad=14))
    lab2 = T(140, 440, 'u 的转发表（目的 → 下一跳）', size=18, fill=MUT, weight=700)
    fwd = ''.join(box(140 + i * 136, 448, 128, 44, '%s → %s' % (d, n), color=BLUE, size=19)
                  for i, (d, n) in enumerate([('v', 'v'), ('w', 'w'), ('x', 'v'), ('y', 'w')]))

    cmplx = (panel(140, 498, 1640, 38, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
             T(164, 524, '复杂度：朴素 O(n²) ｜ 堆优化 O(n log n) ｜ 消息量 O(n²)（每个节点广播链路状态）',
               size=17, fill='#0f5e55', weight=700))
    osc = chip(1760, 502, '代价依赖流量 → 路由振荡；但 LS 健壮：各算各的表', RED, RED_BG,
               size=16, h=30, pad=12, anchor='end')

    colx = [TX, TX + 110, TX + 350, TX + 500, TX + 650, TX + 800]
    items = [
        (0, top),
        (1, g),
        (2, head + row_svg[0] + hl_row[0]),
        (3, row_svg[1] + hl_row[1]),
        (4, hlbox(colx[4] + 2, RY[1] - 2, 146, 48, TEAL, rx=8, sw=3)),
        (5, row_svg[2] + hl_row[2]),
        (6, hlbox(colx[5] + 2, RY[2] - 2, 146, 48, TEAL, rx=8, sw=3)),
        (7, row_svg[3] + hl_row[3]),
        (8, hlbox(colx[5] + 2, RY[3] - 2, 146, 48, TEAL, rx=8, sw=3)),
        (9, row_svg[4] + hl_row[4]),
        (10, lab1 + ch1),
        (11, ch2),
        (12, lab2 + fwd),
        (14, steps + hint + cmplx),
        (15, osc),
    ]
    return dict(static='', items=items)


SCENES['3.2'] = s32


# --------------------------------------------------------------------------- 3.3
def s33():
    form = panel(140, 0, 1640, 120, rx=18, fill=WHITE, stroke=PURP_BD)
    form += T(166, 34, 'Bellman-Ford 方程（距离向量 DV 的核心）', size=20, fill=PURP, weight=800)
    form += T(240, 96, 'Dx(y) = min { c(x,v) + Dv(y) }', size=42, fill=PURP, weight=800, mono=True)
    fhl = hlbox(222, 52, 770, 60, PURP, rx=12, sw=2.5)
    ann = (T(1090, 46, 'c(x,v)：x 到邻居 v 的直连代价', size=17, fill=MUT, weight=700) +
           T(1090, 76, 'Dv(y)：邻居 v 自己估计的「到 y 的最小代价」', size=17, fill=MUT, weight=700) +
           T(1090, 106, '取到最小值的邻居 v，就是 x 到 y 的下一跳', size=17, fill=PURP, weight=800))

    pts = {'x': (220, 200), 'y': (430, 200), 'z': (325, 315)}
    es = [('x', 'y', '4', 325, 186), ('y', 'z', '1', 390, 262), ('x', 'z', '50', 258, 262)]
    g = panel(140, 136, 600, 230)
    for a, b, c, lx, ly in es:
        (x1, y1), (x2, y2) = pts[a], pts[b]
        g += edge(x1, y1, x2, y2)
    for a, b, c, lx, ly in es:
        g += elab(lx, ly, c)
    for k in ('x', 'y', 'z'):
        g += node(*pts[k], k, TEAL if k == 'x' else BLUE, fill=TEAL_BG if k == 'x' else WHITE)
    g += T(162, 166, '三节点算例：c(x,y)=4 ｜ c(y,z)=1 ｜ c(x,z)=50', size=18, fill=MUT, weight=700)
    g += T(160, 252, 'x 视角', size=15, fill=TEAL, weight=700)

    TX, TY = 780, 136
    W = [250, 130, 180, 420]
    head = grid_head(TX, TY, ['轮次 / 收到的向量', 'Dx(y)', 'Dx(z)', '说明'], W, hh=46, size=17)
    rows = [
        ['初始', '4（y）', '50（z）', '只有直连代价，非邻居记 ∞'],
        ['y 发来 (4,0,1)', '4', '5（y）', 'min(50, 4+1) = 5 → 下一跳改为 y'],
        ['z 发来 (50,1,0)', '4', '5', 'min(4, 1+50) = 4 不变；z 列同理'],
        ['第 2 轮', '4', '5', '无变化 → 不再通知 → 收敛'],
    ]
    RY = [TY + 46 + 46 * k for k in range(4)]
    row_svg = [grid_row(TX, RY[k], rows[k], W, rh=46, ri=k, size=16) for k in range(4)]
    hl = [hlbox(TX - 4, RY[k] - 3, sum(W) + 8, 52, AMBER, rx=8, sw=3) for k in range(4)]

    c_kw = card(140, 382, 600, 128, '三个关键词',
                ['迭代 iterative：本地变化或收到邻居向量才触发',
                 '异步 asynchronous：不需要全网步调一致',
                 '自终止 self-stopping：不变就不通知，静下来即收敛'],
                color=TEAL, tsize=20, size=16, gap=25)
    c_good = card(780, 382, 470, 128, '好消息传得快',
                  ['代价变小：t0 更新 → t1 邻居 → t2 稳定', '每轮向外扩散一跳（扩散 diffusion）', '→ 很快收敛'],
                  color=BLUE, tsize=20, size=16, gap=25)
    c_bad = card(1280, 382, 480, 128, '坏消息传得慢',
                 ['代价变大：互相引用对方旧路径', '→ 计数到无穷 + 路由环', '下一节专门讲（3.4）'],
                 color=RED, tsize=20, size=16, gap=25)

    items = [
        (0, form),
        (1, fhl),
        (2, ann),
        (3, g),
        (4, head + row_svg[0] + hl[0]),
        (5, row_svg[1] + hl[1]),
        (6, hlbox(TX + 382, RY[1] - 2, 176, 50, TEAL, rx=8, sw=3)),
        (7, row_svg[2] + hl[2]),
        (8, row_svg[3] + hl[3]),
        (9, c_kw, 'left'),
        (10, c_good, 'left'),
        (11, c_bad, 'left'),
    ]
    return dict(static='', items=items)


SCENES['3.3'] = s33


# --------------------------------------------------------------------------- 3.4
def s34():
    top = (panel(140, 0, 1640, 44, rx=12, fill=RED_BG, stroke=RED_BD, shadow=False) +
           T(164, 29, '计数到无穷 count-to-infinity：坏消息传得慢 —— 距离向量的经典病',
             size=19, fill=RED, weight=800))

    pts = {'x': (220, 135), 'y': (430, 135), 'z': (325, 255)}
    g = panel(140, 56, 600, 300)
    g += edge(*pts['x'], *pts['y'])
    g += edge(*pts['y'], *pts['z'])
    g += edge(*pts['x'], *pts['z'])
    g += elab(325, 112, '4')
    g += elab(404, 196, '1')
    g += elab(240, 212, '50')
    g += node(*pts['x'], 'x', BLUE, fill=BLUE_BG)
    g += node(*pts['y'], 'y', BLUE)
    g += node(*pts['z'], 'z', BLUE)
    g += T(176, 176, '目标', size=15, fill=MUT, weight=700)

    brk = (edge(244, 135, 406, 135, RED, sw=3.5, dash='10 7') +
           elab(325, 110, '4 → 60', fill=RED_BG, color=RED, size=18) +
           chip(160, 306, 'x–y 链路断开：代价 4 → 60', RED, RED_BG, size=17, h=34, pad=14))

    TX, TY = 780, 56
    W = [190, 160, 150, 480]
    head = grid_head(TX, TY, ['轮次', 'Dy(x)', 'Dz(x)', '说明'], W, hh=42, size=17)
    rows = [
        ['初始', '4（直达）', '5（经 y）', 'y 走直连 4；z 经 y = 1+4'],
        ['t0 断链', '4 → 60', '5', 'x–y 代价变为 60'],
        ['第 1 轮', '6（经 z）', '5', 'y：min(60, 1+5) = 6'],
        ['第 2 轮', '6', '7（经 y）', 'z：min(50, 1+6) = 7'],
        ['第 3 轮', '8（经 z）', '7', 'y：min(60, 1+7) = 8'],
        ['第 4 轮', '8', '9（经 y）', 'z：min(50, 1+8) = 9'],
        ['… 约 27 轮', '60（直达）', '59', '每轮 +2，爬到 60 才停 → 路由环'],
    ]
    RY = [TY + 42 + 42 * k for k in range(7)]
    row_svg = [grid_row(TX, RY[k], rows[k], W, rh=42, ri=k, size=16, hl=(k in (2, 3, 4, 5, 6))) for k in range(7)]
    hl = [hlbox(TX - 4, RY[k] - 2, sum(W) + 8, 46, AMBER, rx=8, sw=2.5) for k in range(7)]

    c_sh = card(140, 400, 800, 110, '水平分割 split horizon',
                ['不向邻居通告「经由该邻居才能到达」的路由',
                 '例：z 从 y 学到 x，就别再向 y 报「我能到 x」'],
                color=BLUE, tsize=20, size=16, gap=26)
    c_pr = card(960, 400, 800, 110, '毒性逆转 poisoned reverse',
                ['明知经 z 能到 x，也向 z 通告「经你到 x = ∞」',
                 'z 就不会选回 y → 两节点间的来回放大被掐断'],
                color=RED, tsize=20, size=16, gap=26)

    items = [
        (0, top + g),
        (1, head + row_svg[0] + hl[0]),
        (2, brk + row_svg[1] + hl[1]),
        (3, row_svg[2] + hl[2]),
        (4, row_svg[3] + hl[3]),
        (5, row_svg[4] + row_svg[5] + hl[4] + hl[5]),
        (6, row_svg[6] + hl[6] + chip(500, 82, '坏消息：越传越大', RED, RED_BG, size=17, h=34, pad=14)),
        (7, c_sh, 'left'),
        (8, c_pr, 'left'),
    ]
    return dict(static='', items=items)


SCENES['3.4'] = s34


# --------------------------------------------------------------------------- 3.5
def s35():
    x, y = 140, 0
    W = [230, 705, 705]
    cols = ['对比维度', '链路状态 LS（Dijkstra）', '距离向量 DV（Bellman-Ford）']
    head = grid_head(x, y, cols, W, hh=48, size=19)
    rows = [
        ['信息范围', '全局：完整拓扑与链路代价', '分散：只知道邻居代价 + 邻居的 DV'],
        ['算法 / 消息', 'Dijkstra；每节点向全网广播：O(n²) 条消息', 'Bellman-Ford；只在邻居间交换，消息量不定'],
        ['收敛性', '较快；代价依赖流量时可能路由振荡', '时间不定；坏消息慢 → 计数到无穷、路由环'],
        ['健壮性', '错误只影响局部：每台只算自己的表', '谎报会扩散 → 黑洞 black-holing'],
        ['典型协议', 'OSPF、IS-IS（域内）', 'RIP、EIGRP（域内）；BGP 是路径向量，不是纯 DV'],
        ['一句话', '全局算：拿到全网拓扑，自己算最短路径树', '局部换：只和邻居换向量，不变就不说话'],
    ]
    RH = 58
    RY = [y + 48 + RH * k for k in range(6)]
    row_svg = [grid_row(x, RY[k], rows[k], W, rh=RH, ri=k, size=18) for k in range(6)]
    hl = [hlbox(x - 4, RY[k] - 3, sum(W) + 8, RH + 6, AMBER, rx=10, sw=3) for k in range(6)]

    strip = (panel(140, 412, 1640, 46, rx=12, fill=TEAL_BG, stroke=TEAL_BD, shadow=False) +
             T(166, 442, '记法：LS 全局算、DV 局部换；DV 是自终止的 —— 不是周期性全量广播',
               size=20, fill='#0f5e55', weight=800))
    rb = (hlbox(x, y, sum(W), 48, BLUE, rx=10, sw=2.5) +
          hlbox(x, y, 230, 48, BLUE, rx=10, sw=2.5))

    items = [(0, head + rb)]
    for k in range(5):
        items.append((k + 1, row_svg[k] + hl[k]))
    items.append((6, row_svg[5] + hl[5] + strip))
    return dict(static='', items=items)


SCENES['3.5'] = s35
