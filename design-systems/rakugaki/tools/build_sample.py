"""見本デッキ「注文が集まると、なぜ止まるのか」を作る。

使い方: python3 design-systems/rakugaki/tools/build_sample.py
出力: samples/konzatsu/source/（deck.json・deck.css・slides/*.html）
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sketch as S  # noqa: E402

ROOT = HERE.parents[2]
OUT = ROOT / 'samples' / 'konzatsu' / 'source'
DECK = '注文が集まると、なぜ止まるのか'
FOOT = f'{DECK} ｜ 架空の通販「こもれび堂」を使った例。実在のサービスとは関係ありません'
TOTAL = 8
CHAPTERS = [(1, '1台に人が集まる'), (2, '台数を増やして分ける'), (3, '少しずつ出す'), (4, 'よく見るものは手前に')]


def p(cls, x, y, w, text, style=''):
    return f'<p class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;{style}">{text}</p>'


def head(ch, title, msg):
    """ch=None は章に属さない枚（全体の地図・まとめ）：番号の丸を出さず、下線は墨。"""
    deep = S.CH[ch][1] if ch else S.INK
    w = len(title) * 52 + 12
    left = 192 if ch else 96
    ul = S.svg(w + 8, 20, S.underline(4, 10, w, color=deep, seed=(ch or 9) * 3, sw=5), style=f'left:{left}px;top:140px;')
    no = ''
    if ch:
        num = S.svg(72, 72, S.ellipse(36, 36, 31, 31, seed=ch * 7, fill=S.CH[ch][0], stroke=deep, sw=4))
        no = f'<div class="no">{num}<p>{ch}</p></div>'
    return (f'<div class="hd">{no}<h2>{title}</h2></div>'
            f'{ul.replace("<svg ", "<svg class=\"ul\" ", 1)}'
            f'<p class="msg">{msg}</p>')


def foot(n):
    return f'<p class="ft">{FOOT}</p><p class="pg">{n} / {TOTAL}</p>'


def fig(body_svg, labels, label):
    return f'<div class="fig">{S.svg(1728, 660, body_svg, label=label)}{"".join(labels)}</div>'


def server(x, y, w, h, seed, fill):
    """サーバーの箱：手描きの箱に、棚の線2本。"""
    out = S.box(x, y, w, h, seed=seed, fill=fill)
    for k in (1, 2):
        yy = y + h * k / 3
        out += S.line(x + 24, yy, x + w - 24, yy, seed=seed + k, sw=2.5, double=False)
    return out


def section(sid, inner, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<section id="{sid}"{c}>\n{inner}\n</section>\n'


slides = {}

# 1 表紙
b = S.crowd(1010, 150, 330, 470, 14, fig=86, seed=11)
b += server(1460, 300, 220, 260, 31, S.CH[1][0])
for i, (sx, sy) in enumerate([(1300, 250), (1320, 380), (1310, 520), (1250, 600)]):
    b += S.curve_arrow(sx, sy, 1450, 360 + i * 50, bend=-0.12 + 0.08 * i, seed=40 + i)
cover = (f'<svg aria-label="棒人間の群れが1台のサーバーに押し寄せる絵" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0px;top:0px;">{b}'
         f'{S.underline(100, 548, 760, color=S.CH[1][1], seed=5, sw=6)}</svg>'
         f'<p class="ct">注文が集まると、<br>なぜ止まるのか</p>'
         f'<p class="cs">セールの日にお店のサイトが止まる理由と、<br>止めないための4つの手</p>'
         f'<p class="lb" style="left:1460px;top:580px;width:220px;">サーバー</p>'
         f'<p class="ft">架空の通販「こもれび堂」を使った例。実在のサービスとは関係ありません</p>')
slides['cover'] = section('cover', cover)


# 2・5 全体の地図
def chapter_map(n, done, now, msg):
    b, labels = '', []
    w, h, gap = 402, 470, 40
    for i, (ch, name) in enumerate(CHAPTERS):
        x = i * (w + gap)
        tint, deep = S.CH[ch]
        state = 'done' if ch in done else ('now' if ch == now else ('next' if now else 'all'))
        if state == 'next':
            b += S.box(x, 60, w, h, seed=ch * 5, fill='none', stroke=S.MID, sw=2.5, dash='12 10')
        elif state == 'done':
            b += S.box(x, 60, w, h, seed=ch * 5, fill=S.SUNK, stroke=S.MID, sw=2.5)
        else:
            b += S.box(x, 60, w, h, seed=ch * 5, fill=S.SURFACE, stroke=S.ACCENT if state == 'now' else S.INK, sw=4 if state == 'now' else 3)
        faded = state in ('done', 'next')
        b += S.ellipse(x + 64, 124, 30, 30, seed=ch * 7, fill=tint if not faded else S.SUNK, stroke=deep if not faded else S.MID, sw=4)
        labels.append(p('lb' + (' mute' if faded else ''), x + 34, 103, 60, str(ch), 'font-size:34px;'))
        labels.append(p('lb l' + (' mute' if faded else ''), x + 36, 200, w - 60, name, 'font-size:32px;line-height:48px;'))
        # 小さな絵
        cx, cy = x + w / 2, 420
        stroke = S.MID if faded else S.INK
        if ch == 1:
            b += S.crowd(x + 50, 330, 190, 150, 6, fig=56, seed=61) if not faded else ''
            b += server(x + 270, 350, 90, 120, 62, tint if not faded else S.SUNK)
        elif ch == 2:
            for k in range(3):
                b += server(x + 50 + k * 110, 350, 80, 110, 70 + k, tint if not faded else S.SUNK)
        elif ch == 3:
            for k, n_ in enumerate([1, 3, 6]):
                b += S.box(x + 40 + k * 112, 360, 96, 96, seed=80 + k, fill=(tint if k == 0 else 'none') if not faded else 'none', stroke=stroke if k == 0 else S.MID, sw=2.5, dash=None if k == 0 else '8 7')
        else:
            b += S.box(x + 40, 370, 120, 90, seed=90, fill=tint if not faded else S.SUNK, stroke=stroke, sw=2.5)
            b += S.arrow([(x + 170, 415), (x + 222, 415)], seed=91, stroke=stroke, sw=2.5)
            b += S.box(x + 232, 370, 130, 90, seed=92, fill=S.SURFACE if not faded else S.SUNK, stroke=stroke, sw=2.5)
        if state == 'done':
            b += S.check(x + w - 72, 92, 40, seed=ch, color=S.INK)
        if state == 'now':
            labels.append(p('note', x, 548, w, 'いまここ', 'color:#C23A22;font-weight:700;'))
    return section(f'map{n}', head(None, '全体の地図', msg) + fig(b, labels, '4つの章のカード') + foot(n))


slides['map1'] = chapter_map(2, [], None, '止めないための手は4つ。この順に見ていく')
slides['map2'] = chapter_map(5, [1, 2], 3, '分けたあとは、新しい版の出し方と、置き場所の工夫')

# 3 1章
b, L = '', []
b += S.box(0, 0, 820, 590, seed=301, fill='none', stroke=S.SOFT, sw=2)
b += S.box(908, 0, 820, 590, seed=302, fill='none', stroke=S.SOFT, sw=2)
L.append(p('lb', 0, 24, 820, 'ふだんの日'))
L.append(p('lb', 908, 24, 820, 'セールの日'))
b += S.crowd(60, 170, 260, 260, 3, fig=110, seed=31)
b += server(520, 200, 200, 240, 33, S.CH[1][0])
for i in range(3):
    b += S.curve_arrow(320, 240 + i * 70, 505, 280 + i * 40, bend=-0.08, seed=330 + i)
b += S.check(590, 470, 60, seed=3, color=S.INK)
L.append(p('tx', 470, 530, 300, '受け切れる'))
b += S.crowd(940, 100, 400, 450, 20, fig=86, seed=32)
b += server(1440, 200, 200, 240, 34, S.CH[1][0])
for i in range(5):
    b += S.curve_arrow(1330, 170 + i * 85, 1425, 250 + i * 34, bend=-0.1 + i * 0.04, seed=340 + i, sw=2.5)
b += S.scribble(1460, 470, 170, 60, seed=35, color=S.INK, sw=3)
L.append(p('tx', 1390, 530, 300, '応答が返らない'))
L.append(p('note', 0, 616, 1728, '人の数はイメージ。1人＝1件の注文ではない'))
slides['ch1'] = section('ch1', head(1, '1台に人が集まる', 'ふだんは受け切れる1台が、注文の集まる日に<span class="em">受け切れなくなる</span>')
                        + fig(b, L, '少人数なら1台で受け切れ、大勢だと応答が返らない対比') + foot(3))

# 4 2章
b, L = '', []
b += S.crowd(0, 100, 300, 460, 15, fig=80, seed=41)
b += S.box(470, 190, 330, 280, seed=42, fill=S.CH[2][0])
L.append(p('lb', 470, 214, 330, '振り分け役'))
b += S.real_slot(540, 290, 190, 120, seed=43)
L.append(p('slot', 540, 318, 190, '製品のロゴ<br>（本物を置く）'))
for i in range(4):
    b += S.curve_arrow(300, 200 + i * 100, 460, 270 + i * 40, bend=-0.08, seed=440 + i, sw=2.5)
for k in range(3):
    y = 0 + k * 200
    b += S.arrow([(810, 330), (1010, y + 85)], seed=450 + k)
    b += server(1030, y, 190, 170, 460 + k, S.CH[2][0])
    b += S.crowd(1260, y, 230, 170, 5, fig=64, seed=470 + k)
    L.append(p('tx l', 1510, y + 64, 220, f'サーバー{["A", "B", "C"][k]}'))
L.append(p('note', 0, 616, 1728, '振り分け役（ロードバランサー）は、製品を使うことが多い。使う製品が決まっていれば、その公式のロゴを箱の中に置く'))
slides['ch2'] = section('ch2', head(2, '台数を増やして分ける', '振り分け役が、注文を<span class="em">複数のサーバーへ分ける</span>')
                        + fig(b, L, '人の群れから振り分け役を通って3台のサーバーに分かれる図') + foot(4))

# 6 3章
b, L = '', []
steps = [('5%', 1), ('25%', 3), ('50%', 6), ('100%', 12)]
for i, (lab, n_) in enumerate(steps):
    x = i * 444
    on = i == 0
    b += S.box(x, 30, 360, 130, seed=600 + i, fill=S.CH[3][0] if on else 'none', stroke=S.INK if on else S.MID, sw=3 if on else 2.5, dash=None if on else '12 10')
    L.append(p('lb' + ('' if on else ' mute'), x, 64, 360, lab, 'font-size:48px;line-height:60px;'))
    if i < 3:
        b += S.arrow([(x + 372, 95), (x + 432, 95)], seed=610 + i, stroke=S.INK if on else S.MID)
    if on:
        b += S.crowd(x + 130, 210, 100, 120, n_, fig=100, seed=620 + i)
    else:
        b += f'<g opacity="0.38">{S.crowd(x + 20, 210, 320, 340, n_, fig=80 if n_ < 10 else 70, seed=620 + i)}</g>'
L.append(p('tx', 0, 350, 360, 'まず一部の人だけ'))
L.append(p('tx', 0, 394, 360, '困りごとが出たら戻す'))
L.append(p('note', 0, 600, 1728, '割合は例。いま話している段だけ色をつけ、先の段は薄く置いておく'))
slides['ch3'] = section('ch3', head(3, '少しずつ出す', '新しい版は、<span class="em">一部の人から順に</span>出す')
                        + fig(b, L, '5%から100%へ段階的に広げる流れ') + foot(6))

# 7 4章
b, L = '', []
b += S.crowd(0, 210, 180, 300, 4, fig=100, seed=71)
b += S.arrow([(200, 360), (330, 360)], seed=72)
b += S.box(350, 260, 300, 200, seed=73, fill=S.SURFACE)
L.append(p('lb', 350, 330, 300, 'お店のサイト'))
b += S.arrow([(665, 360), (790, 360)], seed=74)
b += S.box(810, 220, 380, 280, seed=75, fill=S.CH[4][0], stroke=S.ACCENT, sw=4)
L.append(p('lb', 810, 244, 380, '手前の置き場'))
b += S.real_slot(905, 320, 190, 110, seed=76)
L.append(p('slot', 905, 344, 190, '製品のロゴ<br>（本物を置く）'))
L.append(p('note', 810, 512, 380, '例：トップページ・人気の商品'))
b += S.arrow([(1205, 360), (1330, 360)], seed=77, stroke=S.MID, dash='10 9')
b += S.box(1350, 240, 300, 240, seed=78, fill=S.SUNK, stroke=S.MID, sw=2.5)
L.append(p('lb mute', 1350, 330, 300, 'データベース'))
L.append(p('note', 1350, 492, 300, 'ないときだけ見に行く'))
b += S.avatar(1600, 90, r=60, seed=79)
b += S.box(1060, 30, 470, 120, seed=80, fill=S.SURFACE, r=24)
b += S.line(1530, 90, 1546, 92, seed=81, double=False)
L.append(p('tx', 1060, 50, 470, '店長（架空）：トップページは<br>毎回同じなのに、毎回作っている'))
slides['ch4'] = section('ch4', head(4, 'よく見るものは手前に', '同じものは、<span class="em">手前の置き場</span>から返す')
                        + fig(b, L, 'お店のサイトが手前の置き場から返し、ないときだけデータベースを見る流れ') + foot(7))

# 8 まとめ
b, L = '', []
b += S.box(0, 0, 1728, 170, seed=801, fill=S.SUNK, stroke=S.MID, sw=2.5)
L.append(p('lb l mute', 60, 32, 900, '前の考え'))
L.append(p('lb l', 60, 88, 1000, '全部を1台で受ければいい', 'font-size:40px;line-height:52px;'))
b += S.strike(60, 116, 500, seed=802)
for i, (ch, name) in enumerate(CHAPTERS):
    y = 230 + i * 104
    tint, deep = S.CH[ch]
    b += S.ellipse(36, y + 34, 28, 28, seed=ch * 7, fill=tint, stroke=deep, sw=4)
    L.append(p('lb', 6, y + 13, 60, str(ch), 'font-size:32px;'))
    L.append(p('lb l', 100, y + 12, 560, name, 'font-size:34px;line-height:44px;'))
    L.append(p('tx l', 680, y + 14, 1040, ['注文の集まる日に、1台では受け切れない', '振り分け役が、複数のサーバーへ分ける', '新しい版は、一部の人から順に出す', '同じものは、手前の置き場から返す'][i]))
    b += S.check(1620, y + 10, 44, seed=900 + i)
slides['matome'] = section('matome', head(None, 'まとめ', '分けて、少しずつ、手前に置く')
                           + fig(b, L, '前の考えを取り消し線で消し、4つの手を並べたまとめ') + foot(8))

order = ['cover', 'map1', 'ch1', 'ch2', 'map2', 'ch3', 'ch4', 'matome']
assert len(order) == TOTAL

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / 'slides').mkdir(parents=True)
for k in order:
    (OUT / 'slides' / f'{k}.html').write_text(slides[k], encoding='utf-8')
shutil.copy(HERE / 'deck.css', OUT / 'deck.css')
deck = {
    'v': 5, 'createdOnFiles': {'v': 1, 'at': '2026-12-16T02:00:00Z'}, 'lists': 'css',
    'format': {'v': 1, 'shared': ['project/deck.css']},
    'title': f'{DECK}（架空の通販の例）', 'cover': 'cover', 'order': order,
    'sections': {'s1': {'description': '表紙と全体の地図', 'start': 'cover'},
                 's2': {'description': '1章・2章', 'start': 'ch1'},
                 's3': {'description': '3章・4章とまとめ', 'start': 'map2'}},
    'faces': {
        'klee-one': {'family': 'Klee One', 'href': 'https://fonts.googleapis.com/css2?family=Klee+One:wght@400;600&display=swap'},
        'zen-maru-gothic': {'family': 'Zen Maru Gothic', 'href': 'https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap'},
    },
    'designSystems': [{'title': 'らくがき図解スライド', 'namespace': 'rakugaki', 'path': '../../../design-systems/rakugaki/'}],
}
(OUT / 'deck.json').write_text(json.dumps(deck, ensure_ascii=False) + '\n', encoding='utf-8')
print('wrote', OUT)
