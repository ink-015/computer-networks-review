# -*- coding: utf-8 -*-
"""SVG 绘制小工具：文字、圆角块、胶囊标签、箭头、刻度等。"""
INK = '#17212e'; MUT = '#7d8a9b'; DIM = '#a3b0c2'; LINE = '#e4eaf2'; BG = '#f6f8fb'
BLUE = '#2563eb'; BLUE_BG = '#e8f0fe'; BLUE_BD = '#bfd3ff'
TEAL = '#0d9488'; TEAL_BG = '#d9f5f0'; TEAL_BD = '#a7e3d9'
PURP = '#7c3aed'; PURP_BG = '#ede9fe'; PURP_BD = '#c4b5fd'
AMBER = '#b45309'; AMBER_BG = '#fef3c7'; AMBER_BD = '#f0c36a'
RED = '#b91c1c'; RED_BG = '#fee2e2'; RED_BD = '#fca5a5'
GRAY = '#64748b'; GRAY_BG = '#f1f5f9'; GRAY_BD = '#cbd5e1'
WHITE = '#ffffff'
MONO = 'Consolas,&#39;Cascadia Code&#39;,ui-monospace,monospace'


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def tw(s, size):
    """粗估文本宽度（px）。"""
    w = 0.0
    for ch in s:
        if ord(ch) > 127:
            w += size
        elif ch == ' ':
            w += size * 0.32
        elif ch in '.,:;|·()[]':
            w += size * 0.32
        elif ch.isupper() or ch.isdigit():
            w += size * 0.64
        else:
            w += size * 0.56
    return w


def T(x, y, s, size=24, fill=INK, weight=500, anchor='start', mono=False, ls=0, op=None, extra=''):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    m = f' font-family="{MONO}"' if mono else ''
    l = f' letter-spacing="{ls}"' if ls else ''
    o = f' opacity="{op}"' if op is not None else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{a}{m}{l}{o} {extra}>{s}</text>'


def TL(x, y, lines, size=24, fill=INK, weight=500, anchor='start', dy=None, mono=False):
    """多行文字（tspan）。"""
    dy = dy or int(round(size * 1.5))
    ts = ''.join(
        f'<tspan x="{x}" y="{y if i == 0 else " "}" dy="{0 if i == 0 else dy}">{l}</tspan>'
        for i, l in enumerate(lines))
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    m = f' font-family="{MONO}"' if mono else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{a}{m}>{ts}</text>'


def R(x, y, w, h, rx=14, fill=WHITE, stroke=None, sw=2, op=None, extra='', shadow=None):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    o = f' opacity="{op}"' if op is not None else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}{o} {extra}/>'


def chip(x, y, text, fg=BLUE, bg=BLUE_BG, size=18, h=34, pad=16, anchor='start', mono=False,
         stroke=None, weight=700):
    w = tw(text, size) + 2 * pad
    x0 = x - w / 2 if anchor == 'mid' else (x - w if anchor == 'end' else x)
    bx = R(round(x0, 1), y, round(w, 1), h, rx=h / 2, fill=bg, stroke=stroke, sw=1.5)
    tx = round(x0 + w / 2, 1)
    ty = round(y + h / 2 + size * 0.36, 1)
    return bx + T(tx, ty, esc(text), size=size, fill=fg, weight=weight, anchor='middle', mono=mono)


def badge(cx, cy, n, color=BLUE, bg=BLUE_BG, r=19, size=19):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}"/>' +
            T(cx, cy + size * 0.36, str(n), size=size, fill=color, weight=800, anchor='middle'))


def hline(x1, y1, x2, y2, color=LINE, sw=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{d}/>'


def panel(x, y, w, h, fill=WHITE, stroke=LINE, rx=22, shadow=True, sw=2, extra=''):
    f = ' filter="url(#shadow)"' if shadow else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{f} {extra}/>')


def arrow_path(x1, y1, x2, y2, color=BLUE, sw=3, head=11, dash=None):
    """从 (x1,y1) 指向 (x2,y2) 的直线箭头（静态）。"""
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2, y2
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    lx, ly = bx - head * 0.62 * math.cos(ang - math.pi / 2), by - head * 0.62 * math.sin(ang - math.pi / 2)
    rx_, ry_ = bx + head * 0.62 * math.cos(ang - math.pi / 2), by + head * 0.62 * math.sin(ang - math.pi / 2)
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{sw}"'
            f' stroke-linecap="round"{d}/>'
            f'<polygon points="{hx:.1f},{hy:.1f} {lx:.1f},{ly:.1f} {rx_:.1f},{ry_:.1f}" fill="{color}"/>')


def num(x, y, s, size=30, fill=INK, anchor='start', mono=True, weight=800):
    return T(x, y, s, size=size, fill=fill, weight=weight, anchor=anchor, mono=mono)


def kv_card(x, y, w, h, k, v, kcolor=MUT, vfill=INK, ksize=17, vsize=25, pad=20, accent=None,
            fill=WHITE, stroke=LINE):
    """小卡片：上方小字 k，下方大字 v。accent 为左侧色条。"""
    out = [panel(x, y, w, h, fill=fill, stroke=stroke, rx=16, shadow=False)]
    if accent:
        out.append(f'<rect x="{x}" y="{y + 14}" width="5" height="{h - 28}" rx="2.5" fill="{accent}"/>')
    out.append(T(x + pad, y + 30, k, size=ksize, fill=kcolor, weight=600))
    out.append(T(x + pad, y + 30 + vsize + 8, v, size=vsize, fill=vfill, weight=800))
    return ''.join(out)


# --------------------------------------------------------------------- 卡片 / 列表
TONE = {BLUE: (BLUE_BG, BLUE_BD), TEAL: (TEAL_BG, TEAL_BD), PURP: (PURP_BG, PURP_BD),
        AMBER: (AMBER_BG, AMBER_BD), RED: (RED_BG, RED_BD), GRAY: (GRAY_BG, GRAY_BD)}


def tone(color):
    return TONE.get(color, (BLUE_BG, BLUE_BD))


def hlbox(x, y, w, h, color=BLUE, rx=16, sw=3, fo=0.12):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}" fill-opacity="{fo}" '
            f'stroke="{color}" stroke-width="{sw}"/>')


def box(x, y, w, h, text, sub=None, color=BLUE, fill=WHITE, rx=16, size=26, ssize=17, weight=800,
        tcol=None, subcol=MUT, stroke=None, mono=False):
    """居中文字块：主文字 + 可选副标题。"""
    bg, bd = tone(color)
    out = [R(x, y, w, h, rx=rx, fill=fill, stroke=stroke or bd, sw=2)]
    cx = x + w / 2
    if sub:
        out.append(T(cx, y + h / 2 + size * 0.10, text, size=size, fill=tcol or INK, weight=weight,
                     anchor='middle', mono=mono))
        out.append(T(cx, y + h / 2 + size * 0.10 + ssize + 8, sub, size=ssize, fill=subcol, anchor='middle'))
    else:
        out.append(T(cx, y + h / 2 + size * 0.36, text, size=size, fill=tcol or INK, weight=weight,
                     anchor='middle', mono=mono))
    return ''.join(out)


def card(x, y, w, h, title, lines=(), color=BLUE, tsize=23, size=18, fill=WHITE, stroke=None,
         accent=True, rx=18, gap=28, dy=None, tcol=None):
    """左色条卡片：标题 + 若干行说明。"""
    bg, bd = tone(color)
    out = [R(x, y, w, h, rx=rx, fill=fill, stroke=stroke or bd, sw=2)]
    if accent:
        out.append(f'<rect x="{x}" y="{y + 14}" width="5" height="{h - 28}" rx="2.5" fill="{color}"/>')
    tx = x + (26 if accent else 18)
    out.append(T(tx, y + 34, title, size=tsize, fill=tcol or color, weight=800))
    if lines:
        out.append(TL(tx, y + 34 + gap, list(lines), size=size, fill=MUT, dy=dy or int(size * 1.55)))
    return ''.join(out)


def checks(x, y, items, color=TEAL, size=21, dy=36, fill=INK, weight=600, r=5, num=False):
    """带圆点（或编号）的条目列表，返回 SVG。"""
    out = []
    for i, s in enumerate(items):
        yy = y + i * dy
        if num:
            out.append(f'<circle cx="{x + 1}" cy="{yy - 7}" r="{r + 5}" fill="{color}" fill-opacity="0.14"/>')
            out.append(T(x + 1, yy - 1, str(i + 1), size=size - 4, fill=color, weight=800, anchor='middle'))
        else:
            out.append(f'<circle cx="{x}" cy="{yy - 7}" r="{r}" fill="{color}"/>')
        out.append(T(x + (18 if not num else 20), yy, s, size=size, fill=fill, weight=weight))
    return ''.join(out)


def table(x, y, cols, rows, widths, rh=40, hh=42, head_bg='#eef2f7', size=18, hsize=18,
          zebra='#fbfcfe', hl_rows=(), hl_col=None, stroke='#e4eaf2', first_bold=True):
    """简单表格：cols 为表头文字列表，rows 为二维字符串列表，widths 为列宽（px）。"""
    W = sum(widths)
    out = [R(x, y, W, hh, rx=10, fill=head_bg, stroke=stroke, sw=1.5)]
    cx = x
    for c, w in zip(cols, widths):
        out.append(T(cx + w / 2, y + hh / 2 + hsize * 0.36, c, size=hsize, fill='#475569',
                     weight=700, anchor='middle'))
        cx += w
    cy = y + hh
    for ri, row in enumerate(rows):
        if ri in hl_rows:
            out.append(R(x, cy, W, rh, rx=8, fill=AMBER_BG, stroke='none'))
        elif ri % 2 == 0:
            out.append(R(x, cy, W, rh, rx=0, fill=zebra, stroke='none'))
        cx = x
        for ci, (c, w) in enumerate(zip(row, widths)):
            bold = 800 if (ri in hl_rows) else (700 if (ci == 0 and first_bold) else 500)
            out.append(T(cx + w / 2, cy + rh / 2 + size * 0.36, c, size=size,
                         fill=(AMBER if ri in hl_rows else INK), weight=bold, anchor='middle'))
            cx += w
        cy += rh
    out.append(f'<line x1="{x}" y1="{cy}" x2="{x + W}" y2="{cy}" stroke="{stroke}" stroke-width="2"/>')
    return ''.join(out), cy


def sbox(x, y, w, h, title, sub=None, color=BLUE, size=24, ssize=16):
    """浅底色块（常用于结构图节点）。"""
    bg, bd = tone(color)
    out = [R(x, y, w, h, rx=14, fill=bg, stroke=bd, sw=2)]
    if sub:
        out.append(T(x + w / 2, y + h / 2, title, size=size, fill=color, weight=800, anchor='middle'))
        out.append(T(x + w / 2, y + h / 2 + ssize + 8, sub, size=ssize, fill=MUT, anchor='middle'))
    else:
        out.append(T(x + w / 2, y + h / 2 + size * 0.36, title, size=size, fill=color, weight=800, anchor='middle'))
    return ''.join(out)


def arr(x1, y1, x2, y2, color=BLUE, sw=3, head=11, dash=None):
    return arrow_path(x1, y1, x2, y2, color=color, sw=sw, head=head, dash=dash)


def lab(x, y, s, size=18, fill=MUT, anchor='middle', weight=700, mono=False):
    return T(x, y, s, size=size, fill=fill, weight=weight, anchor=anchor, mono=mono)
