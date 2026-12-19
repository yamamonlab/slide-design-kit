# 写して使う見本（HTML）

見本は普通の HTML（正本）で書いている。どのエージェントでも、[`../kiban/html.md`](../kiban/html.md) の形（`deck.json`・`deck.css`・`slides/*.html`）で書き、`node scripts/render-deck.mjs` で PNG に書き出して確かめる。Claude の Slides で使うときは `node scripts/to-claude-slides.mjs` で変える。Slides の中で直接書くときは、`deck.css` を `project/deck.css` に置き、写真などのパスの先頭に `project/` を付ける。値を hex で直書きしているのは、Slides の中では `var()` を使えないため（普通の HTML でも直書きのまま写す）。

データ図解スライドは、図を SVG（文字なし）で描き、文字は HTML で上に重ねる。値はすべて hex を直書き。位置をすべて `position:absolute` で決めるので、`html.md` の土台の CSS がないとスライドの高さが 0 になり何も出ない。見本の実物は [電気は、何でつくられているか](../../samples/denki/)。各見出しの後ろに、そのデッキの何枚目かを書く。

## 1枚の骨組み

```html
<section id="kousei">
<p class="k">2023年度　発電電力量の電源構成（合計 9,877億kWh）</p>
<h2>発電電力量の内訳</h2>
<p class="ld">まだ7割近くを火力でつくっている。再エネは2割強、原子力は1割弱。</p>
<svg aria-label="電源構成の輪" style="position:absolute;left:0;top:0;" width="1920" height="1080" viewBox="0 0 1920 1080">…図…</svg>
<div class="ly">…ラベルを20個まで…</div>
<div class="ly">…21個目から…</div>
<p class="src">発行者「資料名」（発行年）。○○は当資料の計算</p><p class="pg">3 / 12</p>
</section>
```

- `k` は範囲（年度・単位・対象）、`h2` は論点の名詞句、`ld` は**その枚で言いたい1文**（36px 太字、1行、45字まで）。`ld` を省いてよいのは出典の枚だけ。
- 図と文字を置く範囲は y=244〜980。図は 1920×1080 の SVG 1つにまとめ、座標をスライドの座標とそろえる。
- 1つの箱に置く `position:absolute` の要素は24個まで。ラベルは `<div class="ly">`（全面の透明な箱）に20個ずつ分ける。
- 文字の大きさ：ラベル `lb` と注記 `nt` は 28px、値 `vl` は 36px。24px は出典 `src`・ページ `pg`・軸の目盛り `ax`・タイトルの上の小見出し `k` だけ。入らないなら言葉を削る。
- 色の面には必ず ink の 1.5px の縁。目盛り線は `#C5CBD2` の 2px（10ごとは `stroke-dasharray="3 6"`）、0 の線は ink の 3px。

## 図の中の注記 — 3〜8枚目

グラフと図には、対象を点線で指す注記を1〜3つ必ず付ける。注記には数字か判断を書く（太字は1か所）。SVG に点線と白抜きの丸、HTML に点線の箱。

```html
<polyline points="760,400 680,400 680,530" fill="none" stroke="#16202B" stroke-width="2.5" stroke-dasharray="1 7" stroke-linecap="round"/>
<circle cx="680" cy="530" r="6" fill="#EEF0F2" stroke="#16202B" stroke-width="2.5"/>
```
```html
<p class="nt" style="left:760px;top:354px;width:470px;"><b>原子力は約280億kWhの増</b><br>火力の減りの6割弱を埋めた</p>
```

- 点線は箱の辺から出て、対象の縁で丸で終わる。折るのは1回まで。棒・線・ほかの文字をまたがない。
- いくつかの項目をまとめて指すときは、括弧を引いてその中央から点線を出す：`<polyline points="1306,614 1320,614 1320,812 1306,812" fill="none" stroke="#16202B" stroke-width="3"/>`
- 輪の中央は注記の場所に使える（3枚目：項目名 28px 太字・数字 84px・原資料の言い方 28px を `p.cc` で中央寄せ）。

## 差の矢印と札 — 6・7枚目

差が主張のとき。比べる元の高さから破線を引き、矢印で先の高さまでつなぎ、差を札（ink の地に白抜き）に書く。札は1枚に2つまで。

```html
<rect x="150" y="589.9" width="140" height="240.1" fill="#C5CBD2" stroke="#16202B" stroke-width="1.5"/>
<rect x="450" y="349.8" width="140" height="480.2" fill="#16202B" stroke="#16202B" stroke-width="1.5"/>
<line x1="290" y1="589.9" x2="450" y2="589.9" stroke="#16202B" stroke-width="2" stroke-dasharray="8 6"/>
<line x1="370" y1="349.8" x2="450" y2="349.8" stroke="#16202B" stroke-width="2" stroke-dasharray="8 6"/>
<line x1="370" y1="589.9" x2="370" y2="365.8" stroke="#16202B" stroke-width="4"/>
<polygon points="370,349.8 359,369.8 381,369.8" fill="#16202B"/>
```
```html
<p class="vl" style="left:150px;top:539.9px;width:140px;">49</p>
<p class="vl" style="left:450px;top:299.8px;width:140px;">98</p>
<p class="df" style="left:300px;top:446.8px;width:140px;padding:0;">2倍</p>
<p class="ax" style="left:120px;top:840px;width:200px;">2010年度</p>
```

- 柱は幅 140、間を 160 空けて矢印を通す。比べる元は `#C5CBD2`、先は ink。値は柱の上 50px に `vl`。
- 折れ線では、元の点から先の年の位置まで破線を引き、そこから先の点へ矢印（6枚目）。札は矢印の横に置く。
- 2つの図を並べるときは、1単位の高さをそろえるか、そろえていないことを図の下に書く。

## 滝グラフ — 5枚目

増減を量で積む。0 の線から始め、次の柱は前の柱の終わりから。1単位の高さは全部同じ（見本は 1億kWh = 1px）。柱の間は破線でつなぎ、最後に差し引きの柱（白抜き、ink 4px の枠）。

```html
<line x1="250" y1="320" x2="1680" y2="320" stroke="#16202B" stroke-width="3"/>
<rect x="300" y="320" width="200" height="494" fill="#3F454D" stroke="#16202B" stroke-width="1.5"/>
<line x1="500" y1="814" x2="580" y2="814" stroke="#16202B" stroke-width="2" stroke-dasharray="6 6"/>
<rect x="580" y="534" width="200" height="280" fill="#6E4F9E" stroke="#16202B" stroke-width="1.5"/>
<line x1="780" y1="534" x2="860" y2="534" stroke="#16202B" stroke-width="2" stroke-dasharray="6 6"/>
<rect x="860" y="495" width="200" height="39" fill="#C98A12" stroke="#16202B" stroke-width="1.5"/>
<rect x="1420" y="320" width="200" height="139" fill="#EEF0F2" stroke="#16202B" stroke-width="4"/>
```
```html
<p class="vl" style="left:300px;top:545px;width:200px;color:#EEF0F2;">−494</p>
<p class="vl" style="left:860px;top:540px;width:200px;">＋39</p>
<p class="lb" style="left:260px;top:836px;width:280px;text-align:center;"><b>火力</b><br><span class="m">7,270 → 6,776</span></p>
```

- 柱は幅 200、間 80。値は符号つきで、高さ 100px を超える柱は中に書き、低い柱はすぐ下に書く。柱の中の文字の色は、柱の色で決まる（README の「色」の「色の面の上の文字」）。黄 `#C98A12`・青緑 `#2F8C97`・灰 `#A3A9AF` の上は ink `#16202B`、それ以外の色の面の上は地の色 `#EEF0F2` の白抜き。項目名の下に「前 → 後」を ink-mute で。
- 計算で出した値は `k` と出典に「当資料の計算」と書く。

## 表紙 — 1枚目

左に題と読む範囲、右に主役の輪を大きく。輪には分類名の札を付けず、中央に年度だけを置く（中身は3枚目で読む）。

- 輪：中心 (1380,560)、内側 r230・外側 r330。項目と色の決まりは3枚目と同じ（12時から時計回り、v% は v×3.6 度、色の面に ink 1.5px の縁）。
- まとまりの帯：r346〜356 の ink の帯。帯どうしは 1.6 度離す。180 度を超える帯は `A356 356 0 1 1 …`（4つ目の値を 1）。
- 中央：r150 の ink 2px の円。中に年度を `cc`（32px・700）で、`left:1230px;top:520px;width:300px`。
- 外周の目盛り：10% ごとに10本、r392〜416 の短い線（ink-mute 2px）。出典の行の最後に「外周の目盛りは10%ごと」と書く。
- 題：`ttl`（88px・900、左 96・上 250、幅 900）。1行7字まで・3行まで。`sub` は2行まで。

```html
<section id="cover">
<svg aria-label="〇〇年度の内訳の輪" style="position:absolute;left:0;top:0;" width="1920" height="1080" viewBox="0 0 1920 1080">
<path d="M1380 230 A330 330 0 0 1 1570.6 290.6 L1512.8 372.2 A230 230 0 0 0 1380 330 Z" fill="#C98A12" stroke="#16202B" stroke-width="1.5"/>
<!-- 項目の扇形を、12時から時計回りに。50% を超える扇形は外側 0 1 1・内側 0 1 0 -->
<path d="M1705.6 703.9 A356 356 0 1 1 1375 204 L1375.2 214 A346 346 0 1 0 1696.5 699.8 Z" fill="#16202B" stroke="none"/>
<!-- まとまりの帯（r346〜356）。180 度を超える帯は 0 1 1 / 0 1 0 -->
<line x1="1380" y1="168" x2="1380" y2="144" stroke="#4E5966" stroke-width="2"/>
<!-- 目盛りをあと9本（36 度ごと。角度 a の点は (1380+r·sin a, 560−r·cos a)、r=392 と 416） -->
<circle cx="1380" cy="560" r="150" fill="none" stroke="#16202B" stroke-width="2"/>
</svg>
<p class="k">資料の種類　型</p>
<h1 class="ttl">題の<br>1行目から<br>3行目まで</h1>
<p class="sub">何を、どの範囲で読むかを<br>2行で</p>
<p class="cc" style="left:1230px;top:520px;width:300px;font-size:32px;line-height:40px;font-weight:700;">2023年度</p>
<p class="src">出典の行。日付。外周の目盛りは10%ごと</p>
</section>
```

## 要旨（結果3つ＋構造3つ＋論点） — 2枚目

上の段は要点の列、下の段は箱と矢印でつないだ構造、最後に論点の帯。

```html
<div class="cols">
<div class="cl"><p class="t">結果1　火力（化石電源）</p><p class="v">68.6%</p><p class="d">前年度から4.0ポイント低下</p><p class="d">東日本大震災以降で初めて70%を下回った</p></div>
<!-- cl をあと2つ。d は2行まで -->
</div>
<div class="chain" style="top:566px;">
<div class="bx"><p class="t">構造1　エネルギー自給率</p><p class="v">15.3%</p><p class="d">OECD加盟38か国中2番目に低い</p></div>
<div class="aw"><svg aria-hidden="true" width="56" height="40" viewBox="0 0 56 40"><line x1="4" y1="20" x2="34" y2="20" stroke="#16202B" stroke-width="4"/><polygon points="52,20 30,6 30,34" fill="#16202B"/></svg></div>
<div class="bx"><p class="t">構造2　LNGの輸入価格</p><p class="v">2010年度の2倍</p><p class="d">49 → 98千円/トン（2023年度）</p></div>
<!-- aw と bx をもう1組 -->
</div>
<p class="band" style="top:880px;">論点　2040年度の見通しは、火力3〜4割程度。減る分を、どの電源で埋めるか。</p>
```

要点の列だけを使う枚（3〜4列）は `cols` を `top:260px` に置き、`d` を4行まで足す。

## 輪と引き出し線 — 3枚目

内訳。中心 (700,614)、内側 r200・外側 r300。項目は12時から時計回り。割合 v% の角度は v×3.6 度で、角度 a の点は (cx + r·sin a, cy − r·cos a)。

```html
<path d="M700 314 A300 300 0 0 1 873.3 369.1 L815.5 450.7 A200 200 0 0 0 700 414 Z" fill="#C98A12" stroke="#16202B" stroke-width="1.5"/>
<polyline points="800,299.5 1128,300 1150,300" fill="none" stroke="#16202B" stroke-width="2"/><circle cx="800" cy="299.5" r="4" fill="#16202B"/>
```
```html
<p class="lb" style="left:1162px;top:282px;width:320px;"><b>太陽光</b>　9.8%</p>
```

- 外側に r314〜324 の ink の帯で、まとまり（再エネ／原子力／火力）を示す。帯どうしは 1.6 度離す。180 度を超える弧は、`A` の4つ目の値（大きい弧の旗 `large-arc-flag`）を 1 にする。`A` の値の順は「半径x 半径y 傾き 大きい弧の旗 回る向き 終点x 終点y」。例：外側の帯の火力（約 190 度）は `A356 356 0 1 1 1375 204`（見本の表紙）。割合が 50% を超える項目の扇形も同じで、外側の弧は `0 1 1`、内側へ戻る弧は `0 1 0` にする。
- 引き出し線は帯の外（r330）の点から、ラベルの列の手前で水平に折る。ラベルは右の列に 80px おき、左に回った項目は左の列に右寄せ。線どうしを交差させない。
- 凡例は置かない。まとまりの数字は、ラベルの列に括弧を付けて注記にする。

## 増減の棒 — 4枚目

0 の縦線から左右へ。x0=640、1% = 16px、行の間 140px、棒の高さ 64px。

```html
<line x1="640" y1="290" x2="640" y2="860" stroke="#16202B" stroke-width="3"/>
<rect x="531.2" y="312" width="108.8" height="64" fill="#3F454D" stroke="#16202B" stroke-width="1.5"/>
<rect x="640" y="452" width="798.4" height="64" fill="#6E4F9E" stroke="#16202B" stroke-width="1.5"/>
```
```html
<p class="lb" style="left:96px;top:448px;width:520px;text-align:right;"><b>原子力</b><br><span class="m">841億kWh</span></p>
<p class="vl" style="left:1452px;top:462px;width:180px;text-align:left;">＋49.9%</p>
<p class="ax" style="left:750px;top:868px;width:100px;">10%</p>
```

値は棒の外側に `vl`。項目名は 0 の線の左に右寄せ（マイナスの棒の行は、値のさらに左）。

## 推移の折れ線 — 6枚目

点は3〜6つ。線は ink 4px、点は r11（ground の縁 3px）。値は点の上か下に `vl`、年は軸の下に `ax`。

```html
<polyline points="210,555.2 460,476.8 710,555.2" fill="none" stroke="#16202B" stroke-width="4"/>
<circle cx="460" cy="476.8" r="11" fill="#16202B" stroke="#EEF0F2" stroke-width="3"/>
<line x1="460" y1="476.8" x2="714" y2="476.8" stroke="#16202B" stroke-width="2" stroke-dasharray="8 6"/>
<line x1="710" y1="476.8" x2="710" y2="525.2" stroke="#16202B" stroke-width="4"/><polygon points="710,541.2 699,521.2 721,521.2" fill="#16202B"/>
```

## ダンベル（実績 → 見通しの幅） — 8枚目

1行1項目。x0=420、1% = 14px、行の間 88px。実績は ink の点、見通しの幅は色の帯（高さ 28）、幅のない見通しは白抜きの丸。点と帯は細かい点線でつなぐ。右の列に「9.8% → 23〜29%程度」を `lb` で。

```html
<line x1="557.2" y1="304" x2="742" y2="304" stroke="#16202B" stroke-width="2" stroke-dasharray="2 4"/>
<rect x="742" y="290" width="84" height="28" fill="#C98A12" stroke="#16202B" stroke-width="1.5"/>
<circle cx="557.2" cy="304" r="10" fill="#16202B" stroke="#EEF0F2" stroke-width="3"/>
<circle cx="700" cy="744" r="14" fill="#EEF0F2" stroke="#6E4F9E" stroke-width="7"/>
```

記号の意味は図の下に1行で書く（`● 2023年度　■ 2040年度の見通しの幅　○ 幅のない見通し`）。これは凡例ではなく記号の説明なので、値は書かない。

## 表（実績と見通し・計画と実績・選択肢の比較） — 9枚目

5列まで、7行まで。左端はまとまりの名前、右端は差か判断。いちばん見てほしい1つだけ `x`（白抜き）にする。

```html
<div class="tb" style="grid-template-columns:200px 520px 300px 340px 368px;">
<p class="h"></p><p class="h">項目</p><p class="h">2023年度の実績</p><p class="h">2040年度の見通し</p><p class="h">差（当資料の計算）</p>
<p class="g s">電源の割合</p><p class="n s">再エネ</p><p class="s">22.9%</p><p class="s">4〜5割程度</p><p class="s">＋約17〜27ポイント</p>
<p class="g"></p><p class="n">火力</p><p>68.6%</p><p>3〜4割程度</p><p><span class="x">−約29〜39ポイント</span></p>
</div>
```

`s` はまとまりの最初の行（上の線が ink になる）。列の幅の合計は 1728px。選択肢の比較では、列を「項目／案A／案B／案C」に、最後の行を「判断」にする。

## 数字のタイル（今後の注目点） — 10枚目

結論の枚。見るべき数字を 3×2 で大きく置き、その下に「今 → 見通し」の小さな線と、今の値・倍率・差を書く。

```html
<div class="tiles">
<div class="tl"><p class="t">1　太陽光の割合</p><p class="v">23〜29%<span>程度</span></p>
<svg aria-hidden="true" width="520" height="52" viewBox="-10 -4 520 52"><line x1="0" y1="22" x2="500" y2="22" stroke="#4E5966" stroke-width="2"/><line x1="0" y1="12" x2="0" y2="32" stroke="#4E5966" stroke-width="2"/><line x1="70" y1="22" x2="164.3" y2="22" stroke="#16202B" stroke-width="2" stroke-dasharray="2 4"/><rect x="164.3" y="10" width="42.9" height="24" fill="#C98A12" stroke="#16202B" stroke-width="1.5"/><circle cx="70" cy="22" r="9" fill="#16202B" stroke="#EEF0F2" stroke-width="3"/></svg>
<p class="d">2023年度は9.8%<br><b>約2.3〜3倍</b>、＋約13〜19ポイント</p></div>
<!-- tl をあと5つ -->
</div>
```

小さな線は幅 500px が目盛りの全体（見本は 0〜70%）。目盛りの範囲は図の下に1行で書く。

## 項目と値の行（注意・出典） — 11・12枚目

```html
<div class="side" style="left:96px;top:244px;width:1728px;height:732px;gap:0;">
<div class="kv"><p class="kvk">見通しの幅</p><p class="kvv">2040年度の値は計画上の見通しで、幅や「程度」がついている。実績ではない</p></div>
<!-- kv を4〜6つ。高さは等分される -->
</div>
```

## deck.css

デッキの `deck.css` にそのまま置く。

```css
/* データ図解スライド：細い線と図の中の注記で、数字の関係を1枚に詰める。図の中の文字は28px以上、24pxは出典・ページ・軸の目盛り・小見出しだけ */
section { background:#EEF0F2; color:#16202B; font-family:'Noto Sans JP','Noto Sans CJK JP',sans-serif; font-weight:400; padding:0; position:relative; overflow:hidden; }
section .ly { position:absolute; left:0; top:0; width:1920px; height:1080px; }
section .k { position:absolute; left:96px; top:60px; width:1728px; margin:0; font-size:24px; line-height:32px; font-weight:700; color:#4E5966; letter-spacing:0.08em; }
section h2 { position:absolute; left:96px; top:96px; width:1728px; margin:0; font-size:48px; line-height:60px; font-weight:700; color:#16202B; }
section .ld { position:absolute; left:96px; top:166px; width:1728px; margin:0; font-size:36px; line-height:50px; font-weight:700; color:#16202B; }
section .src { position:absolute; left:96px; top:1004px; width:1560px; margin:0; font-size:24px; line-height:32px; color:#4E5966; }
section .pg { position:absolute; left:1664px; top:1004px; width:160px; margin:0; text-align:right; font-size:24px; line-height:32px; color:#4E5966; }
/* 図のラベル・軸の目盛り */
section .lb { position:absolute; margin:0; font-size:28px; line-height:36px; color:#16202B; }
section .lb b { font-weight:700; }
section .lb .m { color:#4E5966; }
section .ax { position:absolute; margin:0; font-size:24px; line-height:30px; color:#4E5966; text-align:center; font-variant-numeric:tabular-nums; }
section .vl { position:absolute; margin:0; font-size:36px; line-height:44px; font-weight:900; color:#16202B; text-align:center; font-variant-numeric:tabular-nums; white-space:nowrap; }
section .cc { position:absolute; margin:0; text-align:center; color:#16202B; }
/* 図の中の注記（点線の箱。対象へ点線を引く）と、差の札（墨の地に白抜き） */
section .nt { position:absolute; margin:0; font-size:28px; line-height:38px; color:#16202B; background:#EEF0F2; border:2px dotted #16202B; padding:6px 14px; }
section .nt b { font-weight:700; }
section .df { position:absolute; margin:0; font-size:30px; line-height:46px; font-weight:700; color:#EEF0F2; background:#16202B; padding:0 16px; text-align:center; white-space:nowrap; font-variant-numeric:tabular-nums; }
/* 表紙 */
section .ttl { position:absolute; left:96px; top:250px; width:900px; margin:0; font-size:88px; line-height:112px; font-weight:900; color:#16202B; }
section .sub { position:absolute; left:96px; top:640px; width:860px; margin:0; font-size:32px; line-height:48px; color:#16202B; }
/* 要点の列 */
section .cols { position:absolute; left:96px; top:244px; width:1728px; display:flex; flex-direction:row; gap:48px; }
section .cl { flex:1; border-top:4px solid #16202B; padding-top:12px; display:flex; flex-direction:column; gap:6px; }
section .cl .t { margin:0; font-size:28px; line-height:36px; font-weight:700; color:#16202B; }
section .cl .v { margin:0; font-size:96px; line-height:100px; font-weight:900; color:#16202B; font-variant-numeric:tabular-nums; }
section .cl .d { margin:0; font-size:28px; line-height:38px; color:#16202B; border-top:2px dotted #7C838A; padding-top:6px; }
/* 構造のつながり（箱と矢印）と、論点の帯 */
section .chain { position:absolute; left:96px; width:1728px; display:flex; flex-direction:row; align-items:stretch; gap:0; }
section .bx { flex:1; border:2px solid #16202B; padding:20px 24px 22px; display:flex; flex-direction:column; gap:2px; }
section .bx .t { margin:0; font-size:28px; line-height:36px; font-weight:700; color:#4E5966; }
section .bx .v { margin:0; font-size:64px; line-height:80px; font-weight:900; color:#16202B; font-variant-numeric:tabular-nums; }
section .bx .d { margin:0; font-size:28px; line-height:38px; color:#16202B; }
section .aw { flex:0 0 72px; display:flex; align-items:center; justify-content:center; }
section .band { position:absolute; left:96px; width:1728px; box-sizing:border-box; margin:0; background:#16202B; color:#EEF0F2; font-size:32px; line-height:44px; font-weight:700; padding:14px 28px; }
/* 数字のタイル（今後の注目点） */
section .tiles { position:absolute; left:96px; top:244px; width:1728px; display:grid; grid-template-columns:repeat(3, 1fr); gap:30px 48px; }
section .tl { border-top:4px solid #16202B; padding-top:10px; display:flex; flex-direction:column; gap:4px; }
section .tl svg { display:block; }
section .tl .t { margin:0; font-size:28px; line-height:36px; font-weight:700; color:#16202B; }
section .tl .v { margin:0; font-size:92px; line-height:100px; font-weight:900; color:#16202B; font-variant-numeric:tabular-nums; white-space:nowrap; }
section .tl .v span { font-size:32px; font-weight:700; }
section .tl .d { margin:0; font-size:28px; line-height:38px; color:#16202B; }
section .tl .d b { font-weight:700; }
/* 表（実績と見通し、計画と実績、選択肢の比較） */
section .tb { position:absolute; left:96px; top:244px; width:1728px; display:grid; }
section .tb p { margin:0; font-size:32px; line-height:42px; color:#16202B; padding:24px 20px 24px 0; border-top:2px solid #C5CBD2; font-variant-numeric:tabular-nums; }
section .tb .h { font-size:28px; line-height:36px; font-weight:700; color:#4E5966; border-top:4px solid #16202B; padding:12px 20px 12px 0; }
section .tb .g { font-weight:700; color:#4E5966; font-size:28px; }
section .tb .n { font-weight:700; }
section .tb .s { border-top:2px solid #16202B; }
section .tb .x { display:inline-block; background:#16202B; color:#EEF0F2; font-weight:700; padding:0 14px; }
/* 項目と値の行（注意・出典） */
section .side { position:absolute; display:flex; flex-direction:column; gap:12px; }
section .kv { flex:1; display:flex; flex-direction:row; align-items:center; gap:24px; border-top:2px solid #C5CBD2; padding:12px 0; }
section .kvk { margin:0; flex:0 0 300px; font-size:28px; line-height:38px; font-weight:700; color:#4E5966; }
section .kvv { margin:0; flex:1; font-size:30px; line-height:44px; color:#16202B; }
```
