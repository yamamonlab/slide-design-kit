# 写して使う見本（HTML）

見本は普通の HTML（正本）で書いている。どのエージェントでも、[`../kiban/html.md`](../kiban/html.md) の形（`deck.json`・`deck.css`・`slides/*.html`）で書き、`node scripts/render-deck.mjs` で PNG に書き出して確かめる。Claude の Slides で使うときは `node scripts/to-claude-slides.mjs` で変える。Slides の中で直接書くときは、`deck.css` を `project/deck.css` に置き、写真などのパスの先頭に `project/` を付ける。値を hex で直書きしているのは、Slides の中では `var()` を使えないため（普通の HTML でも直書きのまま写す）。

一言スライドのデッキは、共有の `deck.css` とクラスで組む。スライドは `position:absolute` で置く。左端は 160px、小見出しは上 112px、出典は上 944px。位置は inline の `style` で決める。値はすべて hex の直書き（Slides の中では `var()` を使えない）。

見本の実物：[空き家は、900万戸。](../../samples/akiya/)（12枚の登壇LT）。各見本の見出しに、そのデッキの何枚目かを書く。組み立ての順番は `README.md` の表を見る。

どの枚にも共通の3つ：

```html
<p class="tag">何の話か・何の数字か</p>
<p class="src">出典</p><p class="pg">3 / 12</p>
```

## 表紙（写真つき）— 1枚目

題は言い切りの文。写真は右半分に縦長で1枚。**写真がないときは、写真の場所に何も置かない**（空の四角や仮の枠を置かない）。題を `line1` にして左半分に置き、右側は余白のまま残す。このときは `ttl` の幅を `style="width:1500px;"` に広げる。依頼に題があるときは、言い切りでなくてもそのまま使う（問いの題は、問いのまま）。

```html
<section id="cover">
<p class="tag" style="width:800px;">ライトニングトーク｜5分</p>
<img class="pic" src="photos/house.jpg" alt="写真の説明" style="left:1040px;top:112px;width:720px;height:788px;">
<p class="cap" style="left:1040px;top:912px;width:720px;">写真：何の写真か（撮影者、利用条件）</p>
<h1 class="ttl">空き家は、<br>900万戸。</h1>
<p class="src" style="width:820px;">発表の場・日付<br>数字の出典</p>
</section>
```

## 問いかけ — 2枚目

聞き手に1つたずねる。答えの場所を、線だけの四角（空欄）で見せる。答えは次の枚で `huge` で出す。手がかりを1つ右下に添えてよい。

```html
<section id="toi">
<p class="tag">はじめに、1つ質問です</p>
<p class="line1" style="top:210px;">いま日本に、空き家は<br>何戸あるでしょう。</p>
<div class="blank" style="left:160px;top:600px;width:560px;height:230px;"><p>？</p></div>
<p class="unit" style="position:absolute;left:744px;top:720px;margin:0;">万戸</p>
<p class="lbl" style="left:1060px;top:742px;width:700px;text-align:right;">手がかり：住宅は全部で約6,500万戸</p>
<p class="src">出典</p><p class="pg">2 / 12</p>
</section>
```

## 1枚1数字 — 3枚目

その枚に数字が1つだけなら `huge xl`（400px）。下に図を添えるなら `huge`（280px）。下に言いたい1文。

```html
<section id="kazu">
<p class="tag">空き家の数　2023年10月1日現在</p>
<div class="num" style="top:200px;"><p class="huge xl">900</p><p class="unit">万2千戸</p></div>
<p class="say" style="top:690px;">過去最多。5年前から51万戸ふえた。</p>
<p class="note" style="top:776px;">5年前＝2018年の調査</p>
<p class="src">出典</p><p class="pg">3 / 12</p>
</section>
```

## 数えられる四角 — 4枚目

割合を「何個のうち何個」に言い換える。四角は 150px、間 40px（左端は 160 + 190×n）。埋まっているものは `full bd`、空いている1つは `empty strong`。10個まで。

```html
<div class="num" style="top:180px;"><p class="huge">13.8</p><p class="unit" style="font-size:120px;line-height:140px;margin-bottom:24px;">%</p></div>
<div class="full bd" style="left:160px;top:540px;width:150px;height:150px;"></div>
<!-- left を 350・540・730・920・1110 にして、あと5つ -->
<div class="empty strong" style="left:1300px;top:540px;width:150px;height:150px;"></div>
<p class="lbl k" style="left:1490px;top:575px;width:270px;">7戸のうち、<br>1戸が空き家</p>
<p class="say" style="top:740px;">およそ7戸に1戸が、空いている。</p>
<p class="note" style="top:826px;">「7戸に1戸」は13.8%を当資料で言い換えたもの</p>
```

## 数字を3つ — 5枚目

比べる相手（全国・平均など）は `one dim` で灰色にする。3つまで。

```html
<div class="trio">
<div class="one"><p class="v">21.3%</p><p class="k">いちばん高い 徳島県</p></div>
<div class="one"><p class="v">21.2%</p><p class="k">次いで 和歌山県</p></div>
<div class="one dim"><p class="v">13.8%</p><p class="k">全国</p></div>
</div>
<p class="say" style="top:660px;">いちばん高い県では、およそ5戸に1戸。</p>
<p class="note" style="top:746px;">「5戸に1戸」は21.3%を当資料で言い換えたもの</p>
```

## 大きな写真と1文 — 6枚目

横長の写真を幅 1600px で上に置き、下に1文（`line2` 64px、1行）。`tag` は置かない。写真の説明と利用条件を `cap` で書く。

```html
<section id="shashin1">
<img class="pic" src="photos/tabuse.jpg" alt="写真の説明" style="left:160px;top:100px;width:1600px;height:620px;">
<p class="line2" style="left:160px;top:752px;width:1600px;">数字の向こうに、1軒ずつの家がある。</p>
<p class="cap" style="left:160px;top:872px;width:1400px;">何の写真か（撮影年月）　写真：撮影者「題名」<br>掲載元、利用条件。加工の有無</p>
<p class="pg">6 / 12</p>
</section>
```

写真が届く前は `<div class="photo" style="left:160px;top:100px;width:1600px;height:620px;"><p>ここに入る写真の説明</p></div>` を置く。

## 推移 — 7枚目

SVG で軸（2px）と、細い縦線と点。強調する2点だけ ink・太さ 3px・点 r10、ほかは `#8F8F8A`・2px・r6。値のラベルは強調する2点だけ（`big3` 64px）。言いたい1文は図の左上に置く。

```html
<p class="say" style="top:180px;width:900px;">30年で、約2倍。</p>
<svg aria-label="推移の説明" style="position:absolute;left:0;top:0;" width="1920" height="1080" viewBox="0 0 1920 1080">
<line x1="160" y1="820" x2="1600" y2="820" stroke="#222222" stroke-width="2"/>
<line x1="200" y1="820" x2="200" y2="681" stroke="#8F8F8A" stroke-width="2"/><circle cx="200" cy="681" r="6" fill="#8F8F8A"/>
<line x1="653" y1="820" x2="653" y2="587" stroke="#222222" stroke-width="3"/><circle cx="653" cy="587" r="10" fill="#222222"/>
<!-- 点の高さ y = 820 − 値 ÷ 最大値 × 468。横は等間隔 -->
</svg>
<p class="big3" style="left:503px;top:496px;width:300px;text-align:center;">448万戸</p>
<p class="lbl k" style="left:553px;top:834px;width:200px;text-align:center;">1993</p>
```

## 比率の帯 — 8枚目

横 1600px の帯。全体を `full`（面）で並べ、注目する部分を `empty strong`（線の四角）にする。最後に帯全体を `empty`（面なし）で囲む。幅は 1600px × 割合。注目する部分の数字は、帯の上に `big2` で置く。小さい部分のラベルは帯の下にまとめる。

```html
<p class="say" style="top:180px;">4割は、貸しも売りもしていない家。</p>
<p class="big2" style="left:1075px;top:336px;width:350px;">386<span style="font-size:56px;">万戸</span></p>
<p class="lbl k" style="left:1440px;top:392px;width:320px;text-align:right;">空き家の42.8%</p>
<div class="full" style="left:160px;top:480px;width:788px;height:140px;border-right:3px solid #FAFAF8;"></div>
<div class="full" style="left:948px;top:480px;width:127px;height:140px;"></div>
<div class="empty" style="left:160px;top:480px;width:1600px;height:140px;background:transparent;"></div>
<div class="empty strong" style="left:1075px;top:480px;width:685px;height:140px;"></div>
<p class="lbl" style="left:160px;top:640px;width:700px;">賃貸用　444万戸</p>
<p class="lbl k" style="left:1400px;top:640px;width:360px;text-align:right;">賃貸用・売却用・<br>別荘などを除く空き家</p>
<p class="note" style="top:764px;">言い換えや四捨五入の注記</p>
```

## 前と後の対比 — 9枚目

2つの数字を左右に並べ、細い矢印でつなぐ。前は灰色（`fig was`）、後は墨（`fig`）。下に、同じ尺度の線の四角を2本重ね、ふえた分（へった分）だけを `empty strong` で見せる。差の値をその右に書く。

```html
<section id="hikaku">
<p class="tag">貸しも売りもしていない空き家　5年前と今</p>
<p class="say" style="top:180px;">5年で、37万戸ふえた。</p>
<p class="lbl" style="left:160px;top:300px;width:400px;">2018年</p>
<div class="num" style="top:340px;"><p class="fig was">349</p><p class="unit">万戸</p></div>
<svg aria-hidden="true" style="position:absolute;left:0;top:0;" width="1920" height="1080" viewBox="0 0 1920 1080"><line x1="700" y1="430" x2="930" y2="430" stroke="#222222" stroke-width="2"/><polyline points="906,412 930,430 906,448" fill="none" stroke="#222222" stroke-width="2"/></svg>
<p class="lbl k" style="left:1000px;top:300px;width:400px;">2023年</p>
<div class="num" style="left:1000px;top:340px;"><p class="fig">386</p><p class="unit">万戸</p></div>
<div class="empty past" style="left:160px;top:570px;width:1255px;height:80px;"></div>
<p class="lbl" style="left:184px;top:590px;width:300px;">2018年</p>
<div class="empty past" style="left:160px;top:670px;width:1255px;height:80px;"></div>
<div class="empty strong" style="left:1413px;top:670px;width:135px;height:80px;"></div>
<p class="lbl k" style="left:184px;top:690px;width:300px;">2023年</p>
<p class="big3" style="left:1572px;top:674px;width:300px;font-size:48px;">＋37万戸</p>
<p class="note" style="top:790px;">計算した値なら「当資料の計算」と書く</p>
<p class="src">出典</p><p class="pg">9 / 12</p>
</section>
```

数字でない対比（やり方の前と後など）は、`fig` の代わりに `line2`（64px）の短い文を左右に置き、下の四角は省く。

## 大きな1文だけ — 10枚目

文だけの枚。3行まで、1行は13字まで。強めたい語に下線（`u`）を1か所。数字の根拠は `note` に。

```html
<section id="kekka">
<p class="tag">ふえた51万戸の中身</p>
<p class="line1" style="top:200px;">ふえた空き家の<br>約7割は、<br><span class="u">貸しも売りもしていない家</span>。</p>
<p class="note" style="top:760px;">36万9千戸 ÷ 51万戸 ≒ 72%（当資料の計算）</p>
<p class="src">出典</p><p class="pg">10 / 12</p>
</section>
```

2行なら `top:260px`、1行なら `top:340px` にして、紙の中ほどに置く。

## 持ち帰りの枠 — 11枚目

覚えて帰ってほしい1文を、太い線の四角で囲む。デッキに1回だけ。枠の下に、根拠の数字を1行。

```html
<section id="mochikaeri">
<p class="tag">持ち帰ってほしい1つ</p>
<div class="keep"><p>空き家は、<br>貸しも売りもしないまま、<br>ふえている。</p></div>
<p class="note" style="top:840px;">900万2千戸のうち385万6千戸。5年で36万9千戸ふえた。</p>
<p class="src">出典</p><p class="pg">11 / 12</p>
</section>
```

## 締め（写真つき）— 12枚目

左に縦長の写真、右に呼びかけ（`last`、です・ます調、3行まで）と、線で区切ったお礼。出典と断り書きはその下に `cap` でまとめる。写真がないときは、呼びかけを `line1` で置く。

```html
<section id="owari">
<img class="pic" src="photos/stairs.jpg" alt="写真の説明" style="left:160px;top:112px;width:760px;height:788px;">
<p class="cap" style="left:160px;top:912px;width:760px;">写真：何の写真か（撮影者、利用条件）</p>
<p class="tag" style="left:1040px;width:720px;">おわりに</p>
<p class="last" style="left:1040px;top:230px;width:720px;">親の家を、どうするか。<br>この冬、家族で一度<br>話してみませんか。</p>
<p class="thx" style="left:1040px;top:580px;width:720px;">ありがとうございました。</p>
<p class="cap" style="left:1040px;top:720px;width:720px;">数字と写真の出典、断り書き（4行まで）</p>
<p class="pg">12 / 12</p>
</section>
```

## 作り終えたら確かめる

- `tag` だけを順に読んで目次になるか。1文（`say`・`line1`・`keep`・`last`）だけを順に読んで話が通じるか。
- 1枚に大きな数字が2つないか（前と後の対比を除く）。
- 28px 未満のラベルがないか。24px は `src`・`pg`・`cap` だけか。
- 文字どうし、文字と図が重なっていないか。下3割が空いた枚がないか。
- 言い換え・丸め・計算に「当資料の…」と書いたか。出典が毎枚あるか。

## deck.css

デッキの `deck.css` にそのまま置く。書体は `deck.json` の `faces` に Noto Sans JP（200・300・400）を書く。

```css
/* 一言スライド：白い紙に細い文字。1枚で1つだけ言う。空き＝線だけの四角、全体＝淡い灰の面。本文は28px以上、24pxは出典と足元だけ */
section { background:#FAFAF8; color:#222222; font-family:'Noto Sans JP','Noto Sans CJK JP',sans-serif; font-weight:300; padding:0; position:relative; }
/* 足元と小見出し */
section .tag { position:absolute; left:160px; top:112px; width:1500px; margin:0; font-size:28px; line-height:40px; font-weight:400; color:#62625D; letter-spacing:0.06em; }
section .src { position:absolute; left:160px; top:944px; width:1380px; margin:0; font-size:24px; line-height:32px; font-weight:400; color:#62625D; }
section .pg { position:absolute; left:1600px; top:944px; width:160px; margin:0; text-align:right; font-size:24px; line-height:32px; font-weight:400; color:#62625D; }
/* 文 */
section .ttl { position:absolute; left:160px; top:560px; width:800px; margin:0; font-size:104px; line-height:132px; font-weight:300; color:#222222; letter-spacing:0.02em; }
section .line1 { position:absolute; left:160px; width:1600px; margin:0; font-size:104px; line-height:152px; font-weight:300; color:#222222; letter-spacing:0.02em; }
section .say { position:absolute; left:160px; width:1500px; margin:0; font-size:48px; line-height:72px; font-weight:400; color:#222222; }
section .note { position:absolute; left:160px; width:1500px; margin:0; font-size:28px; line-height:44px; font-weight:400; color:#62625D; }
section .lbl { position:absolute; margin:0; font-size:28px; line-height:40px; font-weight:400; color:#62625D; }
section .lbl.k { color:#222222; }
section .u { border-bottom:4px solid #222222; padding-bottom:2px; }
/* 数字 */
section .num { position:absolute; left:160px; top:250px; display:flex; flex-direction:row; align-items:flex-end; }
section .huge { margin:0; font-size:280px; line-height:280px; font-weight:200; color:#222222; letter-spacing:-0.02em; }
section .huge.xl { font-size:400px; line-height:400px; }
section .unit { margin:0 0 30px 16px; font-size:64px; line-height:80px; font-weight:300; color:#222222; }
section .huge.xl + .unit { margin-bottom:52px; font-size:80px; line-height:96px; }
section .fig { margin:0; font-size:160px; line-height:160px; font-weight:200; color:#222222; letter-spacing:-0.01em; }
section .fig.was { color:#62625D; }
section .fig + .unit { margin:0 0 14px 12px; font-size:56px; line-height:72px; }
section .fig.was + .unit { color:#62625D; }
section .big2 { position:absolute; margin:0; font-size:120px; line-height:120px; font-weight:200; color:#222222; }
section .big3 { position:absolute; margin:0; font-size:64px; line-height:72px; font-weight:300; color:#222222; }
/* 四角と帯 */
section .empty { position:absolute; box-sizing:border-box; border:2px solid #222222; background:#FAFAF8; }
section .empty.strong { border-width:4px; }
section .empty.past { border-color:#8F8F8A; }
section .full { position:absolute; box-sizing:border-box; background:#E4E4DF; }
section .full.bd { border:2px solid #222222; }
/* 問いかけの空欄 */
section .blank { position:absolute; box-sizing:border-box; border:2px solid #222222; display:flex; align-items:center; justify-content:center; }
section .blank p { margin:0; font-size:160px; line-height:160px; font-weight:200; color:#222222; }
/* 持ち帰りの枠 */
section .keep { position:absolute; left:160px; top:210px; width:1600px; height:600px; box-sizing:border-box; border:4px solid #222222; padding:0 80px; display:flex; flex-direction:column; justify-content:center; }
section .keep p { margin:0; font-size:96px; line-height:144px; font-weight:300; color:#222222; letter-spacing:0.02em; }
/* 写真 */
section .pic { position:absolute; display:block; object-fit:cover; margin:0; }
section .photo { position:absolute; box-sizing:border-box; background:#E9E9E5; display:flex; flex-direction:column; justify-content:flex-end; padding:28px; }
section .photo p { margin:0; font-size:28px; line-height:40px; font-weight:400; color:#62625D; }
section .cap { position:absolute; margin:0; font-size:24px; line-height:32px; font-weight:400; color:#62625D; }
section .line2 { position:absolute; margin:0; font-size:64px; line-height:96px; font-weight:300; color:#222222; letter-spacing:0.02em; }
/* 数字を3つ */
section .trio { position:absolute; left:160px; top:280px; width:1600px; display:flex; flex-direction:row; gap:80px; }
section .one { flex:1; border-top:2px solid #222222; padding-top:24px; }
section .one.dim { border-top-color:#8F8F8A; }
section .one .v { margin:0; font-size:136px; line-height:150px; font-weight:200; color:#222222; }
section .one.dim .v { color:#62625D; }
section .one .k { margin:12px 0 0 0; font-size:32px; line-height:48px; font-weight:400; color:#222222; }
/* 締め */
section .last { position:absolute; margin:0; font-size:60px; line-height:92px; font-weight:400; color:#222222; }
section .thx { position:absolute; margin:0; font-size:40px; line-height:56px; font-weight:300; color:#222222; border-top:2px solid #222222; padding-top:28px; }
```
