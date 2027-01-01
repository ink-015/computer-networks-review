# -*- coding: utf-8 -*-
"""把 19 个场景拼成 animation.html（1920x1080，setTime(t) 驱动，可逐帧渲染）。"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import scenes_a, scenes_b, scenes_c, scenes_d, scenes_e  # noqa: E402

ALL = {}
for m in (scenes_a, scenes_b, scenes_c, scenes_d, scenes_e):
    ALL.update(m.SCENES)

LV_COLORS = {'考': ('#2563eb', '#e8f0fe'), '了解': ('#64748b', '#f1f5f9'),
             '深入': ('#7c3aed', '#ede9fe'), '需了解': ('#b45309', '#fef3c7')}


def esc_html(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def header_html(idx, n, sc):
    lv = sc['lv']
    fg, bg = LV_COLORS.get(lv, LV_COLORS['考'])
    num = '%02d' % idx
    out = []
    out.append(f'<rect x="120" y="96" width="150" height="36" rx="18" fill="#e8f0fe"/>')
    out.append(f'<text x="195" y="121" font-size="18" font-weight="700" fill="#2563eb" text-anchor="middle">场景 {num} / {n}</text>')
    out.append(f'<text x="286" y="121" font-size="18" font-weight="600" fill="#7d8a9b">{esc_html(sc["src"])}</text>')
    out.append(f'<rect x="{286 + 16 + int(len(sc["src"]) * 11.2)}" y="101" width="46" height="26" rx="13" fill="{bg}"/>')
    out.append(f'<text x="{286 + 16 + int(len(sc["src"]) * 11.2) + 23}" y="120" font-size="15" font-weight="700" fill="{fg}" text-anchor="middle">{lv}</text>')
    out.append(f'<text x="120" y="200" font-size="52" font-weight="800" fill="#17212e" letter-spacing="0.5">{esc_html(sc["t"])}</text>')
    out.append(f'<text x="1800" y="222" font-size="132" font-weight="800" fill="#e4ecf8" text-anchor="end">{num}</text>')
    return ''.join(out)


def build():
    timing = json.load(open(os.path.join(HERE, 'timing_s1.json'), encoding='utf-8'))
    scenes = timing['scenes']
    n = len(scenes)
    bodies = []
    customs = []
    for i, sc in enumerate(scenes):
        fn = ALL[sc['id']]
        data = fn()
        items = data.get('items', [])
        it_html = []
        for it in items:
            at, svg = it[0], it[1]
            anim = it[2] if len(it) > 2 else 'fade'
            delay = it[3] if len(it) > 3 else 0
            if isinstance(svg, str) and 'class="it"' in svg[:160]:
                it_html.append(svg)
                continue
            extra = ''
            if anim == 'bar':
                extra = f' data-w="{svg[0]}"'
                svg = svg[1]
            it_html.append(
                f'<g class="it" data-at="{at}" data-anim="{anim}" data-delay="{delay}"{extra} opacity="0">{svg}</g>')
        body = (f'<g class="sc" id="sc{i + 1}" style="display:none">'
                f'<g class="head">{header_html(i + 1, n, sc)}</g>'
                f'<g class="vis" transform="translate(0,270)">'
                f'{data.get("static", "")}{"".join(it_html)}'
                f'</g></g>')
        bodies.append(body)
        cs = data.get('custom')
        customs.append(('function(lt, S, t){' + cs + '}') if cs else 'null')

    head = open(os.path.join(HERE, 'shell_head.html'), encoding='utf-8').read()
    tail = open(os.path.join(HERE, 'shell_tail.html'), encoding='utf-8').read()
    js_timing = json.dumps(
        {'total': timing['total'], 'scenes': [
            {'id': s['id'], 't': s['t'], 'start': s['start'], 'dur': s['dur'],
             'sents': [{'t': x['t'], 'e': x['e'], 'show': x['show']} for x in s['sents']]}
            for s in scenes]}, ensure_ascii=False, separators=(',', ':'))
    html = head.replace('__SCENES__', '\n'.join(bodies)) + tail
    html = (html.replace('__TIMING__', js_timing)
                .replace('__CUSTOM__', ',\n'.join(customs))
                .replace('__TOTAL__', '%.2f' % timing['total']))
    html = html.replace('</svg>', '') if False else html
    out = os.path.join(HERE, 'animation.html')
    open(out, 'w', encoding='utf-8').write(html)
    print('animation.html  %.1f KB  scenes=%d' % (len(html.encode()) / 1024, n))


if __name__ == '__main__':
    build()
