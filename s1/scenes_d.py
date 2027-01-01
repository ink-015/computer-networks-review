# -*- coding: utf-8 -*-
"""s1 场景 1.8 / 1.8a / 1.9 / 1.10 —— 流量控制、min(cwnd,rwnd)、三次握手、两次不够。"""
import math
from kit import *

SCENES = {}


def darrow(pid, x1, y1, x2, y2, color, label='', lx=None, ly=None, anchor='middle', sw=4, head=13,
           fs=23):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    lx_ = bx - head * 0.62 * math.cos(ang - math.pi / 2)
    ly_ = by - head * 0.62 * math.sin(ang - math.pi / 2)
    rx_ = bx + head * 0.62 * math.cos(ang - math.pi / 2)
    ry_ = by + head * 0.62 * math.sin(ang - math.pi / 2)
    sx, sy = x1 + 8 * math.cos(ang), y1 + 8 * math.sin(ang)
    ex, ey = x2 - head * 0.95 * math.cos(ang), y2 - head * 0.95 * math.sin(ang)
    if lx is None:
        lx = (x1 + x2) / 2
    if ly is None:
        ly = (y1 + y2) / 2 - 14
    return (f'<path id="{pid}_l" d="M {sx:.1f} {sy:.1f} L {ex:.1f} {ey:.1f}" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" fill="none" pathLength="1" '
            f'stroke-dasharray="1 1" stroke-dashoffset="1"/>'
            f'<polygon id="{pid}_h" points="{x2:.1f},{y2:.1f} {lx_:.1f},{ly_:.1f} {rx_:.1f},{ry_:.1f}" '
            f'fill="{color}" opacity="0"/>'
            f'<text id="{pid}_t" x="{lx}" y="{ly}" font-size="{fs}" font-weight="700" fill="{color}" '
            f'text-anchor="{anchor}" opacity="0" stroke="#f6f8fb" stroke-width="9" paint-order="stroke" '
            f'stroke-linejoin="round">{label}</text>')


DRAW_JS = '''
  const AR = %s;
  AR.forEach(function(a){
    const id=a[0], t0=a[1], d=a[2]||0, dur=a[3]||1.0;
    const p = E(cl((lt - t0 - d)/dur, 0, 1));
    const ln = g(id+'_l'); ln.style.strokeDashoffset = (1-p).toFixed(4); ln.style.opacity = p>0?1:0;
    const hd = g(id+'_h'); if(hd) hd.style.opacity = p>0.93?1:0;
    const tx = g(id+'_t'); if(tx) tx.style.opacity = cl((p-0.08)/0.32,0,1);
  });
'''


# --------------------------------------------------------------------------- 1.8
def s18():
    # 量杯
    bx, by, bw, bh = 330, 96, 360, 364
    cup = (R(bx, by, bw, bh, rx=28, fill='#fbfcfe', stroke='#94a3b8', sw=3.5) +
           T(bx, by - 18, 'RcvBuffer 接收缓冲 4096 字节', size=21, fill=MUT, weight=700))
    water = (f'<rect id="sc11_water" x="{bx + 8}" y="{by + bh - 232}" width="{bw - 16}" height="232" rx="20" '
             f'fill="#60a5fa" fill-opacity="0.32"/>' +
             T(bx + bw / 2, by + bh - 86, '已缓冲数据', size=23, fill='#1e3a8a', weight=800, anchor='middle') +
             T(bx + bw / 2, by + bh - 54, '应用还没取走', size=17, fill='#1e3a8a', weight=600, anchor='middle'))
    free = ('<path d="M 366 106 L 352 118 L 366 130" fill="none" stroke="#0d9488" stroke-width="3"/>' +
            T(690, 150, '空闲 = rwnd', size=26, fill=TEAL, weight=800) +
            T(690, 180, '（写在首部第 4 行 · 16 位）', size=18, fill=MUT, weight=600) +
            '<path d="M 676 150 L 622 150 L 622 118" fill="none" stroke="#0d9488" stroke-width="2.5" '
            'stroke-dasharray="5 5"/>' +
            f'<line x1="686" y1="118" x2="1180" y2="118" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="6 6"/>')
    pills = []
    data = [
        (3, 'rwnd 写在 TCP 首部第 4 行 · 16 位，通告给发送方', TEAL, TEAL_BG),
        (4, '发送方保证：在途未确认的数据 ≤ rwnd', BLUE, BLUE_BG),
        (5, 'rwnd 变小 ≠ 网络拥塞：只是接收方应用读得慢', RED, RED_BG),
        (6, '应用读得慢 → rwnd 小 → 发送方被迫降速（哪怕网络很空）', AMBER, AMBER_BG),
        (7, 'rwnd 是动态值：应用取走 → 空闲变大 → rwnd 变大', PURP, PURP_BG),
        (8, 'rwnd = 0 → 停止发送，启动持续计时器去探测', BLUE, BLUE_BG),
    ]
    for k, (at, txt, fg, bg) in enumerate(data):
        pills.append((at, chip(720, 60 + k * 74, txt, fg, bg, size=22, h=52, pad=22)))
    items = [
        (0, chip(140, 6, '流量控制：保护接收方（不是保护网络）', BLUE, BLUE_BG, size=22, h=48, pad=22)),
        (1, cup),
        (2, water),
        (3, T(bx + bw / 2, by + 62, '空闲 = rwnd', size=25, fill=TEAL, weight=800, anchor='middle') +
            T(bx + bw / 2, by + 92, '还能再收多少', size=17, fill=TEAL, weight=600, anchor='middle')),
    ]
    items += pills
    js = '''
  const water = g('sc11_water');
  const p = E(cl((lt - S[7] + 0.15)/1.6, 0, 1));
  const h = 232 - 104*p;
  water.setAttribute('height', h.toFixed(1));
  water.setAttribute('y', (96 + 364 - h).toFixed(1));
'''
    return dict(static='', items=items, custom=js)


SCENES['1.8'] = s18


# --------------------------------------------------------------------------- 1.8a
def s18a():
    x0 = 250

    def bar(y, label, val, color, bg, bd, maxw=720, tag=''):
        w = val / 1200 * 720
        s = (T(x0, y - 10, label, size=21, fill=color, weight=700) +
             R(x0, y, w, 42, rx=10, fill=color, stroke=color, extra='fill-opacity="0.16"') +
             T(x0 + 16, y + 29, str(val), size=23, fill=color, weight=800, mono=True))
        if tag:
            s += T(x0 + w + 14, y + 29, tag, size=21, fill=color, weight=800)
        return s

    g1 = (bar(44, 'cwnd（拥塞窗口）', 1200, AMBER, AMBER_BG, AMBER_BD) +
          bar(134, 'rwnd（接收窗口）', 800, BLUE, BLUE_BG, BLUE_BD))
    g1w = (bar(224, '可发送窗口 = 取小', 800, TEAL, TEAL_BG, TEAL_BD, tag='← 由接收方卡住'))
    g2 = (bar(328, 'cwnd', 800, AMBER, AMBER_BG, AMBER_BD) +
          bar(418, 'rwnd', 1200, BLUE, BLUE_BG, BLUE_BD))
    g2w = bar(508, '可发送窗口 = 取小', 800, TEAL, TEAL_BG, TEAL_BD, tag='← 由拥塞控制卡住')

    card = (panel(1180, 16, 600, 132, rx=22, fill=WHITE, stroke=LINE) +
            T(1214, 58, '发送窗口', size=21, fill=MUT, weight=700) +
            T(1214, 112, 'min(cwnd, rwnd)', size=40, fill=INK, weight=800, mono=True))
    items = [
        (0, card),
        (1, g1),
        (2, g1w),
        (3, g2),
        (4, g2w),
        (4, chip(1180, 172, '每一轮发送前都用 min 重新算一遍', BLUE, BLUE_BG, size=21, h=46, pad=20), 'fade', 0.2),
        (5, chip(1180, 236, 'rwnd 管接收方不溢出', TEAL, TEAL_BG, size=21, h=46, pad=20) +
            chip(1180, 294, 'cwnd 管网络不堵死', AMBER, AMBER_BG, size=21, h=46, pad=20)),
        (6, chip(1180, 356, 'rwnd 变小 → 发送窗口立刻跟着变小', PURP, PURP_BG, size=21, h=46, pad=20)),
        (7, chip(1180, 418, 'rwnd = 0 → 停发，靠持续计时器探测', RED, RED_BG, size=21, h=46, pad=20)),
    ]
    return dict(static='', items=items)


SCENES['1.8a'] = s18a


# --------------------------------------------------------------------------- 1.9
def s19():
    st = ('<line x1="550" y1="74" x2="550" y2="524" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="4 8"/>'
          '<line x1="1370" y1="74" x2="1370" y2="524" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="4 8"/>'
          # 客户端 / 服务器
          '<rect x="420" y="8" width="260" height="62" rx="16" fill="#ffffff" stroke="#bfd3ff" stroke-width="2" filter="url(#shadowSm)"/>'
          f'<circle cx="470" cy="39" r="6" fill="{BLUE}"/>'
          '<text x="570" y="48" font-size="25" font-weight="700" fill="#17212e" text-anchor="middle">客户端 <tspan fill="#7d8a9b" font-weight="500">Client</tspan></text>'
          '<rect x="1240" y="8" width="260" height="62" rx="16" fill="#ffffff" stroke="#a7e3d9" stroke-width="2" filter="url(#shadowSm)"/>'
          f'<circle cx="1290" cy="39" r="6" fill="{TEAL}"/>'
          '<text x="1390" y="48" font-size="25" font-weight="700" fill="#17212e" text-anchor="middle">服务器 <tspan fill="#7d8a9b" font-weight="500">Server</tspan></text>'
          # 状态 pill
          '<rect id="sc13_pc_bg" x="462" y="88" width="176" height="38" rx="19" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>'
          '<text id="sc13_pc_tx" x="550" y="113" font-size="18" font-weight="700" text-anchor="middle" fill="#7d8a9b" font-family="Consolas,\'Cascadia Code\',monospace">CLOSED</text>'
          '<rect id="sc13_ps_bg" x="1282" y="88" width="176" height="38" rx="19" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>'
          '<text id="sc13_ps_tx" x="1370" y="113" font-size="18" font-weight="700" text-anchor="middle" fill="#7d8a9b" font-family="Consolas,\'Cascadia Code\',monospace">LISTEN</text>'
          )
    # 三支箭头
    def arr(n, x1, x2, y, color, typ, label, ly):
        x2_ = x2
        head_x = x2_ + (6 if x2 > x1 else -6)
        pts = f'{head_x},{y} {x2_ - (32 if x2 > x1 else -32)},{y - 16} {x2_ - (32 if x2 > x1 else -32)},{y + 16}'
        return (f'<path id="sc13_a{n}line" d="M {x1} {y} L {x2} {y}" data-x1="{x1}" data-x2="{x2}" fill="none" '
                f'stroke="{color}" stroke-width="4" stroke-linecap="round" pathLength="1"/>'
                f'<polygon id="sc13_a{n}head" points="{pts}" fill="{color}" opacity="0"/>'
                f'<circle id="sc13_a{n}dot" cx="{x1}" cy="{y}" r="7" fill="{color}" opacity="0"/>'
                f'<g id="sc13_a{n}label" opacity="0">'
                f'<text x="960" y="{ly}" font-size="26" font-weight="700" fill="#17212e" text-anchor="middle" '
                f'stroke="#f6f8fb" stroke-width="10" paint-order="stroke" stroke-linejoin="round">{label}</text></g>')

    arrows = (arr(1, 578, 1338, 200, BLUE, 'SYN', '① SYN=1, seq=x（不载数据，消耗 1 个序号）', 176) +
              arr(2, 1342, 582, 330, TEAL, 'SYNACK', '② SYN=1, ACK=1, seq=y, ack=x+1', 306) +
              arr(3, 578, 1338, 460, PURP, 'ACK', '③ ACK=1, ack=y+1（可携带首段数据）', 436))

    note_l = (panel(120, 330, 310, 150, rx=18, fill=AMBER_BG, stroke=AMBER_BD, shadow=False) +
              T(142, 364, '注意', size=19, fill=AMBER, weight=800) +
              TL(142, 398, ['前两次不携带数据', '但各消耗 1 个序号'], size=21, fill=AMBER, weight=700, dy=32))
    note_r1 = (panel(1500, 84, 300, 128, rx=18, fill=WHITE, stroke=PURP_BD, shadow=False) +
               T(1522, 118, '③ 能带数据', size=19, fill=PURP, weight=800) +
               TL(1522, 152, ['服务器接收能力已确认', '双方序号已对齐'], size=18, fill=INK, weight=600, dy=28))
    note_r2 = (panel(1500, 232, 300, 136, rx=18, fill=WHITE, stroke=BLUE_BD, shadow=False) +
               T(1522, 266, '握手两件事', size=19, fill=BLUE, weight=800) +
               TL(1522, 300, ['① 双方同意建立连接', '② 起始序号达成一致'], size=18, fill=INK, weight=600, dy=28))
    note_r3 = (panel(1500, 388, 300, 150, rx=18, fill=WHITE, stroke=TEAL_BD, shadow=False) +
               T(1522, 422, '连接变量', size=19, fill=TEAL, weight=800) +
               TL(1522, 456, ['客户→服务器 seq', '服务器→客户 seq', '双方 RcvBuffer'], size=18, fill=INK,
                  weight=600, dy=28))

    items = [
        (0, st + arrows),
        (5, note_l),
        (6, note_r1),
        (7, note_r2),
        (8, note_r3),
    ]
    js = '''
  const AR = [['sc13_a1', S[2], 0.0], ['sc13_a2', S[3], 0.0], ['sc13_a3', S[4], 0.0]];
  AR.forEach(function(a){
    const id=a[0], n=id.slice(-2,id.length);
    const p = E(cl((lt - a[1])/1.5, 0, 1));
    const line=g(id+'line'), head=g(id+'head'), dot=g(id+'dot'), lab=g(id+'label');
    line.style.strokeDasharray = p>0 ? (p.toFixed(4)+' 2') : '0 2';
    line.style.opacity = p>0?1:0;
    head.style.opacity = p>0.85?1:0;
    const x1=+line.dataset.x1, x2=+line.dataset.x2;
    dot.setAttribute('cx', x1 + (x2-x1)*p);
    dot.style.opacity = (p>0.02 && p<0.99)?1:0;
    lab.style.opacity = cl((p-0.12)/0.4,0,1);
  });
  function pill(bg, tx, state){
    const C = {'CLOSED':['#f1f5f9','#cbd5e1','#7d8a9b'], 'LISTEN':['#f1f5f9','#cbd5e1','#7d8a9b'],
               'SYN_SENT':['#e8f0fe','#93b4f8','#2563eb'], 'SYN_RCVD':['#fef3c7','#f0c36a','#b45309'],
               'ESTABLISHED':['#d9f5f0','#7ad6c9','#0d9488']}[state];
    bg.setAttribute('fill', C[0]); bg.setAttribute('stroke', C[1]); tx.setAttribute('fill', C[2]);
    tx.textContent = state;
  }
  const cSt = lt < S[2] ? 'CLOSED' : (lt < S[4] ? 'SYN_SENT' : 'ESTABLISHED');
  const sSt = lt < S[3] ? 'LISTEN' : (lt < S[4] ? 'SYN_RCVD' : 'ESTABLISHED');
  pill(g('sc13_pc_bg'), g('sc13_pc_tx'), cSt);
  pill(g('sc13_ps_bg'), g('sc13_ps_tx'), sSt);
'''
    return dict(static='', items=items, custom=js)


SCENES['1.9'] = s19


# --------------------------------------------------------------------------- 1.10
def s110():
    ribbon = (R(360, 36, 980, 104, rx=22, fill='#eff6ff', stroke=BLUE_BD, sw=2.5,
                extra='stroke-dasharray="12 8"') +
              T(850, 162, '网络链路：时延可变 · 丢包重传 · 会乱序 → 旧连接请求可能滞留很久', size=21, fill=BLUE,
                weight=700, anchor='middle'))
    syn_pkt = ('<g id="sc14_syn">' +
               R(380, 62, 150, 52, rx=12, fill=AMBER_BG, stroke=AMBER, sw=2.5) +
               T(455, 96, '旧 SYN', size=22, fill=AMBER, weight=800, anchor='middle') + '</g>')
    data_pkt = ('<g id="sc14_data">' +
                R(380, 62, 170, 52, rx=12, fill=RED_BG, stroke=RED, sw=2.5) +
                T(465, 96, '旧数据', size=22, fill=RED, weight=800, anchor='middle') + '</g>')

    client = (panel(140, 300, 400, 164, rx=20, fill='#f8fafc', stroke='#cbd5e1', shadow=False) +
              T(170, 344, '客户端', size=26, fill=MUT, weight=800) +
              T(170, 388, '早已放弃这个连接', size=22, fill=MUT, weight=600) +
              T(170, 430, '× 已关闭', size=24, fill=RED, weight=800))
    server = (panel(1360, 168, 420, 210, rx=20, fill=WHITE, stroke='#e4eaf2') +
              T(1392, 212, '服务器', size=26, fill=INK, weight=800) +
              '<rect id="sc14_pill_bg" x="1392" y="236" width="230" height="44" rx="22" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>' +
              f'<text id="sc14_pill_txt" x="1507" y="265" font-size="20" font-weight="800" fill="#7d8a9b" text-anchor="middle" font-family="Consolas,\'Cascadia Code\',monospace">LISTEN</text>' +
              T(1392, 322, '收到旧 SYN 就回 SYN+ACK', size=20, fill=MUT, weight=600) +
              T(1392, 352, '→ 自己进入 ESTABLISHED', size=20, fill=MUT, weight=600))

    items = [
        (0, ribbon + T(140, 60, '只握两次会怎样？', size=28, fill=INK, weight=800)),
        (1, chip(140, 196, '网络：时延会变 · 丢包会重传 · 报文会乱序', BLUE, BLUE_BG, size=22, h=48, pad=22)),
        (2, syn_pkt + client + server),
        (3, chip(1794, 390, '→ 半开连接 half-open：没有客户端，白占资源', RED, RED_BG, size=22, h=50, pad=22,
                 anchor='end')),
        (4, data_pkt + chip(660, 340, '旧连接的数据随后到达 → 被当成新数据收下', AMBER, AMBER_BG, size=22, h=50,
                            pad=22)),
        (5, chip(620, 410, '第三次 ACK：告诉服务器「我收到你的确认了，可以开始」', TEAL, TEAL_BG, size=22, h=50,
                 pad=22)),
        (6, panel(140, 506, 1640, 66, rx=20, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
            T(960, 549, '两次只确认一个方向；三次才让双方都确认「对方现在能收」', size=29, fill=BLUE, weight=800,
              anchor='middle')),
    ]
    js = '''
  const cl2 = (x,a,b)=>x<a?a:(x>b?b:x);
  const E2 = x => x<=0?0:(x>=1?1:(x<0.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2));
  // 旧 SYN：s2 开始飘过网络，s3 前抵达服务器
  const a0 = S[2] + 0.15, a1 = Math.max(a0 + 1.2, S[3] - 0.30);
  const p1 = E2(cl2((lt - a0)/Math.max(1.0, a1 - a0), 0, 1));
  const syn = g('sc14_syn');
  syn.setAttribute('transform', 'translate(' + (p1*820).toFixed(1) + ',0)');
  syn.style.opacity = (lt < S[2] - 0.05 || lt > a1 + 0.25) ? 0 : 1;
  // 旧数据：s4 出现并移动
  const b0 = S[4] + 0.1;
  const p2 = E2(cl2((lt - b0)/2.4, 0, 1));
  const dat = g('sc14_data');
  dat.setAttribute('transform', 'translate(' + (p2*800).toFixed(1) + ',0)');
  dat.style.opacity = (lt < b0 - 0.05 || lt > S[5] - 0.1) ? 0 : 1;
  // 服务器状态切换
  const bg = g('sc14_pill_bg'), tx = g('sc14_pill_txt');
  if (lt < S[3] - 0.2){
    bg.setAttribute('fill', '#f1f5f9'); bg.setAttribute('stroke', '#cbd5e1');
    tx.setAttribute('fill', '#7d8a9b'); tx.textContent = 'LISTEN';
  } else {
    bg.setAttribute('fill', '#fee2e2'); bg.setAttribute('stroke', '#fca5a5');
    tx.setAttribute('fill', '#b91c1c'); tx.textContent = 'ESTABLISHED';
  }
'''
    return dict(static='', items=items, custom=js)


SCENES['1.10'] = s110
