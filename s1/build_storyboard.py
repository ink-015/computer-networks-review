# -*- coding: utf-8 -*-
"""生成 分镜总览.html：把 19 张预览帧排成一张可滚动的故事板。"""
import json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
tm = json.load(open(HERE / 'timing_s1.json', encoding='utf-8'))
_script = json.load(open(HERE / 'script' / 's1_script.json', encoding='utf-8'))
nchar = sum(len(re.sub(r'\s', '', x)) for sc in _script['scenes'] for x in sc['say'])
cards = []
for i, s in enumerate(tm['scenes']):
    img = 'sc%02d_%s.png' % (i + 1, s['id'])
    mm, ss = divmod(int(s['start']), 60)
    cards.append(f'''<div class="card">
  <div class="meta"><span class="no">{i+1:02d}</span><b>{s['t']}</b>
    <span class="tag">{s['src']}</span><span class="lv">{s['lv']}</span>
    <span class="tm">{mm:02d}:{ss:02d} · {s['dur']:.1f}s</span></div>
  <img src="{img}" alt="{s['t']}">
</div>''')

html = '''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<title>s1 · 第 3 章 UDP/TCP 专题 · 分镜总览</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#eef2f7;font-family:"Microsoft YaHei","PingFang SC",system-ui,sans-serif;color:#17212e}
header{padding:34px 44px 18px}
h1{margin:0 0 8px;font-size:30px;letter-spacing:.5px}
.sub{color:#64748b;font-size:15px;line-height:1.7}
.sub b{color:#2563eb}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:22px;padding:10px 44px 60px}
.card{background:#fff;border-radius:16px;box-shadow:0 6px 22px rgba(15,23,42,.08);overflow:hidden;border:1px solid #e2e8f0}
.meta{display:flex;align-items:center;gap:10px;padding:12px 16px;font-size:14px;flex-wrap:wrap}
.no{display:inline-flex;width:28px;height:28px;align-items:center;justify-content:center;border-radius:9px;background:#e8f0fe;color:#2563eb;font-weight:800;font-size:13px}
.meta b{font-size:16px}
.tag{color:#0d9488;background:#d9f5f0;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700}
.lv{color:#b45309;background:#fef3c7;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700}
.tm{margin-left:auto;color:#94a3b8;font-size:12px}
img{display:block;width:100%;border-top:1px solid #eef2f7}
.hint{padding:0 44px 6px;color:#64748b;font-size:13px}
code{background:#e2e8f0;border-radius:5px;padding:1px 6px;font-size:12px}
</style></head><body>
<header>
  <h1>__TITLE__ · 分镜总览</h1>
  <div class="sub">__N__ 个场景 · 总时长 <b>__TOTAL__</b> · __CHARS__ 字口播 · 音色 云希（zh-CN-YunxiNeural，速率 +0%，音高 -10Hz）<br>
  每一帧取「该场景最后一句口播结束 + 2.2 s」的画面，即所有元素均已出现；真实播放时元素随旁白逐句出现。</div>
</header>
<div class="hint">交互预览：打开 <code>animation.html</code> —— 点画面 播放/暂停，点或拖动进度条 跳转，悬停进度条看时间，<code>←</code> <code>→</code> 微调 5 s（Shift 30 s），空格 播放/暂停。</div>
<div class="grid">
__CARDS__
</div></body></html>'''
tot = int(tm['total'])
html = (html.replace('__TITLE__', '%s · %s' % (tm.get('seg', 's1'), tm.get('title', '')))
            .replace('__N__', str(len(tm['scenes'])))
            .replace('__TOTAL__', '%d:%02d' % (tot // 60, tot % 60))
            .replace('__CHARS__', format(nchar, ','))
            .replace('__CARDS__', '\n'.join(cards)))
(HERE / 'preview' / 'index.html').write_text(html, encoding='utf-8')
print('storyboard ok', len(cards))
