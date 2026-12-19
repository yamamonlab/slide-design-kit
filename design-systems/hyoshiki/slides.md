# 写して使う見本（HTML）

見本は普通の HTML（正本）で書いている。どのエージェントでも、[`../kiban/html.md`](../kiban/html.md) の形（`deck.json`・`deck.css`・`slides/*.html`）で書き、`node scripts/render-deck.mjs` で PNG に書き出して確かめる。Claude の Slides で使うときは `node scripts/to-claude-slides.mjs` で変える。Slides の中で直接書くときは、`deck.css` を `project/deck.css` に置き、写真などのパスの先頭に `project/` を付ける。値を hex で直書きしているのは、Slides の中では `var()` を使えないため（普通の HTML でも直書きのまま写す）。

この文書と `README.md` の2つで、ピクトグラムスライドのデッキを作れる。`deck.css`（下にある）をそのまま置き、1枚ずつ `<section id="…">…</section>` を書く。値はすべて hex の直書き（Slides の中では `var()` を使えない）。JavaScript は使わない。

見本の実物：[地震だ、と思ったら](../../samples/jishin/)（防災、11枚）、[パソコンを持ち出すとき](../../samples/mochidashi/)（架空の社内手順、10枚）。

## 1枚の骨組み

```html
<section id="mae">
<p class="k">出る前</p>
<h2>出る前に、6つを確かめる</h2>
<p class="ld">1つでも欠けたら、その日は持ち出さない。</p>
<!-- ここに下の形を1つ置く -->
<p class="src">出典、または「架空の例」</p><p class="pg">4 / 10</p>
</section>
```

- `k`＝場面（いつ・どこで）。`h2`＝行動の言い切り（26字まで、1行）。`ld`＝言いたい1文（36px 太字、1行）。`src`＝出典は毎枚。
- 形は 316px から 960px のあいだに置く。下が空いたら、記号の `width`・`height` を大きくする（文字は大きくしない）。
- 下の見本の `{記号}` には、「記号」の節の `<svg class="pic" …>` を入れる。

## 形

### 3列の行動 — 並ぶ3つ。順番があるときだけ番号

```html
<div class="cols">
<div class="col"><p class="no">1</p>{記号 290}<p class="lbl">まず低く</p><p class="dsc">姿勢を低くする</p></div>
<div class="col">…</div><div class="col">…</div>
</div>
```

番号なしのときは `<p class="no">` を消し、記号を 300 にする。地震の 3・5・7・9枚目、持ち出しの 3・5枚目。

### 行のリスト — 説明が長い3つ

```html
<div class="rows">
<div class="rw"><p class="no">1</p>{記号 170}<div class="tx"><p class="lbl">保管庫に戻して、鍵をかける</p><p class="dsc">机の上や引き出しに、置いたままにしない</p></div></div>
<div class="rw">…</div><div class="rw">…</div>
</div>
```

番号は順番があるときだけ。地震の 6・10枚目、持ち出しの 9枚目。

### 手順の流れ — 4〜6の手順を1本の線で

```html
<div class="flow"><div class="fl"></div><svg aria-label="次へ" class="fe" width="40" height="52" viewBox="0 0 40 52"><polygon points="0,0 40,26 0,52" fill="#1C1C1C"/></svg>
<div class="st"><p class="sn">1</p>{記号 256}<p class="lbl">申請を出す</p><p class="dsc">前の日までに、<br>行き先と期間を書く</p></div>
<div class="st">…</div>
</div>
```

記号は、4つなら 300、5つなら 256、6つなら 220。行動名は7字まで。6つのときは `<div class="flow six">` にする（行動名が 38px になる）。地震の 2枚目、持ち出しの 2枚目。

### やる／やらない — ○と×の対

```html
<div class="pair">
<div class="side"><div class="sh">{ok 64}<p>やる</p></div>
<div class="it">{記号 150}<div class="tx"><p class="lbl">会社のスマホでつなぐ</p><p class="dsc">回線は、会社が用意したものだけ</p></div></div>
<div class="it">…</div><div class="it">…</div></div>
<div class="side"><div class="sh">{ng 64}<p>やらない</p></div>
<div class="it">{禁止を重ねた記号 150}<div class="tx"><p class="lbl">店の無料Wi-Fiにつなぐ</p><p class="dsc">誰でも入れる回線は使わない</p></div></div>
<div class="it">…</div><div class="it">…</div></div>
</div>
```

左右で同じ行に、対になる行動を置く（つなぐ回線／つながない回線）。各3つまで。×の側の行動名は「してしまう行動」をそのまま書き、記号に禁止の円を重ねる。持ち出しの 6枚目。大きな数字の横に縦に積む使い方は、地震の 11枚目（`style="left:1020px;top:270px;width:780px;flex-direction:column;gap:28px;"`）。

### もし〜なら — 起きたことで分ける

```html
<div class="br">
<div class="bi"><div class="stub"></div>{起きたことの記号 160}<div class="if"><p>もし、なくしたら<br>盗まれたら</p></div><svg aria-label="なら" class="pic" width="72" height="56" viewBox="0 0 72 56"><rect x="0" y="20" width="40" height="16" fill="#1C1C1C"/><polygon points="36,0 72,28 36,56" fill="#1C1C1C"/></svg>{行動の記号 160}<div class="tx"><p class="lbl">すぐ電話する</p><p class="dsc">気づいてから1時間以内に、窓口へ</p></div></div>
<div class="bi">…</div><div class="bi">…</div>
</div>
```

2〜3つ。墨の箱に「もし、〜たら」、矢印の右に行動。持ち出しの 7枚目。

### 確認の一覧 — 持ち物・確認事項

```html
<div class="chk">
<div class="ck"><div class="ckh"><svg aria-label="確認" class="pic" width="56" height="56" viewBox="0 0 56 56"><rect x="4" y="4" width="48" height="48" fill="none" stroke="#1C1C1C" stroke-width="8"/><polyline points="13,28 24,40 44,15" fill="none" stroke="#D7261E" stroke-width="8"/></svg><p class="lbl">承認が出ている</p></div><div class="ckb">{記号 190}<p class="dsc">申請に、上長の<br>承認がついている</p></div></div>
<div class="ck">…</div>
</div>
```

3列×2段で6つ。項目名は「〜した」「〜がある」と、確かめた状態で書く。持ち出しの 4枚目。

### 大きな数字 — 守ってほしい時間・回数を1つ

```html
<div class="bigrow"><p class="mega">72</p><p class="megau">時間</p></div>
<p class="bigs">発災後72時間は、<br>救命・救助や消火に<br>とって重要な時間</p>
<p class="bign">補足の1〜2文。</p>
<div class="aside"><!-- 右半分：3列の col を2つ、it を3つ、pair を縦に、のどれか --></div>
```

左に数字と1文、右半分に記号の列を置いて、空きを作らない。この形のときは `ld` を省き、`bigs` が言いたい1文になる。地震の 8・11枚目、持ち出しの 8枚目。

### 二段の時間 — 前と後

`cols` に `col` を2つ（各 `flex:0 0 700px`）、あいだに太い矢印の SVG。記号は 360。地震の 4枚目。

```html
<div class="cols" style="gap:0;align-items:center;">
<div class="col" style="flex:0 0 700px;">{記号 360}<p class="lbl">揺れているあいだ</p><p class="dsc">無理に火を消そうとしない</p></div>
<div style="flex:1;display:flex;justify-content:center;"><svg aria-label="次に" class="pic" width="240" height="120" viewBox="0 0 240 120"><rect x="0" y="50" width="170" height="20" fill="#1C1C1C"/><polygon points="160,14 240,60 160,106" fill="#1C1C1C"/></svg></div>
<div class="col" style="flex:0 0 700px;">{記号 360}<p class="lbl">揺れがおさまってから</p><p class="dsc">火の始末をする</p></div>
</div>
```

### 表紙と締め

```html
<section id="cover">
<svg aria-label="赤い円" style="position:absolute;left:0;top:0;" width="1920" height="1080" viewBox="0 0 1920 1080"><circle cx="1500" cy="500" r="330" fill="#D7261E"/><rect x="0" y="880" width="1920" height="12" fill="#1C1C1C"/><g transform="translate(1250 250) scale(1.56)"><!-- 題材の記号を1つ（320×320 の箱で描いたもの。この位置で円の中心に来る） --></g></svg>
<p class="k">社内の手順</p>
<h1 class="ct">パソコンを<br>持ち出すとき</h1>
<p class="cs">出る前、外で、戻ったら。申請から返却までの手順</p>
</section>
```

表紙は、赤い円（1枚に1つ）と題材の記号1つ、題は2行。締めは、`ct` に持ち帰ってほしい行動を1文、`cs` に連絡先、下の `strip` に要点を3つ。

```html
<p class="k">持ち帰り</p>
<h1 class="ct" style="top:150px;font-size:140px;line-height:170px;">迷ったら、<br>出る前に聞く。</h1>
<p class="cs" style="top:540px;">上長か、窓口へ。</p>
<div class="strip"><p>承認が出てから、<br>持ち出す</p><p>…</p><p>…</p></div>
```

## 記号

記号は 320×320 の箱に描き、スライドに SVG で直接書く。包みは次の1行で、中身を下の一覧から写す。`width`・`height` で大きさを変える。

```html
<svg aria-label="書類" class="pic" width="230" height="230" viewBox="0 0 320 320">…中身…</svg>
```

色は墨 `#1C1C1C`、赤 `#D7261E`、抜き（地の色）`#F7F7F4` の3つだけ。

### 汎用の記号（36種）

```html
<!-- doc｜書類 -->
<polygon points="70,30 196,30 250,84 250,290 70,290" fill="#1C1C1C"/><polyline points="196,30 196,84 250,84" fill="none" stroke="#F7F7F4" stroke-width="8"/><rect x="100" y="124" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="164" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="204" width="76" height="14" fill="#F7F7F4"/>
<!-- approve｜承認 -->
<g transform="translate(-20 0) scale(1)"><polygon points="70,30 196,30 250,84 250,290 70,290" fill="#1C1C1C"/><polyline points="196,30 196,84 250,84" fill="none" stroke="#F7F7F4" stroke-width="8"/><rect x="100" y="124" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="164" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="204" width="76" height="14" fill="#F7F7F4"/></g><circle cx="226" cy="232" r="70" fill="#F7F7F4"/><circle cx="226" cy="232" r="58" fill="#D7261E"/><polyline points="198,232 220,254 256,210" fill="none" stroke="#F7F7F4" stroke-width="16"/>
<!-- note｜台帳に書く -->
<rect x="50" y="40" width="180" height="250" rx="8" fill="#1C1C1C"/><rect x="78" y="40" width="8" height="250" fill="#F7F7F4"/><rect x="106" y="100" width="100" height="14" fill="#F7F7F4"/><rect x="106" y="140" width="100" height="14" fill="#F7F7F4"/><rect x="106" y="180" width="60" height="14" fill="#F7F7F4"/><line x1="290" y1="110" x2="222" y2="212" stroke="#F7F7F4" stroke-width="40" stroke-linecap="round"/><line x1="290" y1="110" x2="222" y2="212" stroke="#D7261E" stroke-width="20" stroke-linecap="round"/>
<!-- cal｜期限 -->
<rect x="50" y="70" width="220" height="214" rx="12" fill="#1C1C1C"/><rect x="96" y="44" width="18" height="52" rx="9" fill="#1C1C1C"/><rect x="206" y="44" width="18" height="52" rx="9" fill="#1C1C1C"/><rect x="66" y="120" width="188" height="148" fill="#F7F7F4"/><rect x="79" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="123" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="167" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="211" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="79" y="175" width="30" height="30" fill="#1C1C1C"/><rect x="123" y="175" width="30" height="30" fill="#1C1C1C"/><rect x="167" y="175" width="30" height="30" fill="#D7261E"/><rect x="211" y="175" width="30" height="30" fill="#1C1C1C"/><rect x="79" y="217" width="30" height="30" fill="#1C1C1C"/><rect x="123" y="217" width="30" height="30" fill="#1C1C1C"/><rect x="167" y="217" width="30" height="30" fill="#1C1C1C"/><rect x="211" y="217" width="30" height="30" fill="#1C1C1C"/>
<!-- clock｜時間 -->
<circle cx="160" cy="160" r="112" fill="none" stroke="#1C1C1C" stroke-width="20"/><line x1="160" y1="160" x2="160" y2="92" stroke="#1C1C1C" stroke-width="18" stroke-linecap="round"/><line x1="160" y1="160" x2="212" y2="190" stroke="#D7261E" stroke-width="18" stroke-linecap="round"/>
<!-- pc｜パソコン -->
<rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/>
<!-- lock｜画面をロックする -->
<rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/><rect x="128" y="132" width="64" height="50" rx="6" fill="#D7261E"/><path d="M142 134 v-12 a18 18 0 0 1 36 0 v12" fill="none" stroke="#D7261E" stroke-width="12"/>
<!-- sp｜スマホ -->
<rect x="100" y="40" width="120" height="240" rx="18" fill="#1C1C1C"/><rect x="114" y="70" width="92" height="170" fill="#F7F7F4"/>
<!-- call｜電話する -->
<rect x="56" y="52" width="70" height="92" rx="22" fill="#1C1C1C" transform="rotate(-12 91 98)"/><rect x="178" y="196" width="92" height="70" rx="22" fill="#1C1C1C" transform="rotate(-12 224 231)"/><path d="M84 120 C 90 196, 132 236, 208 244" fill="none" stroke="#1C1C1C" stroke-width="34"/><path d="M165 98 A 74 74 0 0 1 222 155" fill="none" stroke="#D7261E" stroke-width="14"/><path d="M175 55 A 118 118 0 0 1 265 145" fill="none" stroke="#D7261E" stroke-width="14"/>
<!-- mail｜メール -->
<rect x="40" y="86" width="240" height="164" rx="8" fill="#1C1C1C"/><polyline points="46,96 160,182 274,96" fill="none" stroke="#F7F7F4" stroke-width="12"/>
<!-- usb｜USBメモリ -->
<rect x="110" y="120" width="100" height="170" rx="14" fill="#1C1C1C"/><rect x="128" y="40" width="64" height="86" fill="#1C1C1C"/><rect x="141" y="62" width="14" height="24" fill="#F7F7F4"/><rect x="165" y="62" width="14" height="24" fill="#F7F7F4"/>
<!-- wifi｜Wi-Fi -->
<circle cx="160" cy="246" r="18" fill="#1C1C1C"/><path d="M116 202 A 62 62 0 0 1 204 202" fill="none" stroke="#1C1C1C" stroke-width="22"/><path d="M81 167 A 112 112 0 0 1 239 167" fill="none" stroke="#1C1C1C" stroke-width="22"/><path d="M45 131 A 162 162 0 0 1 275 131" fill="none" stroke="#1C1C1C" stroke-width="22"/>
<!-- charger｜充電器 -->
<rect x="100" y="104" width="120" height="116" rx="14" fill="#1C1C1C"/><rect x="126" y="52" width="20" height="58" fill="#1C1C1C"/><rect x="174" y="52" width="20" height="58" fill="#1C1C1C"/><path d="M160 218 v26 q0 38 50 38 h80" fill="none" stroke="#1C1C1C" stroke-width="14"/>
<!-- update｜更新する -->
<path d="M254 126 A 100 100 0 1 1 110 73" fill="none" stroke="#1C1C1C" stroke-width="24"/><polygon points="98,30 186,56 122,116" fill="#D7261E"/>
<!-- power｜電源を切る -->
<path d="M210 83 A 100 100 0 1 1 110 83" fill="none" stroke="#1C1C1C" stroke-width="24"/><rect x="148" y="36" width="24" height="120" fill="#D7261E"/>
<!-- pass｜パスワード -->
<rect x="30" y="106" width="260" height="108" rx="16" fill="none" stroke="#1C1C1C" stroke-width="16"/><circle cx="82" cy="160" r="17" fill="#1C1C1C"/><circle cx="134" cy="160" r="17" fill="#1C1C1C"/><circle cx="186" cy="160" r="17" fill="#1C1C1C"/><rect x="226" y="132" width="12" height="56" fill="#D7261E"/>
<!-- key｜鍵 -->
<circle cx="100" cy="160" r="52" fill="none" stroke="#1C1C1C" stroke-width="28"/><rect x="150" y="147" width="144" height="26" fill="#1C1C1C"/><rect x="232" y="172" width="22" height="38" fill="#1C1C1C"/><rect x="270" y="172" width="22" height="28" fill="#1C1C1C"/>
<!-- safe｜保管庫に鍵をかける -->
<rect x="60" y="40" width="200" height="236" fill="none" stroke="#1C1C1C" stroke-width="16"/><rect x="156" y="40" width="8" height="236" fill="#1C1C1C"/><rect x="76" y="280" width="26" height="14" fill="#1C1C1C"/><rect x="218" y="280" width="26" height="14" fill="#1C1C1C"/><rect x="118" y="146" width="84" height="74" fill="#F7F7F4"/><rect x="126" y="160" width="68" height="54" rx="6" fill="#D7261E"/><path d="M141 162 v-14 a19 19 0 0 1 38 0 v14" fill="none" stroke="#D7261E" stroke-width="12"/>
<!-- bag｜かばん -->
<rect x="60" y="110" width="200" height="160" rx="14" fill="#1C1C1C"/><path d="M116 112 v-28 a14 14 0 0 1 14 -14 h60 a14 14 0 0 1 14 14 v28" fill="none" stroke="#1C1C1C" stroke-width="16"/><rect x="60" y="176" width="200" height="10" fill="#F7F7F4"/>
<!-- card｜社員証 -->
<rect x="150" y="16" width="20" height="62" fill="#1C1C1C"/><rect x="88" y="70" width="144" height="214" rx="14" fill="#1C1C1C"/><rect x="134" y="86" width="52" height="12" rx="6" fill="#F7F7F4"/><circle cx="160" cy="150" r="26" fill="#F7F7F4"/><rect x="120" y="184" width="80" height="44" rx="20" fill="#F7F7F4"/><rect x="116" y="246" width="88" height="12" fill="#F7F7F4"/>
<!-- folder｜共有フォルダに入れる -->
<polygon points="40,96 130,96 152,122 280,122 280,276 40,276" fill="#1C1C1C"/><rect x="207" y="14" width="16" height="50" fill="#D7261E"/><polygon points="187,58 243,58 215,98" fill="#D7261E"/>
<!-- trash｜消す・捨てる -->
<polygon points="80,112 240,112 224,290 96,290" fill="#1C1C1C"/><rect x="60" y="76" width="200" height="24" fill="#1C1C1C"/><rect x="130" y="48" width="60" height="30" rx="6" fill="#1C1C1C"/><rect x="122" y="140" width="12" height="122" fill="#F7F7F4"/><rect x="154" y="140" width="12" height="122" fill="#F7F7F4"/><rect x="186" y="140" width="12" height="122" fill="#F7F7F4"/>
<!-- person｜人 -->
<g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g>
<!-- pair｜引き継ぐ・渡す -->
<g fill="#1C1C1C"><circle cx="72" cy="90" r="28"/><rect x="42" y="126" width="60" height="100" rx="24"/><rect x="44" y="210" width="22" height="100" rx="10"/><rect x="78" y="210" width="22" height="100" rx="10"/></g><g fill="#1C1C1C"><circle cx="248" cy="90" r="28"/><rect x="218" y="126" width="60" height="100" rx="24"/><rect x="220" y="210" width="22" height="100" rx="10"/><rect x="254" y="210" width="22" height="100" rx="10"/></g><rect x="136" y="162" width="48" height="16" fill="#D7261E"/><polygon points="140,142 112,170 140,198" fill="#D7261E"/><polygon points="180,142 208,170 180,198" fill="#D7261E"/>
<!-- ask｜聞く・知らせる -->
<g fill="#1C1C1C"><circle cx="104" cy="90" r="28"/><rect x="74" y="126" width="60" height="100" rx="24"/><rect x="76" y="210" width="22" height="100" rx="10"/><rect x="110" y="210" width="22" height="100" rx="10"/></g><rect x="170" y="44" width="124" height="84" rx="18" fill="#D7261E"/><polygon points="188,120 180,160 222,124" fill="#D7261E"/>
<!-- meet｜会議 -->
<circle cx="84" cy="112" r="24" fill="#1C1C1C"/><rect x="54" y="142" width="60" height="70" rx="20" fill="#1C1C1C"/><circle cx="160" cy="112" r="24" fill="#1C1C1C"/><rect x="130" y="142" width="60" height="70" rx="20" fill="#1C1C1C"/><circle cx="236" cy="112" r="24" fill="#1C1C1C"/><rect x="206" y="142" width="60" height="70" rx="20" fill="#1C1C1C"/><rect x="30" y="200" width="260" height="24" fill="#1C1C1C"/><rect x="52" y="224" width="16" height="68" fill="#1C1C1C"/><rect x="252" y="224" width="16" height="68" fill="#1C1C1C"/>
<!-- check｜確かめる -->
<circle cx="138" cy="138" r="84" fill="none" stroke="#1C1C1C" stroke-width="22"/><line x1="204" y1="204" x2="276" y2="276" stroke="#1C1C1C" stroke-width="32" stroke-linecap="round"/><polyline points="100,140 128,168 178,110" fill="none" stroke="#D7261E" stroke-width="18"/>
<!-- ok｜やる（○） -->
<circle cx="160" cy="160" r="106" fill="none" stroke="#1C1C1C" stroke-width="34"/>
<!-- ng｜やらない（×） -->
<line x1="66" y1="66" x2="254" y2="254" stroke="#D7261E" stroke-width="38"/><line x1="254" y1="66" x2="66" y2="254" stroke="#D7261E" stroke-width="38"/>
<!-- ban｜禁止の円（重ねる） -->
<circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/>
<!-- warn｜注意 -->
<polygon points="160,44 292,276 28,276" fill="#1C1C1C" stroke="#1C1C1C" stroke-width="16" stroke-linejoin="round"/><rect x="148" y="116" width="24" height="88" fill="#F7F7F4"/><circle cx="160" cy="238" r="14" fill="#F7F7F4"/>
<!-- eye｜見られている -->
<path d="M30 160 Q 160 40 290 160 Q 160 280 30 160 Z" fill="#1C1C1C"/><circle cx="160" cy="160" r="50" fill="#F7F7F4"/><circle cx="160" cy="160" r="24" fill="#D7261E"/>
<!-- home｜自宅 -->
<polygon points="160,36 296,154 24,154" fill="#1C1C1C"/><rect x="60" y="150" width="200" height="140" fill="#1C1C1C"/><rect x="134" y="198" width="52" height="92" fill="#F7F7F4"/>
<!-- office｜会社 -->
<rect x="80" y="40" width="160" height="250" fill="#1C1C1C"/><rect x="100" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="100" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="100" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="100" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="136" y="244" width="48" height="46" fill="#F7F7F4"/>
<!-- train｜電車 -->
<rect x="70" y="36" width="180" height="214" rx="30" fill="#1C1C1C"/><rect x="94" y="68" width="132" height="84" rx="8" fill="#F7F7F4"/><circle cx="112" cy="202" r="14" fill="#F7F7F4"/><circle cx="208" cy="202" r="14" fill="#F7F7F4"/><line x1="104" y1="250" x2="72" y2="298" stroke="#1C1C1C" stroke-width="16"/><line x1="216" y1="250" x2="248" y2="298" stroke="#1C1C1C" stroke-width="16"/>
<!-- cup｜喫茶店 -->
<circle cx="232" cy="186" r="36" fill="none" stroke="#1C1C1C" stroke-width="16"/><polygon points="64,130 232,130 214,268 82,268" fill="#1C1C1C"/><rect x="44" y="276" width="208" height="14" fill="#1C1C1C"/><path d="M118 104 q-18 -22 0 -44" fill="none" stroke="#1C1C1C" stroke-width="12"/><path d="M172 104 q-18 -22 0 -44" fill="none" stroke="#1C1C1C" stroke-width="12"/>
```

### 足して作る

- **禁止にする**：記号の後ろに `ban` の中身を足す。中の記号が大きいときは `<g transform="translate(32 40) scale(0.8)">…</g>` で包んで小さくする。禁止の円の半径は、箱の4割（128px）まで（`ban` は 122px）。円と斜線が箱からはみ出さないようにする。
- **動きを足す**：赤の矢印 `<rect x="228" y="152" width="44" height="16" fill="#D7261E"/><polygon points="266,132 302,160 266,188" fill="#D7261E"/>`。中の記号は `<g transform="translate(-40 0)">…</g>` で左へ寄せる（申請を出す、持ち出す）。
- **状態を足す**：`pc` の画面（x 76〜244、y 86〜198）の中に、赤い鍵・割れ目・三角を置く（`lock` が例）。
- **人を足す**：`person` の中身を `<g transform="translate(x y) scale(0.6)">` で小さくして、物の横に置く。
- 新しい記号も同じ作り方で描く：墨の面（線は 14〜24px）、角は立てる、人は「頭の円＋丸めた胴＋脚」、顔と指は描かない、文字は入れない、赤は手がかり1つだけ。箱（320×320）からはみ出さない。
- 防災の記号（23種）と、上を組み合わせた記号（17種）は [`pictograms.md`](pictograms.md) にある。

## deck.css

デッキの `project/deck.css` にそのまま置く。

```css
/* ピクトグラムスライド：太いゴシック、赤は行動の手がかりだけ、幾何学の記号で伝える。最小文字24px */
section { background:#F7F7F4; color:#1C1C1C; font-family:'Noto Sans JP','Noto Sans CJK JP',sans-serif; font-weight:400; padding:0; position:relative; overflow:hidden; }
section p { margin:0; }
/* 見出し：場面（k）→ 行動の言い切り（h2）→ 言いたい1文（ld） */
section .k { position:absolute; left:120px; top:84px; width:1680px; font-size:28px; line-height:36px; font-weight:700; color:#5C5C59; letter-spacing:0.08em; }
section h2 { position:absolute; left:120px; top:124px; width:1700px; margin:0; font-size:64px; line-height:84px; font-weight:900; color:#1C1C1C; }
section .ld { position:absolute; left:120px; top:216px; width:1680px; font-size:36px; line-height:52px; font-weight:700; color:#1C1C1C; }
section .src { position:absolute; left:120px; top:1000px; width:1480px; font-size:24px; line-height:32px; color:#5C5C59; }
section .pg { position:absolute; left:1640px; top:1000px; width:160px; text-align:right; font-size:24px; line-height:32px; color:#5C5C59; }
/* 共通の部品：記号・行動名・説明・番号 */
section .pic { flex:none; display:block; }
section .lbl { font-size:46px; line-height:60px; font-weight:900; color:#1C1C1C; }
section .dsc { margin-top:6px; font-size:30px; line-height:44px; color:#1C1C1C; }
section .no { font-size:64px; line-height:68px; font-weight:900; color:#1C1C1C; }
section .tx { flex:1; }
/* 3列の行動 */
section .cols { position:absolute; left:120px; top:316px; width:1680px; display:flex; flex-direction:row; gap:60px; }
section .col { flex:1; display:flex; flex-direction:column; border-top:8px solid #1C1C1C; padding-top:16px; }
section .col .pic { align-self:center; margin:8px 0; }
/* 行のリスト */
section .rows { position:absolute; left:120px; top:316px; width:1680px; display:flex; flex-direction:column; }
section .rw { display:flex; flex-direction:row; align-items:center; gap:40px; border-top:6px solid #1C1C1C; padding:14px 0; }
section .rw .no { flex:0 0 60px; }
section .rw .lbl { font-size:44px; line-height:58px; }
/* 手順の流れ（4〜6） */
section .flow { position:absolute; left:120px; top:332px; width:1680px; display:flex; flex-direction:row; }
section .fl { position:absolute; left:0; top:32px; width:1680px; height:8px; background:#1C1C1C; }
section .fe { position:absolute; left:1676px; top:10px; }
section .st { flex:1; display:flex; flex-direction:column; padding-right:28px; }
section .sn { position:relative; width:72px; height:72px; border-radius:36px; background:#1C1C1C; color:#F7F7F4; font-size:40px; line-height:72px; font-weight:900; text-align:center; }
section .st .pic { margin:24px 0 12px 0; }
section .st .lbl { font-size:42px; line-height:56px; }
section .flow.six .st .lbl { font-size:38px; line-height:52px; } /* 手順が6つのときは <div class="flow six"> */
section .st .dsc { font-size:30px; line-height:44px; }
/* やる／やらない（○と×の対） */
section .pair { position:absolute; left:120px; top:316px; width:1680px; display:flex; flex-direction:row; gap:60px; }
section .side { flex:1; display:flex; flex-direction:column; border-top:8px solid #1C1C1C; }
section .sh { display:flex; flex-direction:row; align-items:center; gap:20px; padding:14px 0; }
section .sh p { font-size:44px; line-height:60px; font-weight:900; }
section .it { display:flex; flex-direction:row; align-items:center; gap:28px; border-top:3px solid #1C1C1C; padding:10px 0; }
section .it .lbl { font-size:38px; line-height:50px; }
section .it .dsc { margin-top:2px; font-size:28px; line-height:40px; }
/* もし〜なら（分岐） */
section .br { position:absolute; left:120px; top:316px; width:1680px; display:flex; flex-direction:column; gap:24px; border-left:8px solid #1C1C1C; padding:8px 0; }
section .bi { display:flex; flex-direction:row; align-items:center; gap:28px; }
section .stub { flex:0 0 40px; height:8px; background:#1C1C1C; }
section .if { flex:0 0 440px; box-sizing:border-box; min-height:172px; display:flex; align-items:center; background:#1C1C1C; padding:20px 32px; }
section .if p { font-size:38px; line-height:52px; font-weight:900; color:#F7F7F4; }
section .bi .lbl { font-size:42px; line-height:56px; }
section .bi .dsc { font-size:28px; line-height:40px; }
/* 確認の一覧（持ち物・確認事項） */
section .chk { position:absolute; left:120px; top:316px; width:1680px; display:grid; grid-template-columns:1fr 1fr 1fr; column-gap:60px; row-gap:28px; }
section .ck { border-top:6px solid #1C1C1C; padding-top:14px; display:flex; flex-direction:column; gap:8px; }
section .ckh { display:flex; flex-direction:row; align-items:center; gap:18px; }
section .ckh .lbl { font-size:38px; line-height:50px; }
section .ckb { display:flex; flex-direction:row; align-items:center; gap:24px; }
section .ckb .dsc { flex:1; margin-top:0; font-size:28px; line-height:40px; }
/* 大きな数字 */
section .bigrow { position:absolute; left:120px; top:300px; display:flex; flex-direction:row; align-items:flex-end; }
section .mega { font-size:260px; line-height:250px; font-weight:900; color:#D7261E; letter-spacing:-0.02em; }
section .megau { margin:0 0 20px 12px; font-size:80px; line-height:90px; font-weight:900; color:#D7261E; }
section .bigs { position:absolute; left:120px; top:580px; width:860px; font-size:46px; line-height:64px; font-weight:900; color:#1C1C1C; }
section .bign { position:absolute; left:120px; top:790px; width:860px; font-size:30px; line-height:46px; color:#1C1C1C; }
section .aside { position:absolute; left:1060px; top:316px; width:740px; display:flex; flex-direction:column; }
/* 表紙と締め */
section .ct { position:absolute; left:120px; top:330px; width:1100px; margin:0; font-size:150px; line-height:176px; font-weight:900; color:#1C1C1C; }
section .cs { position:absolute; left:120px; top:720px; width:1000px; font-size:36px; line-height:54px; font-weight:700; color:#1C1C1C; }
section .strip { position:absolute; left:120px; top:800px; width:1680px; display:flex; flex-direction:row; gap:60px; }
section .strip p { flex:1; border-top:8px solid #1C1C1C; padding-top:16px; font-size:36px; line-height:50px; font-weight:900; }
```
