# Slides 形式で写して使う見本

らくがき図解スライドのデッキは、Slides の `format` つきのデッキ（共有の `project/deck.css` とクラス）で組む。下の「deck.css」をそのままデッキの `project/deck.css` に置き、各スライドは見本のマークアップを写して中身を入れ替える。値はすべて `tokens.json` の hex（Slides の中では `var()` を使えないため直書き）。

手描きの線は、その場で描かない。`tools/sketch.py` の関数で SVG を作り、スライドに貼る。見本デッキ全体は `tools/build_sample.py` が作っている（`python3 design-systems/rakugaki/tools/build_sample.py`）。新しいデッキは、このスクリプトを写して中身を入れ替えるのがいちばん早い。

見本の実物：[注文が集まると、なぜ止まるのか](../../samples/konzatsu/)（解説・勉強会型）。下の各見本の後ろに、そのデッキの何枚目かを書く。

## 寸法

- キャンバス 1920×1080、余白 左右 96px・上 64px、本文領域の幅 1728px。
- タイトル（52px、行の高さ 72px）＋下線＋メッセージ（34px・1行、45字まで）で上から約 290px。図の領域（`.fig`）は 1728×660（上から 290px）。足元の出典とページ番号は下から 40px。
- 図の中の座標は `.fig` の左上が原点。SVG は 1728×660 の1枚にまとめ、ラベルは `.lb`（Klee One 40px）・`.tx`（本文 32px）・`.note`（注記 24px）を `left` `top` `width` で重ねる。
- 1つの重ね（`.fig` や `.lay` の直下）に置く要素は、SVG を入れて 21 個まで。それより多いときは `.fig` をもう1つ重ねて分ける（多すぎると Slides の画面でその枚が開けなくなる）。中身のない `<svg>` を置かない。
- 和文は文字の途中で折れる。ラベルの幅は 文字数×文字サイズ より広く取る。

## deck.css

```css
/* らくがき図解スライド：白い紙に、2度なぞった手描きの線。人は棒人間、本物（ロゴ・写真・画面）は手描きの箱の中に少しだけ。最小文字24px */
section {
  background:#FCFBF8; color:#3B3936;
  font-family:'Zen Maru Gothic','Hiragino Maru Gothic ProN','Yu Gothic',sans-serif; font-weight:500;
  padding:64px 96px 0 96px; display:flex; flex-direction:column;
}
/* 章の表示とタイトル：番号の丸（章の色）＋手書き風の見出し、下に章の色の手描きの線 */
section .hd { display:flex; flex-direction:row; align-items:center; gap:24px; height:72px; }
section .no { position:relative; width:72px; height:72px; flex:none; }
section .no svg { position:absolute; left:0px; top:0px; }
section .no p { position:absolute; left:0px; top:0px; width:72px; margin:0; text-align:center; font-family:'Klee One',serif; font-weight:600; font-size:36px; line-height:72px; color:#1F1E1C; }
section h2 { margin:0; font-family:'Klee One',serif; font-size:52px; line-height:72px; font-weight:600; color:#1F1E1C; }
section .ul { position:absolute; left:192px; top:140px; }
section .msg { margin:30px 0 0 0; font-size:34px; line-height:50px; font-weight:700; color:#1F1E1C; }
section .em { color:#C23A22; }
/* 図：本文領域いっぱいの1枚の SVG に、手書き風のラベルを重ねる */
section .fig { position:absolute; left:96px; top:290px; width:1728px; height:660px; }
section .fig svg { position:absolute; left:0px; top:0px; }
section .lb { position:absolute; margin:0; font-family:'Klee One',serif; font-weight:600; font-size:40px; line-height:54px; color:#1F1E1C; text-align:center; }
section .lb.l { text-align:left; }
section .lb.mute { color:#63605B; }
section .tx { position:absolute; margin:0; font-size:32px; line-height:46px; font-weight:500; color:#3B3936; text-align:center; }
section .tx.l { text-align:left; }
section .note { position:absolute; margin:0; font-size:24px; line-height:36px; font-weight:500; color:#63605B; text-align:center; }
section .note.l { text-align:left; }
section .slot { position:absolute; margin:0; font-size:24px; line-height:32px; font-weight:500; color:#63605B; text-align:center; }
/* 足元 */
section .ft { position:absolute; left:96px; bottom:40px; width:1400px; margin:0; font-size:24px; line-height:30px; color:#63605B; }
section .pg { position:absolute; left:1664px; bottom:40px; width:160px; margin:0; text-align:right; font-size:24px; line-height:30px; color:#63605B; }
/* 表紙 */
section .ct { position:absolute; left:96px; top:300px; width:900px; margin:0; font-family:'Klee One',serif; font-weight:600; font-size:88px; line-height:120px; color:#1F1E1C; }
section .cs { position:absolute; left:96px; top:580px; width:860px; margin:0; font-size:34px; line-height:52px; font-weight:700; color:#3B3936; }
/* 順に出す：クリックで1つずつ。.lay は図の領域いっぱいの重ね。書き出しと編集では、出し終えた姿が見える */
section .lay { position:absolute; left:0px; top:0px; width:1728px; height:660px; }
section .fragment { opacity:0; }
section .fragment.visible { opacity:1; }
/* 章の中の現在地（右上の小さな丸の列） */
section .st { position:absolute; left:1300px; top:44px; width:524px; height:110px; }
section .st svg { position:absolute; left:0px; top:0px; }
section .st p { position:absolute; margin:0; font-size:24px; line-height:30px; font-weight:500; color:#63605B; text-align:center; }
section .st .on { color:#1F1E1C; font-weight:700; }
```

## 骨格（全スライド共通）— 3枚目

```html
<section id="xxx">
<div class="hd"><div class="no"><svg>…番号の丸（sketch.ellipse、tint-n の面・deep-n の縁）…</svg><p>1</p></div><h2>論点の名詞句</h2></div>
<svg class="ul" style="left:192px;top:140px;" …>…章の色の下線（sketch.underline、タイトルの幅）…</svg>
<p class="msg">その枚で言いたい1文。<span class="em">結論の語</span>だけ赤鉛筆。</p>
<div class="fig">
  <svg aria-label="図の説明" width="1728" height="660" viewBox="0 0 1728 660">…sketch の形…</svg>
  <p class="lb" style="left:0px;top:24px;width:820px;">ラベル</p>
  <p class="note" style="left:0px;top:616px;width:1728px;">注記</p>
</div>
<p class="ft">資料名 ｜ 架空の例であることなど</p>
<p class="pg">3 / 8</p>
</section>
```

- 章に属さない枚（全体の地図・まとめ）は、番号の丸を出さず、下線を `ink` にして `left:96px` に置く。
- タイトルの下線の幅は、タイトルの文字数×52px＋12px。

## 形を作る関数（`tools/sketch.py`）

| 関数 | 形 | 使う場面 |
|---|---|---|
| `box(x, y, w, h, fill=…, stroke=…, dash=None)` | 2度なぞった角丸の箱 | 処理・置き場・章の箱。焦点は `stroke=ACCENT, sw=4`、先の段は `stroke=MID, sw=2.5, dash="12 10", fill="none"` |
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

## 本物の素材を置く — 4枚目・7枚目

```html
<!-- 手描きの箱（sketch.box）の中に、本物のロゴを置く。ロゴは色・形・縦横比を変えない -->
<img src="assets/logo-example.svg" alt="（製品名）のロゴ" style="position:absolute;left:560px;top:300px;height:96px;">
<p class="lb" style="left:470px;top:214px;width:330px;">振り分け役</p>
```

- 見本デッキでは、本物の代わりに `real_slot` と「製品のロゴ（本物を置く）」の文字を置いている。デッキを作るときは、この2つを消して本物の `<img>` にする。
- 写真・報道の画面には、右上に出典の札（`<p class="note">` を白い面の小さな枠で）を付ける。

## 全体の地図 — 2枚目・5枚目

- 章のカード 402×470 を 40px あけて4枚。カードの中は 番号の丸 → 章名（Klee One 32px）→ 小さな絵。
- 済み：`sunk` の面・`rule-mid` の枠・右上にチェック。いま：`surface` の面・`accent` 4px の枠・下に「いまここ」（`note`、`accent`、700）。これから：破線の枠、絵も `rule-mid` に。

## 段階を薄く置く — 6枚目

- 全部の段を先に並べ、いまの段だけ `tint-n` で塗る。先の段は破線の枠と `ink-3` のラベル、下の絵は `<g opacity="0.38">` で包む。
- 割合などを例で置いたら、注記に「割合は例」と書く。

## 比べる2つ — 3枚目

- `rule-soft` 2px の枠を左右に 820×590 で並べ（間 88px）、上にラベル。違いは棒人間の数と、ぐしゃぐしゃの線で見せる。
- 人の数を数字に見せない。注記に「人の数はイメージ」と書く。

## まとめ — 8枚目

- 上に `sunk` の帯で「前の考え」を置き、赤鉛筆の取り消し線で消す。下に章を番号の丸・章名・1行の説明・チェックで並べる。

## 順に出す（話す枚）

```html
<div class="fig">
  <!-- 1つ目の重ね：最初から見えるもの（出す前の場所を示す破線の枠も、ここに置く） -->
  <div class="lay"><svg …>…破線の枠（box, stroke=MID, dash）…</svg></div>
  <!-- 2つ目からの重ね：クリックで1つずつ出る。上に重なって破線の枠を隠す -->
  <div class="lay fragment"><svg …>…1つ目の箱と絵…</svg><p class="lb" style="…">幹事AI</p></div>
  <div class="lay fragment"><svg …>…2つ目…</svg><p class="lb" style="…">ノリAI</p></div>
</div>
```

- `.lay` は図の領域いっぱい（1728×660）の重ね。座標は `.fig` と同じ。
- クリックは1枚に4回まで。出し終えた姿だけで意味が通るようにする（書き出しと編集の画面では、出し終えた姿が見える）。
- 置いておく枚には `.fragment` を使わない。

## 章の中の現在地

```html
<div class="st"><svg width="524" height="110" viewBox="0 0 524 110">…sketch.steps(…, n=4, now=1)…</svg>
  <p style="left:0px;top:64px;width:131px;">入る</p><p class="on" style="left:131px;top:64px;width:131px;">Step 1</p>…</div>
```

- 1つの章が3枚以上続くときだけ、右上に置く。段の名前は4字まで、段は5つまで。いまの段は章の色の丸と太字。

## 置いておく枚

- 図の領域を左右に分け、広い側（幅 1000px 以上）に「やること」を `.lb`（40px）で3行まで、狭い側に時間・問い・小さな目印の絵を1つ。
- 参加者が読み返す枚なので、説明文は消さずに残す。動かさない。
