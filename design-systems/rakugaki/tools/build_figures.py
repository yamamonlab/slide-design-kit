"""図解の型の見本（スライド共通の土台の「図とグラフ」を、らくがき図解で組んだもの）を作る。

使い方: python3 design-systems/rakugaki/tools/build_figures.py
出力: design-systems/rakugaki/figures/source/（deck.json・deck.css・slides/*.html）
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import figures as F  # noqa: E402
import sketch as S  # noqa: E402
import stage as G  # noqa: E402
from stage import Scene, p  # noqa: E402

OUT = HERE.parent / 'figures' / 'source'
D = G.Deck('図解の型の見本 ｜ 題材（架空の通販「こもれび堂」）と数字はすべて例。実在のサービスとは関係ありません')
NOTE = '<p class="note" style="left:96px;top:896px;width:1728px;">{}</p>'

sc = D.add(Scene('nodes', None, '箱の意味', '箱の見た目は6つ。<span class="em">色だけにせず、語を添える</span>', aria='ふつう・焦点・AI・置き場・外部・未確定の6つの箱'))
KINDS = [('normal', 'ふつう', '工程・部品'), ('focus', '焦点', '一番見てほしい所。<br>2つまで'), ('ai', 'AI', 'AIが担う工程'),
         ('store', '置き場', 'データ・ナレッジ'), ('external', '外部', '外部サービス・<br>他部署'), ('tbd', '未確定', '任意・将来・<br>選ばない案')]
for i, (k, lab, use) in enumerate(KINDS):
    x, y = (i % 3) * 592, (i // 3) * 320
    sc.add(1, F.node(x, y + 10, 544, 150, k, 3, seed=10 + i), [p('lb', x, y + 56, 544, lab), p('tx', x, y + 180, 544, use, F.fs(30) + 'color:#1F1E1C;')], 'pop')

sc = D.add(Scene('flow', 1, '流れ', '手順は左から右へ。<span class="em">話す順に1つずつ</span>出す', aria='お客さんの注文が、サイト、在庫、発送へ進む流れ'))
F.flow(sc, [('お客さん', '注文する'), ('お店のサイト', '受け付ける'), ('在庫', '確かめる'), ('配送会社', '外部・届ける')], ch=1, kinds={2: 'store', 3: 'external'})

sc = D.add(Scene('stage', 2, '段階の流れ', '数字は箱の中に大きく。<span class="em">速さを決める段</span>を最後に囲む', aria='見に来た人から届いた人までの4段階の数字'))
F.stage_flow(sc, [('見に来た', '1,000', '人'), ('かごに入れた', '200', '人'), ('注文した', '80', '人'), ('届いた', '78', '人')],
             bottleneck=1, note='ここで8割が離れる', ch=2)
sc.extra_html = NOTE.format('数字は例')

sc = D.add(Scene('bars', 3, '棒グラフ', '差は、<span class="em">破線と赤鉛筆の矢印</span>で見せる', aria='ふだん・週末・セールの日の1時間あたりの注文数'))
F.bars(sc, [('ふだんの日', 120), ('週末', 180), ('セールの日', 960)], compare=(0, 2, 'ふだんの<br>8倍'), unit='件', ch=3)
sc.extra_html = NOTE.format('1時間あたりの注文数（例）。8倍は当資料の計算')

sc = D.add(Scene('water', 4, '滝グラフ', '出入りは1本ずつ。<span class="em">残りを最後に</span>', aria='受けられる注文の数の出入り'))
F.waterfall(sc, [('1台', 300, 'in'), ('2台足す', 600, 'in'), ('1台が故障', -300, 'out'), ('受けられる数', 0, 'net')], unit='件', ch=4)
sc.extra_html = NOTE.format('1時間に受けられる注文の数（例）')

sc = D.add(Scene('contrast', 1, '対比', '2つを同じ構成で並べ、<span class="em">推す側</span>だけ色をつける', aria='1台を大きくする案と、台数を増やす案の対比'))
F.contrast(sc, ('1台を大きくする', ['すぐできる', '大きさに限りがある', '止まると全部止まる']),
           ('台数を増やす（推す案）', ['振り分け役が要る', '足せば受けられる', '1台止まっても続く']), ch=1, pick='right')

sc = D.add(Scene('tree', 5, 'ツリー', '理由を分ける。<span class="em">枝ごとに1つずつ</span>出す', aria='サイトが止まる理由を3つに分けた図'))
F.tree(sc, 'サイトが止まる', [('人が集まる', ['セール', 'テレビで紹介']), ('新しい版の不具合', ['全員に一度に出す']), ('同じものを毎回作る', ['トップページ', '人気の商品'])], ch=5)

sc = D.add(Scene('tiles', 3, '数字のタイル', '見ておく数字を並べ、<span class="em">最初に見る1つ</span>を囲む', aria='見ておく数字6つのタイル'))
F.tiles(sc, [('1時間の注文', '960件', 'セールの日の山'), ('応答の時間', '3秒', 'これを超えると離れる'), ('動いている台', '3台', '1台止まっても続く'),
             ('新しい版', '5%', 'まず一部の人だけ'), ('手前から返す', '7割', 'トップと人気の商品'), ('戻すまで', '10分', '困りごとが出たら')], ch=3, focus=1)
sc.extra_html = NOTE.format('数字はすべて例')

sc = D.add(Scene('kpi', 4, '主要指標', '数字は1つだけ大きく。<span class="em">何と比べたか</span>を必ず添える', aria='セールの日の1時間あたりの注文数'))
F.kpi(sc, 'セールの日の、1時間の注文', '960', '件', 'ふだんの日（120件）の8倍', ch=4)
sc.extra_html = NOTE.format('数字は例。8倍は当資料の計算')

D.build()
if OUT.exists():
    shutil.rmtree(OUT)
(OUT / 'slides').mkdir(parents=True)
for k in D.order:
    (OUT / 'slides' / f'{k}.html').write_text(D.files[k], encoding='utf-8')
(OUT / 'deck.css').write_text((HERE / 'deck.css').read_text(encoding='utf-8') + '/* この資料のカメラ（場面ごと） */\n' + D.css, encoding='utf-8')
deck = {
    'v': 5, 'createdOnFiles': {'v': 1, 'at': '2026-12-16T05:00:00Z'}, 'lists': 'css',
    'format': {'v': 1, 'shared': ['project/deck.css']},
    'title': '図解の型の見本（らくがき図解スライド）', 'cover': D.order[0], 'order': D.order,
    'sections': {'s1': {'description': '箱の意味と、図の型', 'start': D.order[0]}},
    'faces': {
        'excalifont': {'family': 'Excalifont', 'src': '../../fonts/Excalifont-Regular.woff2'},
        'kosefont-jp': {'family': 'Kosefont JP', 'src': '../../fonts/KosefontJP-jis.woff2'},
        'zen-maru-gothic': {'family': 'Zen Maru Gothic', 'href': 'https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap'},
    },
    'designSystems': [{'title': 'らくがき図解スライド', 'namespace': 'rakugaki', 'path': '../../'}],
}
(OUT / 'deck.json').write_text(json.dumps(deck, ensure_ascii=False) + '\n', encoding='utf-8')
