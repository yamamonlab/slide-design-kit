"""見本デッキ「注文が集まると、なぜ止まるのか」を作る。

1つの場面を拍（クリック）に分け、1拍＝1枚にして、足された要素だけを動かす（`stage.py`）。
新しいデッキは、このスクリプトを写して中身を入れ替えるのがいちばん早い。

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
import stage as G  # noqa: E402
from stage import Scene, p  # noqa: E402

ROOT = HERE.parents[2]
OUT = ROOT / 'samples' / 'konzatsu' / 'source'
DECK = '注文が集まると、なぜ止まるのか'
FOOT = f'{DECK} ｜ 架空の通販「こもれび堂」を使った例。実在のサービスとは関係ありません'
CHAPTERS = [(1, '1台に<br>人が集まる', 'users'), (2, '台数を増やして<br>分ける', 'split'),
            (3, '少しずつ<br>出す', 'steps'), (4, 'よく見るものは<br>手前に', 'database')]
HOT = ('#FFC9C9', S.ACCENT)     # 受け切れなくなった箱（赤）
D = G.Deck(FOOT)


def fs(n, lh=1.36):
    return f'font-size:{n}px;line-height:{n * lh:.0f}px;'


def server(x, y, w, h, seed, tint, hot=False):
    """サーバーの箱：手描きの箱に、棚の線2本と小さなアイコン。"""
    fill, stroke = HOT if hot else tint
    out = S.box(x, y, w, h, seed=seed, fill=fill, stroke=stroke)
    for k in (1, 2):
        yy = y + h * k / 3
        out += S.line(x + 22, yy, x + w - 22, yy, seed=seed + k, stroke=stroke, sw=2, double=False)
    return out


# ---------- 表紙（着いたときに1度だけ描かれる） ----------
sc = D.add(Scene('cover', None, '', '', aria='棒人間の群れが1台のサーバーに押し寄せる絵'))
sc.bare = True
sc.add(1, '', [p('ct', 96, 250, 960, '注文が集まると、<br>なぜ止まるのか')], 'fade')
sc.add(1, S.underline(100, 512, 780, color=S.CH[1][1], seed=5, sw=7), [], 'draw')
sc.add(1, '', [p('cs', 96, 548, 900, 'セールの日にお店のサイトが止まる理由と、<br>止めないための4つの手')], 'fade')
sc.add(1, server(1500, 380, 240, 290, 31, S.CH[1]) + S.icon('server', 1588, 396, 64, S.CH[1][1]), [p('lb', 1500, 690, 240, 'サーバー')], 'pop')
for k in range(3):
    sc.add(1, S.crowd(1040 + k * 110, 300 + k * 30, 120, 470 - k * 40, 4, fig=96, seed=11 + k), [], 'pop')
for i, (sx, sy) in enumerate([(1380, 330), (1400, 470), (1390, 620), (1370, 740)]):
    sc.add(1, S.curve_arrow(sx, sy, 1490, 440 + i * 56, bend=-0.12 + 0.08 * i, seed=40 + i), [], 'draw')
sc.add(1, '', [p('note l', 96, 1010, 1728, '架空の通販「こもれび堂」を使った例。実在のサービスとは関係ありません')], 'fade')

# ---------- 全体の地図（章の入口ごとに戻る。済みにチェック、次を囲み、そのカードへ寄る） ----------
CW, CHH, CG = 390, 470, 36
MX = 30   # 左右の余白。端のカードを囲む枠（18px外）が図の左右で切れないように


def map_scene(sid, now, msg, first=False):
    """カードを並べ、済みにチェック、いまの章を赤鉛筆の枠で囲み、そのカードへ寄る。
    寄るときは、ほかのカードを消す（寄った姿でカードが画面の端で切れないように）。"""
    sc = D.add(Scene(sid, None, '全体の地図', msg, aria='4つの章のカード'))
    last = 2 if first else 1
    for i, (ch, name, ic) in enumerate(CHAPTERS):
        x = MX + i * (CW + CG)
        tint, deep = S.CH[ch]
        g = S.box(x, 40, CW, CHH, seed=ch * 5, fill=S.SURFACE, wob=2.4)
        g += S.ellipse(x + 66, 106, 32, 32, seed=ch * 7, fill=tint, stroke=deep, sw=4)
        g += S.icon(ic, x + CW / 2 - 70, 300, 140, deep, sw=1.6)
        L = [p('lb', x + 36, 79, 60, str(ch), fs(38)), p('lb l', x + 34, 160, CW - 50, name, fs(40, 1.3))]
        chk = S.check(x + CW - 84, 84, 44, seed=ch, color=deep, sw=6) if ch < now else ''
        if ch == now:
            sc.add(1, g, L, 'pop' if first else None, bb=(x, 40, x + CW, 40 + CHH))
        elif last == 1:
            sc.add(1, g, L, 'out')
            if chk:   # 済みのチェック：描かれてから、カードと一緒に消える
                sc.add(1, G._out(chk, 1.3), [], 'draw' if ch == now - 1 else None)
        else:
            sc.add(1, g, L, 'pop' if first else None, until=last)
            sc.add(last, g, L, 'out')
    x = MX + (now - 1) * (CW + CG)
    sc.add(last, S.box(x - 18, 22, CW + 36, CHH + 36, seed=90 + now, fill='none', stroke=S.ACCENT, sw=6, r=26), [], 'draw', dur=0.6)
    sc.cam_fix[last] = (1.3, x + CW / 2, 40 + CHH / 2)
    sc.cam_delay[last] = 0.9 if first else 1.3
    if not first:
        sc.cam_from = 'translate(0.0px, 0.0px) scale(1.000)'
    return sc


map_scene('map1', 1, '止めないための手は4つ。<span class="em">この順に</span>見ていく', first=True)

# ---------- 1章：人が増え、矢印が増え、箱が赤くなる（カメラが引く） ----------
sc = D.add(Scene('ch1', 1, '1台に人が集まる', 'ふだんは受け切れる1台が、注文の集まる日に<span class="em">受け切れなくなる</span>',
                 cam=True, zoom_max=1.5, pad=(40, 60), aria='少人数なら1台で受け切れ、大勢だと応答が返らなくなる'))
SX, SY = 1230, 190
sc.add(1, '', [], None, bb=(SX, SY, SX + 500, SY + 350))
sc.add(1, S.crowd(760, 170, 250, 300, 3, fig=150, seed=31), [], 'pop', bb=(760, 170, 1010, 470))
sc.add(1, '', [p('lb', 740, 480, 290, 'お客さん')], 'fade', until=2)
sc.add(1, server(SX, SY, 230, 280, 33, S.CH[1]) + S.icon('server', SX + 83, SY + 16, 64, S.CH[1][1]), [p('lb', SX, SY + 290, 230, 'サーバー')], 'pop',
       bb=(SX, SY, SX + 230, SY + 280), until=3)
for i in range(3):
    sc.add(1, S.curve_arrow(1020, 250 + i * 80, SX - 14, 290 + i * 44, bend=-0.08, seed=330 + i), [], 'draw')
sc.add(1, S.check(SX + 250, 300, 60, seed=3, color=S.CH[2][1], sw=6), [p('tx l', SX + 240, 370, 260, '受け切れる')], 'draw', until=2)
sc.add(2, S.crowd(60, 40, 640, 560, 18, fig=110, seed=32), [p('lb', 60, 0, 640, 'セールの日')], 'pop', bb=(60, 0, 700, 600))
for i in range(5):
    sc.add(2, S.curve_arrow(700 + i * 20, 90 + i * 110, SX - 14, 230 + i * 50, bend=-0.14 + i * 0.06, seed=340 + i, sw=2.5), [], 'draw')
sc.add(3, server(SX, SY, 230, 280, 33, S.CH[1], hot=True) + S.icon('server', SX + 83, SY + 16, 64, S.ACCENT),
       [p('lb', SX, SY + 290, 230, 'サーバー')], 'pop', bb=(SX, SY, SX + 230, SY + 280))
sc.add(3, S.scribble(SX + 262, 250, 190, 90, seed=35, color=S.ACCENT, sw=3), [p('tx l', SX + 250, 370, 300, '応答が返らない', 'color:#1F1E1C;')], 'draw',
       bb=(SX + 250, 250, SX + 500, 420))
sc.extra_html = '<p class="note" style="left:96px;top:896px;width:1728px;">人の数はイメージ。1人＝1件の注文ではない</p>'

# ---------- 2章：振り分け役が出て、サーバーが増え、線の上を点が流れる ----------
sc = D.add(Scene('ch2', 2, '台数を増やして分ける', '振り分け役が、注文を<span class="em">複数のサーバーへ分ける</span>',
                 cam=True, zoom_max=1.4, aria='人の群れから振り分け役を通って3台のサーバーに分かれる図'))
sc.add(1, S.crowd(0, 90, 300, 480, 12, fig=96, seed=41), [], 'pop', bb=(0, 90, 300, 570))
sc.add(1, S.box(480, 180, 340, 300, seed=42, fill=S.CH[2][0]) + S.icon('split', 760, 196, 44, S.CH[2][1]) + S.real_slot(555, 290, 190, 120, seed=43),
       [p('lb', 480, 204, 340, '振り分け役'), p('slot', 555, 318, 190, '製品のロゴ<br>（本物を置く）')], 'pop', bb=(480, 180, 820, 480))
for i in range(4):
    sc.add(1, S.curve_arrow(306, 200 + i * 96, 468, 270 + i * 40, bend=-0.08, seed=440 + i, sw=2.5), [], 'draw')
PATHS = []
for k in range(3):
    y = k * 220
    PATHS.append([(834, 330), (1090, y + 95)])
    sc.add(2, server(1110, y, 200, 190, 460 + k, S.CH[2]) + S.icon('server', 1186, y + 8, 48, S.CH[2][1]),
           [p('tx l', 1330, y + 72, 240, f'サーバー{"ABC"[k]}', 'color:#1F1E1C;')], 'pop', bb=(1110, y, 1560, y + 190))
    sc.add(2, S.arrow(PATHS[k], seed=450 + k), [], 'draw')
dots = ''.join(S.flow_dot(PATHS[k], dur=1.5, begin=0.3 + 0.5 * k, color=S.CH[2][1]) for k in range(3))
dots += ''.join(S.flow_dot(PATHS[k], dur=1.5, begin=1.05 + 0.5 * k, color=S.CH[2][1]) for k in range(3))
sc.add(3, dots, [p('note', 420, 506, 460, '注文が、空いている台へ流れる', 'font-size:28px;color:#1F1E1C;')], 'fade', bb=(420, 506, 880, 546))

map_scene('map2', 3, '分けたあとは、新しい版の出し方と、<span class="em">置き場所の工夫</span>')

# ---------- 3章：先の段を破線で置いておき、1段ずつ濃くする ----------
sc = D.add(Scene('ch3', 3, '少しずつ出す', '新しい版は、<span class="em">一部の人から順に</span>出す', aria='5%から100%へ段階的に広げる流れ'))
STEPS = [('5%', 1), ('25%', 3), ('50%', 6), ('100%', 12)]
for i, (lab, n_) in enumerate(STEPS):
    x, st = i * 444, i + 1
    if i > 0:
        sc.add(1, S.box(x, 20, 360, 140, seed=600 + i, fill='none', stroke=S.MID, sw=2.5, dash='12 10'),
               [p('lb mute', x, 54, 360, lab, fs(52, 1.2))], 'fade', until=st)
        sc.add(st, S.arrow([(x - 72, 90), (x - 12, 90)], seed=610 + i), [], 'draw')
    sc.add(st, S.box(x, 20, 360, 140, seed=600 + i, fill=S.CH[3][0]), [p('lb', x, 54, 360, lab, fs(52, 1.2))], 'pop')
    fig = 150 if n_ == 1 else (110 if n_ <= 6 else 84)
    sc.add(st, S.crowd(x + (105 if n_ == 1 else 10), 220, 150 if n_ == 1 else 340, 170 if n_ == 1 else 340, n_, fig=fig, seed=620 + i), [], 'pop')
sc.add(1, '', [p('tx l', 0, 420, 400, 'まず一部の人だけ。<br>困りごとが出たら戻す', 'color:#1F1E1C;')], 'fade', until=2)
sc.extra_html = '<p class="note" style="left:96px;top:896px;width:1728px;">割合は例</p>'

# ---------- 4章：流れを左から1つずつ。焦点の箱だけ赤鉛筆で囲む ----------
sc = D.add(Scene('ch4', 4, 'よく見るものは手前に', '同じものは、<span class="em">手前の置き場</span>から返す', cam=True, zoom_max=1.3,
                 aria='お店のサイトが手前の置き場から返し、ないときだけデータベースを見る流れ'))
sc.add(1, S.crowd(0, 220, 190, 320, 4, fig=120, seed=71), [], 'pop', bb=(0, 220, 190, 540))
sc.add(1, S.arrow([(206, 380), (330, 380)], seed=72), [], 'draw')
sc.add(1, S.box(350, 270, 310, 220, seed=73, fill=S.SURFACE), [p('lb', 350, 350, 310, 'お店のサイト')], 'pop', bb=(350, 270, 660, 490))
sc.add(1, S.box(250, 20, 560, 150, seed=80, fill=S.SURFACE, r=24) + S.avatar(890, 96, r=62, seed=79),
       [p('tx', 250, 48, 560, '店長（架空）：トップページは<br>毎回同じなのに、毎回作っている', 'color:#1F1E1C;')], 'pop', bb=(250, 20, 960, 170))
sc.add(2, S.arrow([(676, 380), (796, 380)], seed=74), [], 'draw')
sc.add(2, S.box(816, 240, 390, 280, seed=75, fill=S.CH[4][0]) + S.icon('box', 1140, 256, 48, S.CH[4][1]) + S.real_slot(916, 340, 190, 110, seed=76),
       [p('lb', 816, 262, 390, '手前の置き場'), p('slot', 916, 364, 190, '製品のロゴ<br>（本物を置く）'),
        p('note', 786, 572, 450, '例：トップページ・人気の商品', 'color:#3B3936;')], 'pop')
sc.add(2, S.circle_mark(800, 224, 422, 312, seed=85), [], 'draw', dur=0.6, bb=(784, 210, 1238, 610))
sc.add(3, S.arrow([(1222, 380), (1344, 380)], seed=77, stroke=S.MID, dash='10 9'), [], 'fade')
sc.add(3, S.box(1364, 260, 320, 240, seed=78, fill=S.SUNK, stroke=S.MID, sw=2.5) + S.icon('database', 1500, 276, 48, S.MID),
       [p('lb', 1364, 350, 320, 'データベース'), p('note', 1364, 512, 320, 'ないときだけ見に行く', 'color:#3B3936;')], 'pop', bb=(1364, 260, 1684, 548))

# ---------- まとめ：前の考えを消してから、4つを並べる ----------
sc = D.add(Scene('matome', None, 'まとめ', '分けて、少しずつ、<span class="em">手前に置く</span>', aria='前の考えを取り消し線で消し、4つの手を並べたまとめ'))
sc.add(1, S.box(0, 0, 1728, 170, seed=801, fill=S.SUNK, stroke=S.MID, sw=2.5),
       [p('lb l mute', 60, 26, 900, '前の考え', fs(32)), p('lb l', 60, 82, 1000, '全部を1台で受ければいい', fs(44, 1.3))], 'pop')
sc.add(1, S.strike(60, 114, 540, seed=802, sw=6), [], 'draw', dur=0.5)
SAY = ['注文の集まる日に、1台では受け切れない', '振り分け役が、複数のサーバーへ分ける', '新しい版は、一部の人から順に出す', '同じものは、手前の置き場から返す']
for i, (ch, name, ic) in enumerate(CHAPTERS):
    y = 220 + i * 108
    tint, deep = S.CH[ch]
    sc.add(2, S.ellipse(38, y + 36, 30, 30, seed=ch * 7, fill=tint, stroke=deep, sw=4) + S.icon(ic, 1560, y + 12, 48, deep),
           [p('lb', 8, y + 13, 60, str(ch), fs(34)), p('lb l', 100, y + 10, 600, name.replace('<br>', ''), fs(38)),
            p('tx l', 720, y + 14, 820, SAY[i], 'color:#1F1E1C;')], 'pop')
    sc.add(2, S.check(1640, y + 10, 46, seed=900 + i, color=deep, sw=6), [], 'draw')

# ---------- 書き出す ----------
D.build()
if OUT.exists():
    shutil.rmtree(OUT)
(OUT / 'slides').mkdir(parents=True)
for k in D.order:
    (OUT / 'slides' / f'{k}.html').write_text(D.files[k], encoding='utf-8')
(OUT / 'deck.css').write_text((HERE / 'deck.css').read_text(encoding='utf-8') + '/* この資料のカメラ（場面ごと） */\n' + D.css, encoding='utf-8')
f = D.first_of
FONTS = '../../../design-systems/rakugaki/fonts/'
deck = {
    'v': 5, 'createdOnFiles': {'v': 1, 'at': '2026-12-16T02:00:00Z'}, 'lists': 'css',
    'format': {'v': 1, 'shared': ['project/deck.css']},
    'title': f'{DECK}（架空の通販の例）', 'cover': 'cover', 'order': D.order,
    'sections': {'s1': {'description': '表紙と全体の地図', 'start': 'cover'},
                 's2': {'description': '1章・2章', 'start': f['ch1']},
                 's3': {'description': '3章・4章とまとめ', 'start': f['map2']}},
    # 手書きの書体2つは fonts/ のファイルをデッキに上げ、src を上げた先に差し替える（slides.md「書体」）
    'faces': {
        'excalifont': {'family': 'Excalifont', 'src': FONTS + 'Excalifont-Regular.woff2'},
        'kosefont-jp': {'family': 'Kosefont JP', 'src': FONTS + 'KosefontJP-jis.woff2'},
        'zen-maru-gothic': {'family': 'Zen Maru Gothic', 'href': 'https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap'},
    },
    'designSystems': [{'title': 'らくがき図解スライド', 'namespace': 'rakugaki', 'path': '../../../design-systems/rakugaki/'}],
}
(OUT / 'deck.json').write_text(json.dumps(deck, ensure_ascii=False) + '\n', encoding='utf-8')
for k in D.order:
    s = D.files[k]
    assert s.count('<p ') + s.count('<svg ') + s.count('<img ') < 60, k
