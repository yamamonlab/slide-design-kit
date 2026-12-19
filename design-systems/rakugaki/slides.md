# 写して使う見本（HTML）

見本は普通の HTML（正本）で書いている。どのエージェントでも、[`../kiban/html.md`](../kiban/html.md) の形（`deck.json`・`deck.css`・`slides/*.html`）で書き、`node scripts/render-deck.mjs` で PNG に書き出して確かめる。Claude の Slides で使うときは `node scripts/to-claude-slides.mjs` で変える。Slides の中で直接書くときは、`deck.css` を `project/deck.css` に置き、写真などのパスの先頭に `project/` を付ける。値を hex で直書きしているのは、Slides の中では `var()` を使えないため（普通の HTML でも直書きのまま写す）。

らくがき図解スライドのデッキは、共有の `deck.css` とクラスで組む。値はすべて `tokens.json` の hex。

デッキは手で1枚ずつ書かず、スクリプトで作る。`tools/sketch.py` が手描きの形を、`tools/stage.py` が「1拍＝1枚」の並びと動きを作る。見本デッキ全体は `tools/build_sample.py` が作っている（`python3 design-systems/rakugaki/tools/build_sample.py`）。新しいデッキは、このスクリプトを写して中身を入れ替えるのがいちばん早い。

見本の実物：[注文が集まると、なぜ止まるのか](../../samples/konzatsu/)（解説・勉強会型、8場面・19枚）。

## 書体を入れる

手書きの書体2つは Google Fonts にないので、`fonts/` のファイルをデッキに上げて使う。

1. `fonts/Excalifont-Regular.woff2` と `fonts/KosefontJP-jis.woff2` を、デッキの素材として上げる。
2. `deck.json` の `faces` に、上げた先を `src` として書く（`href` ではない）。

```json
"faces": {
  "excalifont": {"family": "Excalifont", "src": "（上げた Excalifont の場所）"},
  "kosefont-jp": {"family": "Kosefont JP", "src": "（上げた Kosefont JP の場所）"},
  "zen-maru-gothic": {"family": "Zen Maru Gothic", "href": "https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap"}
}
```

- `font-family` は `'Excalifont','Kosefont JP','Yomogi',cursive` の順。欧文と数字は Excalifont、和文は Kosefont JP で出る。
- 太字にしない（どちらも太さは1つ。太字を指定すると、にじんだ偽の太字になる）。
- 絞った版にない字が出たら `fonts/FONTS.md` を見る。

## 寸法

- キャンバス 1920×1080、余白 左右 96px・上 64px、本文領域の幅 1728px。
- タイトル（56px、行の高さ 72px）＋下線＋メッセージ（36px・1行、45字まで）で上から約 290px。図の領域（`.fig`）は 1728×660（上から 290px）。足元の出典とページ番号は下から 40px。
- 図の中の座標は `.fig` の左上が原点。SVG は 1728×660 の1枚にまとめ、ラベルは `.lb`（40px）・`.tx`（本文 32px）・`.note`（注記 24px）を `left` `top` `width` で重ねる。
- 1枚の図に重ねる文字は 22 個まで（`stage.py` が数えて止める。多すぎると Slides の画面でその枚が開けなくなる）。1枚の SVG は 50KB まで。
- 和文は文字の途中で折れる。ラベルの幅は 文字数×文字サイズ より広く取る。

## deck.css

`tools/deck.css` をそのまま使う。末尾に、遅れのクラス（`.d1`〜`.d60`、50ms 刻み）と文字打ちのクラス（`.cv.t1`〜`.t30`）が続く（ここでは省く）。場面ごとのカメラの決まりは、`stage.py` がデッキごとに作って末尾に足す。

```css
/* らくがき図解スライド：白い紙に、手書きの文字と2度なぞった線。要素は1つずつ描かれて増えていく。人は棒人間、本物（ロゴ・写真・画面）は手描きの箱の中に少しだけ。最小文字24px */
section {
  background:#FCFBF8; color:#1F1E1C;
  font-family:'Excalifont','Kosefont JP','Yomogi',cursive; font-weight:400;
  padding:64px 96px 0 96px; display:flex; flex-direction:column;
}
/* 章の表示とタイトル：番号の丸（章の色）＋手書きの見出し、下に章の色の手描きの線 */
section .hd { display:flex; flex-direction:row; align-items:center; gap:24px; height:72px; }
section .no { position:relative; width:72px; height:72px; flex:none; }
section .no svg { position:absolute; left:0px; top:0px; }
section .no p { position:absolute; left:0px; top:0px; width:72px; margin:0; text-align:center; font-size:38px; line-height:72px; color:#1F1E1C; }
section h2 { margin:0; font-size:56px; line-height:72px; font-weight:400; color:#1F1E1C; white-space:nowrap; }
section .ul { position:absolute; left:192px; top:140px; }
section .msg { margin:30px 0 0 0; font-size:36px; line-height:50px; color:#1F1E1C; }
section .em { color:#C23A22; }
/* 図：本文領域いっぱいの1枚の SVG に、手書きのラベルを重ねる。.cam はカメラ（要素が増えると少し引く） */
section .fig { position:absolute; left:96px; top:290px; width:1728px; height:660px; }
section .fig.full { left:0px; top:0px; width:1920px; height:1080px; }
section .fig svg { position:absolute; left:0px; top:0px; }
section .lb { position:absolute; margin:0; font-size:40px; line-height:54px; color:#1F1E1C; text-align:center; }
section .lb.l { text-align:left; }
section .lb.mute { color:#63605B; }
section .tx { position:absolute; margin:0; font-size:32px; line-height:46px; color:#3B3936; text-align:center; }
section .tx.l { text-align:left; }
/* 注記・出典・足元だけは、整った丸ゴシック（手書きと分けて「ただし書き」だと分からせる） */
section .note { position:absolute; margin:0; font-family:'Zen Maru Gothic','Hiragino Maru Gothic ProN',sans-serif; font-size:24px; line-height:36px; font-weight:500; color:#63605B; text-align:center; }
section .note.l { text-align:left; }
section .slot { position:absolute; margin:0; font-family:'Zen Maru Gothic','Hiragino Maru Gothic ProN',sans-serif; font-size:24px; line-height:32px; font-weight:500; color:#63605B; text-align:center; }
section .ft { position:absolute; left:96px; bottom:40px; width:1400px; margin:0; font-family:'Zen Maru Gothic','Hiragino Maru Gothic ProN',sans-serif; font-size:24px; line-height:30px; font-weight:500; color:#63605B; }
section .pg { position:absolute; left:1664px; bottom:40px; width:160px; margin:0; text-align:right; font-family:'Zen Maru Gothic','Hiragino Maru Gothic ProN',sans-serif; font-size:24px; line-height:30px; font-weight:500; color:#63605B; }
/* 表紙 */
section .ct { position:absolute; left:96px; top:300px; width:900px; margin:0; font-size:92px; line-height:124px; color:#1F1E1C; }
section .cs { position:absolute; left:96px; top:580px; width:860px; margin:0; font-size:36px; line-height:54px; color:#3B3936; }
/* 章の中の現在地（右上の小さな丸の列） */
section .st { position:absolute; left:1300px; top:44px; width:524px; height:110px; }
section .st svg { position:absolute; left:0px; top:0px; }
section .st p { position:absolute; margin:0; font-size:26px; line-height:30px; color:#63605B; text-align:center; }
section .st .on { color:#1F1E1C; }
/* 動き：その拍で足された文字は .in（ふわっと現れる）。見出しは .cv（紙の色の覆い）が1文字ずつ右へ退いて、打たれて見える。
   どれも、止まった姿（編集・PDF）は出し終えた姿になる */
@keyframes fd { from { opacity:0; } }
@keyframes ty { from { transform:translateX(-100%); } }
@keyframes go { from { opacity:1; } }
section .in { animation:fd 0.25s both; }
section .tyw { position:relative; overflow:hidden; height:72px; }
section .cv { position:absolute; left:100%; top:0px; width:100%; height:72px; background:#FCFBF8; }
section .out { opacity:0; animation:go 0.3s both; }
```

## 場面を拍に分けて組む（`tools/stage.py`）

```python
import sketch as S
import stage as G
from stage import Scene, p

D = G.Deck('資料名 ｜ 架空の例であることなど')          # 足元の文字

sc = D.add(Scene('ch1', 1, '1台に人が集まる',               # id、章の番号（None は章に属さない枚）、タイトル
                 'ふだんは受け切れる1台が、<span class="em">受け切れなくなる</span>',   # メッセージ
                 cam=True, zoom_max=1.5, aria='図の説明', note='スピーカーノート'))
# sc.add(拍, SVG, [重ねる文字], 動き, bb=カメラ用の範囲, until=この拍で消す)
sc.add(1, S.crowd(760, 170, 250, 300, 3, fig=150, seed=31), [], 'pop', bb=(760, 170, 1010, 470))
sc.add(1, S.box(1230, 190, 230, 280, seed=33, fill=S.CH[1][0]), [p('lb', 1230, 480, 230, 'サーバー')], 'pop')
sc.add(1, S.curve_arrow(1020, 330, 1216, 330, seed=330), [], 'draw')
sc.add(2, S.crowd(60, 40, 640, 560, 18, fig=110, seed=32), [p('lb', 60, 0, 640, 'セールの日')], 'pop')

D.build()      # D.order（スライドの順）、D.files[id]（1枚ずつの HTML）、D.css（カメラの CSS）ができる
```

- `Scene` に足した要素は、`拍` の数だけスライドになる（`ch1-1` `ch1-2` …。1拍だけなら `ch1`）。足元のページ番号は場面の番号（「3 / 8」）で、同じ場面の枚は同じ番号になる。
- 動きは `'draw'`（線を引く）・`'pop'`（現れる）・`'fade'`（置く）・`'out'`（消える）・`None`（最初からある）。その拍で足した要素にだけ付く。`'out'` は `cam_delay` の秒数のあとで消え、カメラの寄り先を決めるときには数えない。
- 文字は `p(クラス, left, top, width, 文字, style)`。要素と一緒に渡すと、要素の直後に現れる。本物のロゴは `G.Raw('<img …>', bb)`。
- `until=3` を付けた要素は、3拍目で消える（空き枠や、色を変える前の箱）。
- `cam=True` の場面は、見えている要素の範囲（`bb` と文字の位置）に合わせて、図全体を拡大・縮小する。SVG だけの要素には `bb=(x0, y0, x1, y1)` を渡す。`zoom_max` は寄りの上限、`pad` は周りの空き。
- `sc.cam_fix[拍] = (倍率, 中心x, 中心y)` で、その拍のカメラを決め打ちにできる（地図のカードへ寄る）。`sc.cam_delay[拍]` は動き出すまでの秒数。
- `sc.bare = True` は、見出しと足元のない全面の図（表紙）。`sc.extra_html` は、カメラの外に置く注記。`progress=(名前の列, いまの番号)` で、右上に章の中の現在地。
- 書き出しは `build_sample.py` の末尾を写す（`deck.css` ＋ `D.css` を `deck.css` に、`D.files` を `slides/` に）。

### 動きの仕組み（直すときに読む）

- 図の中の動きは、SVG の中の `<animate>`（線を引く・現れる）と `<animateMotion>`（流れる点）で書いている。図の外の文字と見出しとカメラは、`deck.css` の `@keyframes`。どちらもスライドに着いたときに1度だけ動く。
- 止まった姿（編集の画面・PDF・縮小画像）は、要素そのものの属性＝出し終えた姿になる。
- 線を引く動きは、塗りのない線（`fill="none"` の `<path>`）にだけ付く。
- SVG の中に、大きさを変える動き（`animateTransform` の scale）を書かない（その図の動きが全部止まる）。

## 形を作る関数（`tools/sketch.py`）

| 関数 | 形 | 使う場面 |
|---|---|---|
| `box(x, y, w, h, fill=…, stroke=None, dash=None, wob=1.0)` | 2度なぞった角丸の箱 | 処理・置き場・章の箱。`fill=CH[n][0]` で塗ると、枠は自動で `CH[n][1]`。焦点は `stroke=ACCENT, sw=5`、先の段は `stroke=MID, sw=2.5, dash="12 10", fill="none"`。地図のカードは `wob=2.4`（縁の揺れを強く） |
| `icon(name, x, y, size, color)` | 整った線のアイコン（`ICONS` の19種） | 箱の右上・地図のカードの中。色は `CH[n][1]`。ラベルの語を必ず添える |
| `flow_dot(points, dur, begin, color)` | 線の上を流れ続ける点 | 「いま流れている」を見せたい1場面だけ。止まった姿では線の始点に止まる |
| `arrow(points)` / `curve_arrow(x1, y1, x2, y2, bend)` | 手描きの矢印 / ゆるく曲がった矢印 | 流れ / 人の群れから箱へ |
| `stick(x, foot, h, pose)` | 棒人間（`stand` `walk` `hand` `sit`） | 名前のない人。背は 56〜200px（話す枚の主役は 140px 以上）。線の太さは背に合わせて自動で決まる |
| `crowd(x, y, w, h, n, fig)` | 棒人間の群れ | 人数で量を見せる |
| `avatar(cx, cy, r)` | 名前のある人の丸枠 | 中を人物の線画に差し替える |
| `real_slot(x, y, w, h)` | 本物を置く場所（灰の破線の枠） | ロゴ・写真・画面。デッキでは本物の `<img>` に差し替える |
| `bubble(x, y, w, h, tail='bl')` | しっぽ付きの吹き出し（`bl` `br` `l` `r`、`None` でしっぽなし） | 発言・通知の実物の言葉。1つ・2行まで |
| `board(x, y, w, h, rows=4)` | 行のある板・紙 | 予定表・集計・一覧など、置いてあるもの |
| `steps(x, y, n, now)` | 小さな丸の列 | 章の中の現在地（`.st` の中に置く） |
| `underline` `marker` `circle_mark` `strike` `scribble` `check` | 下線・蛍光ペン・囲み・取り消し線・ぐしゃぐしゃの線・チェック | 章の下線、手描きの強調（1枚に1つ）、済みの印 |

同じ `seed` なら毎回同じ形になる。同じ枚の中で同じ形を並べるときは `seed` を変える（全部同じ揺れだと機械に見える）。

## 土台の図の型を組む（`tools/figures.py`）

スライド共通の土台の「図とグラフ」の型を、場面（`Scene`）の拍に足す関数。どれも `(sc, …, step=始める拍)` を受け取り、次に使える拍の番号を返すので、続けて別の要素を足せる。見本は `figures/`（`python3 design-systems/rakugaki/tools/build_figures.py` で作り直す）。

```python
import figures as F

sc = D.add(Scene('stage', 2, '段階の流れ', '数字は箱の中に大きく。<span class="em">速さを決める段</span>を最後に囲む'))
F.stage_flow(sc, [('見に来た', '1,000', '人'), ('かごに入れた', '200', '人'), ('注文した', '80', '人'), ('届いた', '78', '人')],
             bottleneck=1, note='ここで8割が離れる', ch=2)          # 4拍＋囲みと注記の1拍＝5枚

sc = D.add(Scene('bars', 3, '棒グラフ', '差は、<span class="em">破線と赤鉛筆の矢印</span>で見せる'))
F.bars(sc, [('ふだんの日', 120), ('週末', 180), ('セールの日', 960)], compare=(0, 2, 'ふだんの<br>8倍'), unit='件', ch=3)
```

| 関数 | 土台の型 | 渡すもの |
|---|---|---|
| `node(x, y, w, h, kind, ch)` | 箱の意味 | `kind` は `normal` `focus` `ai` `store` `external` `tbd`。SVG を返す（`sc.add` に渡す） |
| `flow(sc, nodes, kinds={番号: kind}, beat=True)` | 流れ | ラベルか（ラベル, 下の1行）を7つまで |
| `stage_flow(sc, stages, bottleneck, note)` | 段階の流れ | （名前, 数字, 単位）を5つまで |
| `bars(sc, items, compare=(元, 先, 文), focus)` | 棒グラフ・差の矢印 | （名前, 値）を6本まで。値は0から |
| `waterfall(sc, items)` | 滝グラフ | （名前, 値, `in` `out` `net`）を6本まで |
| `contrast(sc, left, right, pick)` | 対比 | （見出し, 行のリスト）。行は4つまで |
| `tree(sc, root, children)` | ツリー | （ラベル, 下の語のリスト）を2〜4つ |
| `tiles(sc, items, focus)` | 数字のタイル | （見る項目, 数字, 1文）を3〜6つ |
| `kpi(sc, label, number, unit, basis)` | 主要指標 | 数字と、何と比べたか |
| `callout(sc, step, tx, ty, tw, text, px, py)` | 図の中の注記 | 文の位置と、指す点 |

- 数字を作らない。例には注記で「数字は例」、自分で計算した値には「当資料の計算」と書く（`sc.extra_html` に `.note` で）。
- 棒・滝の下には注記の行（図の領域の下 50px）を空けてある。

## 本物の素材を置く（見本の2章・4章）

```html
<!-- 手描きの箱（sketch.box）の中に、本物のロゴを置く。ロゴは色・形・縦横比を変えない -->
<img src="assets/logo-example.svg" alt="（製品名）のロゴ" style="position:absolute;left:560px;top:300px;height:96px;">
<p class="lb" style="left:470px;top:214px;width:330px;">振り分け役</p>
```

- 見本デッキでは、本物の代わりに `real_slot` と「製品のロゴ（本物を置く）」の文字を置いている。デッキを作るときは、この2つを消して本物の `<img>` にする。
- 写真・報道の画面には、右上に出典の札（`<p class="note">` を白い面の小さな枠で）を付ける。

## 全体の地図（見本の `map1`・`map2`）

- 章のカード 390×470 を 36px あけて4枚、左右に 30px の余白。`box(…, fill=SURFACE, wob=2.4)` の白いカードに、番号の丸・章名（40px）・章の色のアイコン（140px）。
- 冒頭の地図は2拍：カードが順に現れる → 1章のカードが赤鉛筆の枠（カードの 18px 外、`box(…, fill='none', stroke=ACCENT, sw=6, r=26)`、`'draw'`）で囲まれ、ほかのカードが `'out'` で消えてから、`cam_fix` でそのカードへ寄る。
- 戻ってきた地図は1拍：済んだ章にチェック（章の色、直前の章だけ `'draw'`）、いまの章を枠で囲み、ほかのカードを消して寄る。`sc.cam_from` に引いた姿を渡すと、着いたときに全体から寄っていく。
- 寄った姿で、カードや枠が画面の端で切れないこと。ほかのカードを残したまま寄ると隣のカードが端で切れ、楕円だとカードの字に線が掛かるので、どちらもしない。枠は図の幅（0〜1728）の内側に収める（端のカードの枠が切れないよう、左右に余白を取る）。
- 色だけで状態を伝えない（チェックと、囲みと、寄った先が次の章であること）。

## 要素が増えてカメラが引く（見本の1章）

- 1拍目は少ない要素（3人と1台）に寄っておく。2拍目で大勢と矢印を足すと、カメラが引く。3拍目で、同じ場所のサーバーを赤い箱に置き換え（前の箱に `until=3`）、ぐしゃぐしゃの線を引く。
- 人の数を数字に見せない。注記に「人の数はイメージ」と書く。

## 線の上を点が流れる（見本の2章）

- 矢印を作った点列を、そのまま `flow_dot` に渡す。`begin` をずらして、点が続いて流れるようにする。色は章の色の濃いほう。

## 段階を1段ずつ（見本の3章）

- 全部の段を破線の空き枠（`until=その段の拍`）で先に置く。クリックのたびに、次の段の箱が章の色で現れ、手前から矢印が引かれ、下に人が増える。
- 割合などを例で置いたら、注記に「割合は例」と書く。

## まとめ（見本の `matome`）

- 1拍目：`sunk` の帯に「前の考え」を置き、赤鉛筆の取り消し線を引く。2拍目：章を、番号の丸・章名・1行の説明・アイコン・チェックで順に並べる。

## 章の中の現在地

- 1つの章が3場面以上続くときだけ、`Scene(…, progress=(['入る', 'Step 1', 'Step 2', '共有'], 2))` で右上に小さな丸の列を置く。段の名前は4字まで、段は5つまで。いまの段は章の色の丸。

## 動かさない枚（置いておく枚）

- 1拍で組む。図の領域を左右に分け、広い側（幅 1000px 以上）に「やること」を `.lb`（40px）で3行まで、狭い側に時間・問い・小さな目印の絵を1つ。
- 参加者が読み返す枚なので、説明文は消さずに残す。
