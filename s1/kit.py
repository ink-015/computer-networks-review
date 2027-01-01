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
