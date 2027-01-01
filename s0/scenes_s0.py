# -*- coding: utf-8 -*-
"""s0 场景 0.1 —— 开场：标题卡 + 考纲范围 + 五段路线图。"""
from kit import *

SCENES = {}


def s01():
    # ---- 标题 ----
    title = (T(140, 92, '计算机网络 · 期末速通', size=78, fill=INK, weight=800, ls=1) +
             T(144, 140, '第 3 章 UDP / TCP 补充  ·  第 4 章 数据平面  ·  第 5 章 控制平面  ·  第 6 章 链路层',
               size=26, fill=MUT, weight=600) +
             chip(1428, 46, '2026 秋 · 期末复习', BLUE, BLUE_BG, size=20, h=40, pad=18))

    # ---- 考纲范围条 ----
    scope = (panel(140, 168, 1640, 62, rx=16, fill=BLUE_BG, stroke=BLUE_BD, shadow=False) +
             T(172, 208, '考试范围：前六章 ｜ 本片覆盖：第 3 章 UDP / TCP 补充 + 第 4、5、6 章 ｜ 第 1、2 章不单独讲',
               size=24, fill=BLUE, weight=700))

    # ---- 五段路线图 ----
    segs = [('s1', 'UDP / TCP 补充', '第 3 章 · 19 场景 · 20:06', BLUE),
            ('s2', '网络层：数据平面', '第 4 章 · 20 场景', TEAL),
            ('s3', '网络层：控制平面', '第 5 章 · 12 场景', PURP),
            ('s4', '链路层与局域网', '第 6 章 · 14 场景', AMBER),
            ('s5', '收尾：复习地图', '高频计算点 · 结束卡', GRAY)]

    def seg_box(i):
        tag, name, sub, c = segs[i]
        bg, bd = tone(c)
        x = 140 + i * 336
        y = 286
        out = [R(x, y, 296, 168, rx=18, fill=WHITE, stroke=bd, sw=2.5)]
        out.append(R(x + 22, y + 22, 52, 30, rx=15, fill=c))
        out.append(T(x + 48, y + 43, tag, size=19, fill=WHITE, weight=800, anchor='middle'))
        out.append(T(x + 22, y + 96, name, size=27, fill=INK, weight=800))
        out.append(T(x + 22, y + 134, sub, size=18, fill=MUT, weight=600))
        return ''.join(out)

    def seg_arrow(i):
        x = 140 + i * 336 + 296
        return arr(x + 6, 370, x + 34, 370, DIM, sw=3, head=10)

    hint = (panel(140, 482, 1640, 52, rx=16, fill=WHITE, stroke=LINE, shadow=False) +
            T(172, 516, '看法建议：按 s1 → s5 顺序看；重点场景放慢讲、配例题带算；每段结尾有「易混点」清单，考前直接翻',
              size=22, fill='#475569', weight=600))

    items = [
        (0, title, 'pop'),
        (1, scope),
        (2, seg_box(0) + seg_arrow(0), 'fade', 0.15),
        (3, seg_box(1) + seg_arrow(1), 'fade', 0.15),
        (4, seg_box(2) + seg_arrow(2) + seg_box(3) + seg_arrow(3), 'fade', 0.15),
        (5, seg_box(4) + hint, 'fade', 0.2),
    ]
    return dict(static='', items=items)


SCENES['0.1'] = s01
