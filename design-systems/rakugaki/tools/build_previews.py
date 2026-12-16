"""部品の見本（components/*/preview.html）を作る。使い方: python3 design-systems/rakugaki/tools/build_previews.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sketch as S  # noqa: E402

COMP = HERE.parent / 'components'
HEAD = '''<!-- @dsCard group="{group}" height={h} -->
<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><title>{name}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap">
<style>
@font-face{{font-family:'Excalifont';src:url(../../fonts/Excalifont-Regular.woff2) format('woff2');}}
@font-face{{font-family:'Kosefont JP';src:url(../../fonts/KosefontJP-jis.woff2) format('woff2');}}
html,body{{margin:0;background:var(--ground,#fcfbf8);font-family:var(--font-sans);}}
.c{{position:relative;width:{w}px;height:{ch}px;margin:12px;}}
.c svg{{position:absolute;left:0;top:0;}}
.lb{{position:absolute;margin:0;font-family:var(--font-hand);font-weight:400;font-size:17px;line-height:22px;color:var(--ink);text-align:center;}}
.n{{position:absolute;margin:0;font-size:12px;line-height:16px;color:var(--ink-3);text-align:center;}}
</style></head><body>
<div class="c">{svg}{labels}</div>
</body></html>
'''


def lb(x, y, w, t, cls='lb', st=''):
    return f'<p class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;{st}">{t}</p>'


def write(name, group, w, h, body, labels):
    (COMP / name).mkdir(parents=True, exist_ok=True)
    html = HEAD.format(group=group, h=h + 24, name=name, w=w, ch=h, svg=S.svg(w, h, body), labels=''.join(labels))
    (COMP / name / 'preview.html').write_text(html, encoding='utf-8')


# SketchBox：箱・矢印・章の見出し
b = S.box(10, 40, 150, 90, seed=1, sw=2) + S.arrow([(170, 85), (230, 85)], seed=2, sw=2, head=10)
b += S.box(240, 40, 150, 90, seed=3, fill=S.CH[2][0], sw=2) + S.icon('split', 362, 46, 20, S.CH[2][1]) + S.arrow([(400, 85), (460, 85)], seed=4, sw=2, head=10, stroke=S.MID, dash='6 5')
b += S.box(470, 40, 150, 90, seed=5, fill='none', stroke=S.MID, sw=1.6, dash='7 6')
b += S.ellipse(24, 175, 14, 14, seed=6, fill=S.CH[1][0], stroke=S.CH[1][1], sw=2.5) + S.underline(48, 192, 150, color=S.CH[1][1], seed=7, sw=3)
L = [lb(10, 74, 150, '処理'), lb(240, 74, 150, '章の色の箱'), lb(470, 74, 150, '先の段', 'lb', 'color:var(--ink-3)'),
     lb(10, 166, 30, '1', 'lb', 'font-size:14px'), lb(48, 162, 200, '章の見出し', 'lb', 'text-align:left;font-size:18px'),
     lb(260, 166, 360, '細い線を2度なぞる。章の色の箱は、枠も同じ色の濃いほう', 'n', 'text-align:left')]
write('SketchBox', '図', 640, 210, b, L)

# StickFigure：4姿勢と群れ、似顔の丸枠
b = ''.join(S.stick(40 + i * 70, 120, 90, pose, seed=10 + i, sw=2) for i, pose in enumerate(S.POSES))
b += S.crowd(320, 20, 170, 100, 8, fig=46, seed=20)
b += S.avatar(570, 70, r=42, seed=30)
L = [lb(0, 140, 300, '立つ・歩く・手を挙げる・座る', 'n'), lb(320, 140, 170, '人数で量を見せる', 'n'),
     lb(500, 140, 140, '名前のある人は丸枠', 'n')]
write('StickFigure', '人', 640, 170, b, L)

# RealAsset：本物を置く場所
b = S.box(10, 20, 190, 140, seed=40, fill=S.CH[4][0], sw=2) + S.real_slot(45, 60, 120, 70, seed=41)
b += S.box(230, 20, 190, 140, seed=42, fill=S.SURFACE, sw=2) + S.real_slot(245, 34, 160, 112, seed=43)
b += f'<rect x="352" y="38" width="48" height="16" rx="3" fill="{S.SURFACE}" stroke="{S.MID}"/>'
b += S.box(450, 20, 180, 140, seed=44, fill=S.SURFACE, sw=2) + S.real_slot(462, 50, 156, 98, seed=45)
L = [lb(10, 28, 190, 'キャッシュ', 'lb', 'font-size:14px'), lb(45, 78, 120, '公式ロゴ', 'n'),
     lb(245, 80, 160, '写真・報道の画面', 'n'), lb(352, 39, 48, '出典', 'n', 'font-size:10px;line-height:14px'),
     lb(450, 28, 180, '画面の録画', 'lb', 'font-size:14px'), lb(462, 90, 156, '本物の画面', 'n'),
     lb(0, 168, 640, '本物は手描きの箱の中か横に、ラベルとして置く。1枚に3つまで', 'n')]
write('RealAsset', '本物', 640, 190, b, L)

# ChapterMap：全体の地図
b = ''
ICN = ['users', 'split', 'steps', 'database']
for i in range(4):
    x = 14 + i * 155
    tint, deep = S.CH[i + 1]
    b += S.box(x, 24, 136, 126, seed=50 + i, fill=S.SURFACE, sw=1.8, wob=1.2)
    b += S.ellipse(x + 22, 46, 12, 12, seed=60 + i, fill=tint, stroke=deep, sw=2)
    b += S.icon(ICN[i], x + 48, 84, 40, deep, sw=1.6)
    if i < 2:
        b += S.check(x + 104, 34, 18, seed=i, color=deep, sw=3)
b += S.ellipse(14 + 2 * 155 + 68, 87, 78, 74, seed=93, stroke=S.ACCENT, sw=3, passes=1, open_gap=0.1)
L = [lb(14 + i * 155 + 12, 35, 20, str(i + 1), 'lb', 'font-size:13px') for i in range(4)]
L += [lb(14 + i * 155, 56, 136, t) for i, t in enumerate(['済み', '済み', 'いまの章', 'これから'])]
L.append(lb(0, 166, 640, '章の切れ目ごとに同じ地図に戻る。済みにチェック、いまの章を囲んで、そのカードへ寄る', 'n'))
write('ChapterMap', '進み方', 640, 186, b, L)

# HandMark：手描きの強調
b = S.marker(10, 40, 130, 14, seed=70) + S.circle_mark(190, 26, 110, 28, seed=71) + S.strike(360, 40, 110, seed=72, sw=3) + S.scribble(520, 18, 100, 44, seed=73, sw=2)
L = [lb(10, 26, 130, '蛍光ペン'), lb(190, 26, 110, '囲む'), lb(360, 26, 110, '古い考え'), lb(0, 90, 640, '強調は1枚に1つまで。蛍光ペン・囲み・取り消し線・ぐしゃぐしゃの線（混乱）', 'n'),
     lb(510, 70, 120, '混乱', 'n')]
write('HandMark', '強調', 640, 110, b, L)
print('ok')
