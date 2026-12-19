# 写して使う見本（HTML）

見本は普通の HTML（正本）で書いている。どのエージェントでも、[`../kiban/html.md`](../kiban/html.md) の形（`deck.json`・`deck.css`・`slides/*.html`）で書き、`node scripts/render-deck.mjs` で PNG に書き出して確かめる。Claude の Slides で使うときは `node scripts/to-claude-slides.mjs` で変える。Slides の中で直接書くときは、`deck.css` を `project/deck.css` に置き、写真などのパスの先頭に `project/` を付ける。値を hex で直書きしているのは、Slides の中では `var()` を使えないため（普通の HTML でも直書きのまま写す）。

和の伝統色スライドのデッキは、`deck.json` の `faces` に Noto Serif JP（見出し）と Noto Sans JP（本文）の2つを書く。下の `deck.css` をデッキの `deck.css` にそのまま置き、1枚ずつ `<section id="…">` の断片で書く。値はすべて hex の直書き（Slides の中では `var()` を使えない）。

見本の実物：[冬のうつわ市](../../samples/utsuwa/)（催しの案内・架空）、[冬の二十四節気](../../samples/sekki/)（暦の解説）。各見本の後ろに、どのデッキの何枚目かを書く。位置はすべて 1920×1080 の中の px。左右の余白は 160px、本文の図は top 318〜960 に置く。

## 本文の枚の骨組み（全デッキ共通）

```html
<section id="michi">
<p class="k">場内の道行き</p>
<h2>門から茶房までの順路</h2>
<p class="ld">ひと回りで40分ほど。飛び石をたどれば迷いません。</p>
<!-- ここに図 -->
<p class="src">架空の催しです。所要の分は目安</p><p class="pg">4 / 10</p>
</section>
```

`.k` 小見出し、`h2` タイトル（名詞句）、`.ld` 言いたい1文（1行で言い切る）。`.src` に出典・架空の断り・計算の断りを書く。色の対応は、色が意味を持つ図の枚（節気や工程を色で分けた帯など）だけに書く。

## 文様（5種）

`<svg>` の `<defs>` に置き、`fill="url(#id)"` で面に敷く。**id は1枚ごとに変える**（同じ id を2枚で使うと片方が消えることがある）。色は地と線の2つを入れ替えてよい。1枚に文様は1種類。

```html
<!-- 青海波：藍の地に地の色の線 -->
<g id="p-seigaihaw" fill="#1E3A5C" stroke="#EEEDE8" stroke-width="3"><circle r="60"/><circle r="45"/><circle r="30"/><circle r="15"/></g><pattern id="p-seigaiha" width="120" height="60" patternUnits="userSpaceOnUse"><use href="#p-seigaihaw" x="0" y="0"/><use href="#p-seigaihaw" x="120" y="0"/><use href="#p-seigaihaw" x="60" y="30"/><use href="#p-seigaihaw" x="0" y="60"/><use href="#p-seigaihaw" x="120" y="60"/><use href="#p-seigaihaw" x="60" y="90"/><use href="#p-seigaihaw" x="0" y="120"/><use href="#p-seigaihaw" x="120" y="120"/></pattern>
<!-- 麻の葉：藍の地に地の色の線 -->
<pattern id="p-asanoha" width="80" height="138" patternUnits="userSpaceOnUse"><rect width="80" height="138" fill="#1E3A5C"/><path d="M0 0H80M0 69.0H80M0 138H80M0 0L80 138M80 0L0 138M40.0 0V138M0 0V138M80 0V138M0 0L40.0 23.0L80 0M0 138L40.0 115.0L80 138M0 46.0L40.0 69.0L80 46.0M0 92.0L40.0 69.0L80 92.0M0 46.0L-40.0 69.0L0 92.0M80 46.0L120.0 69.0L80 92.0" fill="none" stroke="#EEEDE8" stroke-width="3"/></pattern>
<!-- 市松：紺鼠と白鼠 -->
<pattern id="p-ichimatsu" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="#44495A"/><rect width="40" height="40" fill="#B8B6B0"/><rect x="40" y="40" width="40" height="40" fill="#B8B6B0"/></pattern>
<!-- 七宝：青磁色の地に地の色の線 -->
<pattern id="p-shippo" width="100" height="100" patternUnits="userSpaceOnUse"><rect width="100" height="100" fill="#7FA79A"/><g fill="none" stroke="#EEEDE8" stroke-width="3"><circle cx="0" cy="0" r="70.7"/><circle cx="0" cy="100" r="70.7"/><circle cx="100" cy="0" r="70.7"/><circle cx="100" cy="100" r="70.7"/><circle cx="50" cy="50" r="9" fill="#EEEDE8" stroke="none"/><circle cx="0" cy="0" r="9" fill="#EEEDE8" stroke="none"/><circle cx="100" cy="0" r="9" fill="#EEEDE8" stroke="none"/><circle cx="0" cy="100" r="9" fill="#EEEDE8" stroke="none"/><circle cx="100" cy="100" r="9" fill="#EEEDE8" stroke="none"/></g></pattern>
<!-- 矢絣：朽葉色の地に地の色の羽 -->
<pattern id="p-yagasuri" width="120" height="60" patternUnits="userSpaceOnUse"><rect width="120" height="60" fill="#A36B3C"/><path d="M0 0L30 30L60 0V30L30 60L0 30ZM60 30L90 0L120 30V60L90 30L60 60Z" fill="#EEEDE8"/><path d="M0 0V60M30 0V60M60 0V60M90 0V60M120 0V60" stroke="#A36B3C" stroke-width="3"/></pattern>
```

帯として置くとき（うつわ市 1・10枚目は左の縦帯、二十四節気 1枚目は上の横帯）：

```html
<svg class="obi" aria-label="麻の葉の文様" style="left:0;top:0;" width="520" height="1080" viewBox="0 0 520 1080"><defs><!-- 上の pattern --></defs><rect width="520" height="1080" fill="url(#p-asanoha)"/></svg>
```

## 縦書きの表紙・結び — うつわ市 1・10枚目

```html
<section id="cover">
<!-- 左に文様の帯（上の .obi） -->
<h1 class="tate" style="left:1500px;top:70px;font-size:140px;line-height:180px;height:960px;">冬のうつわ市</h1>
<p class="tate" style="left:1380px;top:120px;font-size:44px;line-height:64px;height:860px;font-weight:400;">霜月窯　窯びらきのご案内</p>
<p class="in" style="left:1396px;top:846px;">窯</p>
<!-- 中ほど（left 600〜1360、top 300〜560）に題材の絵を inline SVG で1つ -->
<p class="cs" style="left:600px;top:720px;width:760px;font-size:44px;line-height:68px;font-weight:600;">2026年12月11日（金）〜13日（日）<br>10時〜16時　霧谷町・霜月窯</p>
<p class="src" style="left:600px;width:1100px;">架空の催しです</p>
</section>
```

`.tate` は縦書き（右から左へ行が進む）。題は6字まで 140px、7〜8字は 110px に。`height` は「字数 ×（字の大きさ × 1.1）」より大きくする（足りないと折り返す）。`.in` は紅梅色の印（1字）。結びは題の代わりに縦書きの1文を2行（132px）で置き、日時と場所を `.cs` でもう一度書く。

## 札 — うつわ市 2枚目

```html
<div class="fudas" style="top:320px;">
<div class="fuda"><svg aria-label="文様" width="502" height="72" viewBox="0 0 502 72"><defs><!-- pattern --></defs><rect width="502" height="72" fill="url(#pf0)"/></svg>
<p class="fl">いつ</p>
<svg aria-label="暦の絵" style="position:absolute;left:36px;top:190px;" width="230" height="230" viewBox="-90 -90 180 180"><!-- 絵 --></svg>
<p class="fb">十二月十一日<br>から十三日</p>
<p class="fn">金・土・日の3日間<br>10時〜16時（雨でも開きます）</p></div>
<!-- 札をあと2枚 -->
</div>
```

`.fb` は縦書きの答え。1行6字まで、2行まで。札は3枚（4枚にするなら `.fb` を 44px に）。

## 歳時の一覧 — うつわ市 3枚目

```html
<div class="saiji" style="top:452px;">
<div class="hi"><p class="hd"><b>11日</b>（金）<span>初日</span></p>
<p class="ko"><i>9:00</i>窯出し（見学可）<svg aria-label="はじまりの印" width="40" height="30" viewBox="0 0 40 30"><circle cx="24" cy="15" r="11" fill="#C96A86" stroke="#2A2928" stroke-width="3"/></svg></p>
<p class="ko"><i>10:00</i>蔵をひらく</p></div>
<!-- 列をあと2つ。1列は5行まで -->
</div>
```

上に日数の帯（下の「日数の帯」。高さ64px）を置き、その期間の中の当日を藍の四角で示して、四角の端から列の端へ細い線（`#8C8A85`、3px）でつなぐ。月ごとの行事（年中行事）なら、列を月にして `<b>` に「一月」などを入れる。

## 道行き — うつわ市 4枚目

```html
<svg aria-label="順路" style="position:absolute;left:0;top:0;" width="1920" height="1080" viewBox="0 0 1920 1080">
<!-- 飛び石：丸い点線。場所の丸を順に通る曲線 -->
<path d="M120 560L280 560C450 560 450 660 620 660C790 660 790 560 960 560C1130 560 1130 660 1300 660C1470 660 1470 560 1640 560L1800 560" fill="none" stroke="#8F9194" stroke-width="22" stroke-linecap="round" stroke-dasharray="1 44"/>
<!-- 場所の絵：丸の上に。墨の線4px、伝統色の面 -->
<g transform="translate(280 400) scale(1.3)" stroke="#2A2928" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" fill="#EEEDE8"><path d="M-62 -20L0 -52L62 -20" fill="none"/><path d="M-70 -20H70M-56 0H56"/><path d="M-40 -20V56M40 -20V56"/></g>
<!-- 場所の丸：入口だけ紅梅色、ほかは地の色 -->
<circle cx="280" cy="560" r="44" fill="#C96A86" stroke="#2A2928" stroke-width="5"/>
<circle cx="620" cy="660" r="44" fill="#EEEDE8" stroke="#2A2928" stroke-width="5"/>
</svg>
<p class="eki" style="left:240px;top:528px;">一</p>
<p class="nm" style="left:120px;top:618px;width:320px;"><b style="font-size:46px;line-height:64px;">門</b><br>受付で場内図を<br>受け取る<br><strong>3分</strong></p>
```

場所は4〜6つ。丸の x は等間隔（5つなら 280・620・960・1300・1640）、y は 560 と 660 を交互に。`.eki` は丸の中の漢数字（left＝cx−40、top＝cy−32）、`.nm` は丸の下（left＝cx−160、top＝cy+58）。段取り（準備の手順）にも使える。

## 日数の帯 — うつわ市 5枚目、二十四節気 4・6・7枚目

```html
<div class="band" style="top:420px;">
<div class="seg" style="width:106.7px;height:240px;background:#B8B6B0;"><p class="tt" style="color:#2A2928;">成形</p></div>
<div class="seg" style="width:746.7px;height:240px;background:#8F9194;"><p class="tt" style="color:#2A2928;">乾燥</p></div>
<!-- 幅＝日数 × 1日の幅（15日で1600pxなら106.7px）。合計を1600pxに -->
</div>
<div class="band" style="top:660px;">
<div class="lab" style="width:106.7px;"><p><b>1日</b></p></div><div class="lab" style="width:746.7px;"><p><b>7日</b></p></div>
</div>
<p class="mo" style="left:160px;top:372px;width:120px;color:#2A2928;">11/27</p>
<svg aria-label="印と注記の線" style="position:absolute;left:0;top:0;" width="1920" height="1080" viewBox="0 0 1920 1080">
<circle cx="1760" cy="540" r="18" fill="#C96A86" stroke="#2A2928" stroke-width="3"/>
<line x1="640" y1="720" x2="640" y2="790" stroke="#2A2928" stroke-width="3" stroke-dasharray="8 6"/>
</svg>
<p class="chu" style="left:450px;top:796px;width:380px;"><b>いちばん長いのは乾燥</b><br>急ぐと、焼くときに<br>割れやすい</p>
```

区切りの幅が 200px より狭いときは名前を縦書き（`.tt`）にして帯を高く（240px）する。広いときは横書き（`<p>` だけ、帯の高さ 160px）。日付の文字が隣と重なるなら、区切りの始まりのうち離れたものだけに書く。注記（`.chu`）は帯の下に2〜3個、点線で対象を指す。印（今日・行事）は帯を貫く点線、はじまりは紅梅色の点で、帯より後に書く。

## 図版の枠 — うつわ市 6枚目

```html
<div class="zuhans" style="top:318px;">
<div class="zuhan"><div class="waku">
<svg aria-label="飯碗の図" width="476" height="446" viewBox="0 -50 480 450"><defs><!-- 薄い市松：地 #EEEDE8 と #E0DED7 --></defs>
<rect y="320" width="480" height="80" fill="url(#pz0)"/><line x1="0" y1="320" x2="480" y2="320" stroke="#8C8A85" stroke-width="2"/>
<g stroke="#2A2928" stroke-width="4" stroke-linejoin="round"><path d="M70 150Q72 318 206 332H274Q408 318 410 150Z" fill="#1E3A5C"/><rect x="204" y="332" width="72" height="22" fill="#1E3A5C"/><ellipse cx="240" cy="150" rx="170" ry="30" fill="#EEEDE8"/></g></svg>
<p class="na">飯碗</p></div>
<p class="zc"><b>2,400円</b>　径12cm・高さ6cm</p>
<p class="zc">図は藍。青磁色・朽葉色もあります</p></div>
<!-- 枠をあと2つ -->
</div>
```

枠は3つ（2つなら絵を大きく）。品物は横顔で描き、足元の線（y=320）にのせる。写真を使うときは `<svg>` の代わりに `<img style="display:block;width:476px;height:446px;object-fit:cover;">` を入れる。

## 品書き — うつわ市 8枚目

```html
<div class="shina" style="left:560px;top:318px;">
<div class="hin" style="width:190px;border-left:0;"><p class="na" style="font-size:72px;line-height:90px;right:50px;letter-spacing:0.2em;">お品書き</p></div>
<div class="hin"><p class="na">抹茶と上生菓子</p><p class="se">冬の菓子は「初霜」</p><p class="ne">九百円</p></div>
<div class="hin"><p class="na">煎茶</p><p class="se">霧谷の山のお茶</p><p class="ne">五百円</p></div>
<!-- 品は5つまで（6〜7つなら .hin の幅を 170px に、左の絵をやめて left:160px に） -->
</div>
```

右から左へ並ぶ（書いた順に右から置かれる）。品の名前は9字まで、ひとことは10字まで、値段は漢数字。左の空き（left 160〜520）に絵を1つと注記（`.chu`）を置く。

## 丸数字の一覧 — うつわ市 9枚目

```html
<div class="list" style="top:330px;width:960px;">
<div class="li" style="align-items:center;gap:32px;padding:44px 0;"><p class="maru">一</p><div style="flex:1;"><p class="a" style="font-size:52px;">包む布か袋を</p><p class="c" style="font-size:30px;color:#2A2928;">新聞紙は窯で用意します</p></div></div>
<!-- 行は3つ。右（left 1200〜1760）に絵を1つ -->
</div>
```

## 色見本・文様の見比べ — うつわ市 7枚目、二十四節気 9枚目

```html
<div class="chips" style="top:318px;gap:40px;">
<div class="chip"><svg aria-label="麻の葉" width="370" height="400" viewBox="0 0 370 400"><defs><!-- pattern --></defs><rect width="370" height="400" fill="url(#pm0)"/></svg>
<p class="cn" style="font-size:52px;line-height:68px;margin-top:14px;">麻の葉</p><p class="cv" style="color:#2A2928;">まっすぐ伸びる麻にちなみ、<br>健やかな成長を願う</p></div>
</div>
```

色だけの見本は `<div class="sw" style="background:#A36B3C;"></div>` と `.cn`（色名）`.cv`（hex と使いどころ）を、4列×2段で。

## 暦の図 — 二十四節気 2・3・5・8枚目

- **円弧**（3枚目）：中心 (960,150)、半径 630 の弧。黄経 λ の点は、角度 θ＝λ−270°（冬至が真下）として x＝960+630·sinθ、y＝150+630·cosθ。区切りごとに `stroke-width:34` の弧を季節の色で重ね、点は白抜きの丸（はじまりは紅梅色）。名前と日付（`.nm`）は弧の外へ 92px、度数（`.mo`）は内へ 66px。
- **一年の円**（2枚目）：円（r300）に24の目盛り、冬の6つだけ色の弧。名前（`.sn`）は円の外に24個、1つの箱（1920×1080 の div）にまとめる。
- **時刻の帯グラフ**（5枚目）：縦軸が時刻、横の位置は日付に比例。帯の色はその日の節気。いちばん早い・遅いなどは、上に `.mo` の注記を置き、点線と白抜きの丸で帯の端を指す。
- **一年の格子**（8枚目）：`<div class="grid">` に24の `<div class="cell"><p class="n">小寒</p><p class="d">1月5日</p></div>`。24の区切りは、横6つ×縦4段の格子に並べる（`.grid` は6列）。季節の色は `style="border-top:8px solid 色"` で。
- **節目の一覧**（7枚目）：`.list` に `<div class="li"><p class="a">節分</p><p class="b">2月3日</p><p class="c">立春の前日</p></div>`。下に日数の帯を置いて場所を示す。

## deck.css

デッキの `project/deck.css` にそのまま置く。

```css
/* 和の伝統色スライド：灰白の紙、明朝の見出し、藍を主に、色は伝統色の名で呼ぶ。最小文字24px（出典と頁だけ） */
section { background:#EEEDE8; color:#2A2928; font-family:'Noto Sans JP','Noto Sans CJK JP',sans-serif; font-weight:400; padding:0; position:relative; overflow:hidden; }
section .k { position:absolute; left:160px; top:88px; width:1400px; margin:0; font-size:28px; line-height:36px; font-weight:700; color:#1E3A5C; letter-spacing:0.12em; }
section h2 { position:absolute; left:160px; top:132px; width:1600px; margin:0; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:60px; line-height:76px; font-weight:600; color:#2A2928; letter-spacing:0.04em; }
section .ld { position:absolute; left:160px; top:226px; width:1600px; margin:0; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:38px; line-height:54px; font-weight:700; color:#1E3A5C; }
section .src { position:absolute; left:160px; top:990px; width:1440px; margin:0; font-size:24px; line-height:32px; color:#5E5C58; }
section .pg { position:absolute; left:1600px; top:990px; width:160px; margin:0; text-align:right; font-size:24px; line-height:32px; color:#5E5C58; }
section .nm { position:absolute; margin:0; text-align:center; font-size:28px; line-height:36px; color:#2A2928; }
section .nm b { font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:40px; line-height:52px; font-weight:600; }
section .sn { position:absolute; margin:0; text-align:center; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:28px; line-height:34px; font-weight:600; color:#5E5C58; }
section .ct { position:absolute; left:160px; top:470px; width:1400px; margin:0; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:120px; line-height:150px; font-weight:600; color:#2A2928; letter-spacing:0.08em; }
section .cs { position:absolute; left:160px; top:650px; width:1400px; margin:0; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:40px; line-height:60px; font-weight:400; color:#2A2928; }
section .band { position:absolute; left:160px; width:1600px; display:flex; flex-direction:row; }
section .seg { box-sizing:border-box; height:160px; display:flex; align-items:center; justify-content:center; border-right:3px solid #EEEDE8; }
section .seg p { margin:0; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:44px; line-height:52px; font-weight:600; }
section .seg .tt { writing-mode:vertical-rl; letter-spacing:0.12em; }
section .lab { box-sizing:border-box; padding:14px 0 0 12px; border-left:3px solid #2A2928; }
section .lab p { margin:0; font-size:28px; line-height:38px; color:#2A2928; font-variant-numeric:tabular-nums; }
section .mo { position:absolute; margin:0; font-size:28px; line-height:36px; font-weight:700; color:#5E5C58; font-variant-numeric:tabular-nums; }
section .chu { position:absolute; margin:0; text-align:center; font-size:28px; line-height:42px; color:#2A2928; }
section .chu b { font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:36px; line-height:52px; font-weight:700; }
section .chips { position:absolute; left:160px; top:330px; width:1600px; display:grid; grid-template-columns:repeat(4,1fr); gap:28px; }
section .chip { display:flex; flex-direction:column; gap:6px; }
section .sw { height:150px; }
section .cn { margin:6px 0 0 0; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:36px; line-height:46px; font-weight:600; color:#2A2928; }
section .cv { margin:0; font-size:28px; line-height:38px; color:#5E5C58; }
section .grid { position:absolute; left:160px; top:310px; width:1600px; display:grid; grid-template-columns:repeat(6,1fr); gap:16px; }
section .cell { box-sizing:border-box; border-top:3px solid #2A2928; padding:10px 0 12px 0; }
section .cell .n { margin:0; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:40px; line-height:52px; font-weight:600; color:#2A2928; }
section .cell .d { margin:0; font-size:28px; line-height:38px; color:#2A2928; font-variant-numeric:tabular-nums; }
section .list { position:absolute; left:160px; top:330px; width:1600px; display:flex; flex-direction:column; }
section .li { display:flex; flex-direction:row; align-items:baseline; gap:40px; border-top:2px solid #8C8A85; padding:22px 0; }
section .li .a { margin:0; flex:0 0 360px; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:56px; line-height:68px; font-weight:600; color:#2A2928; }
section .li .b { margin:0; flex:0 0 420px; font-size:36px; line-height:48px; font-weight:700; color:#2A2928; font-variant-numeric:tabular-nums; }
section .li .c { margin:0; flex:1; font-size:28px; line-height:42px; color:#5E5C58; }
section .kvs { position:absolute; left:160px; top:240px; width:1600px; height:700px; display:flex; flex-direction:column; }
section .kv { flex:1; display:flex; flex-direction:row; align-items:center; gap:24px; border-top:2px solid #8C8A85; }
section .kvk { margin:0; flex:0 0 300px; font-size:28px; line-height:38px; font-weight:700; color:#5E5C58; }
section .kvv { margin:0; flex:1; font-size:30px; line-height:44px; color:#2A2928; }
/* 和の題材の部品：縦書き・文様の帯・印・札・歳時の一覧・道行き・図版の枠・品書き */
section .tate { position:absolute; margin:0; writing-mode:vertical-rl; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-weight:600; color:#2A2928; letter-spacing:0.1em; }
section .obi { position:absolute; display:block; }
section .in { position:absolute; margin:0; width:76px; height:76px; box-sizing:border-box; border:4px solid #C96A86; color:#C96A86; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:48px; line-height:68px; font-weight:700; text-align:center; }
section .fudas { position:absolute; left:160px; width:1600px; display:flex; flex-direction:row; gap:41px; }
section .fuda { flex:1; box-sizing:border-box; height:620px; border:2px solid #2A2928; position:relative; }
section .fuda svg { display:block; }
section .fl { margin:26px 0 0 36px; font-size:28px; line-height:36px; font-weight:700; color:#1E3A5C; letter-spacing:0.12em; }
section .fb { position:absolute; right:44px; top:112px; height:360px; margin:0; writing-mode:vertical-rl; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:54px; line-height:88px; font-weight:600; letter-spacing:0.08em; }
section .fn { position:absolute; left:36px; right:28px; bottom:28px; margin:0; padding-top:20px; border-top:2px solid #8C8A85; font-size:28px; line-height:42px; }
section .saiji { position:absolute; left:160px; width:1600px; display:flex; flex-direction:row; gap:41px; }
section .hi { flex:1; box-sizing:border-box; border-top:4px solid #2A2928; }
section .hd { margin:0; padding:12px 0 10px 0; font-size:32px; line-height:76px; font-weight:700; color:#2A2928; }
section .hd b { font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:68px; font-weight:600; }
section .hd span { float:right; font-size:28px; color:#1E3A5C; letter-spacing:0.12em; }
section .ko { margin:0; padding:14px 0; border-top:2px solid #8C8A85; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:34px; line-height:46px; font-weight:600; }
section .ko svg { vertical-align:middle; }
section .ko i { display:inline-block; width:110px; font-family:'Noto Sans JP','Noto Sans CJK JP',sans-serif; font-style:normal; font-size:30px; font-weight:700; font-variant-numeric:tabular-nums; color:#1E3A5C; }
section .maru { margin:0; flex:0 0 88px; width:88px; height:88px; box-sizing:border-box; border:4px solid #2A2928; border-radius:50%; text-align:center; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:44px; line-height:78px; font-weight:700; }
section .eki { position:absolute; margin:0; width:80px; text-align:center; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:44px; line-height:64px; font-weight:700; color:#2A2928; }
section .zuhans { position:absolute; left:160px; width:1600px; display:flex; flex-direction:row; gap:50px; }
section .zuhan { flex:1; }
section .waku { position:relative; box-sizing:border-box; height:474px; padding:10px; border:2px solid #2A2928; outline:2px solid #2A2928; outline-offset:-10px; }
section .waku svg { display:block; margin:0 0 0 0; }
section .waku .na { position:absolute; right:26px; top:26px; margin:0; writing-mode:vertical-rl; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:52px; line-height:64px; font-weight:600; letter-spacing:0.12em; }
section .zc { margin:14px 0 0 0; font-size:28px; line-height:52px; color:#2A2928; }
section .zc b { font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:44px; font-weight:600; font-variant-numeric:tabular-nums; }
section .shina { position:absolute; display:flex; flex-direction:row-reverse; }
section .hin { position:relative; width:202px; height:620px; box-sizing:border-box; border-left:2px solid #8C8A85; }
section .hin p { position:absolute; margin:0; writing-mode:vertical-rl; }
section .hin .na { right:34px; top:10px; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:50px; line-height:64px; font-weight:600; letter-spacing:0.08em; }
section .hin .se { right:112px; top:10px; font-size:28px; line-height:40px; color:#5E5C58; }
section .hin .ne { left:30px; bottom:10px; font-family:'Noto Serif JP','Noto Serif CJK JP',serif; font-size:36px; line-height:48px; font-weight:600; color:#1E3A5C; }
```
