# 記号のセット

見本デッキで使った記号。SVG（viewBox 0 0 320 320）をそのまま写し、`#1C1C1C`（墨）と `#D7261E`（赤）、抜きの `#F7F7F4`（地の色）だけを使う。表示する大きさは width/height で変える。

- **防災（23種）**：見本「地震だ、と思ったら」で使ったもの。
- **仕事と日常（36種）**：書類・機器・鍵・人・しるし・場所。`slides.md` にも同じものがある。
- **組み合わせ（17種）**：上の記号に、禁止の円・矢印・状態を足したもの。見本「パソコンを持ち出すとき」で使った。

# 防災

## まず低く（`low`）

```html
<svg aria-label="姿勢を低くする人" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="30" y="292" width="260" height="10" fill="#1C1C1C"/><g fill="#1C1C1C"><circle cx="168" cy="150" r="30"/><rect x="110" y="188" width="112" height="58" rx="29"/><rect x="110" y="226" width="56" height="60" rx="22"/><rect x="186" y="226" width="44" height="60" rx="20"/></g><rect x="52" y="60" width="14" height="110" fill="#D7261E"/><polygon points="30,160 88,160 59,206" fill="#D7261E"/></svg>
```

## 机の下で頭を守る（`head`）

```html
<svg aria-label="机の下で頭を守る人" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="30" y="292" width="260" height="10" fill="#1C1C1C"/><rect x="40" y="138" width="240" height="18" fill="#1C1C1C"/><rect x="52" y="156" width="16" height="136" fill="#1C1C1C"/><rect x="252" y="156" width="16" height="136" fill="#1C1C1C"/><g transform="translate(32 76) scale(0.75)" fill="#1C1C1C"><circle cx="168" cy="150" r="30"/><rect x="110" y="188" width="112" height="58" rx="29"/><rect x="110" y="226" width="56" height="60" rx="22"/><rect x="186" y="226" width="44" height="60" rx="20"/></g><path d="M108 222 C 108 160, 180 160, 180 222" fill="none" stroke="#1C1C1C" stroke-width="16" stroke-linecap="round"/><rect x="90" y="48" width="30" height="30" fill="#D7261E" transform="rotate(20 105 63)"/><rect x="196" y="70" width="24" height="24" fill="#D7261E" transform="rotate(-15 208 82)"/></svg>
```

## 机の脚を握る（`hold`）

```html
<svg aria-label="机の脚を握る人" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="30" y="292" width="260" height="10" fill="#1C1C1C"/><rect x="40" y="138" width="240" height="18" fill="#1C1C1C"/><rect x="52" y="156" width="16" height="136" fill="#1C1C1C"/><rect x="252" y="156" width="16" height="136" fill="#1C1C1C"/><g transform="translate(32 76) scale(0.75)" fill="#1C1C1C"><circle cx="168" cy="150" r="30"/><rect x="110" y="188" width="112" height="58" rx="29"/><rect x="110" y="226" width="56" height="60" rx="22"/><rect x="186" y="226" width="44" height="60" rx="20"/></g><line x1="200" y1="236" x2="250" y2="236" stroke="#1C1C1C" stroke-width="16" stroke-linecap="round"/><circle cx="258" cy="236" r="16" fill="#D7261E"/></svg>
```

## 寝室：枕や布団で頭を守る（`bed`）

```html
<svg aria-label="枕や布団で頭を守る人" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="30" y="230" width="260" height="22" fill="#1C1C1C"/><rect x="30" y="180" width="18" height="110" fill="#1C1C1C"/><rect x="272" y="210" width="18" height="80" fill="#1C1C1C"/><rect x="120" y="196" width="150" height="34" rx="12" fill="#1C1C1C"/><circle cx="90" cy="206" r="26" fill="#1C1C1C"/><rect x="52" y="150" width="84" height="40" rx="10" fill="#D7261E"/></svg>
```

## トイレ・浴室：ドアを開けておく（`bath`）

```html
<svg aria-label="トイレや浴室でドアを開けておく" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="40" width="150" height="250" fill="none" stroke="#1C1C1C" stroke-width="14"/><polygon points="67,47 140,74 140,316 67,283" fill="#1C1C1C"/><rect x="196" y="150" width="80" height="16" fill="#D7261E"/><polygon points="270,130 306,158 270,186" fill="#D7261E"/></svg>
```

## 2階：あわてて降りない（`stairs`）

```html
<svg aria-label="あわてて1階に降りない" class="pic" width="230" height="230" viewBox="0 0 320 320"><polygon points="30,290 30,250 90,250 90,210 150,210 150,170 210,170 210,130 290,130 290,290" fill="#1C1C1C"/><circle cx="250" cy="40" r="22" fill="#1C1C1C"/><rect x="228" y="66" width="44" height="64" rx="16" fill="#1C1C1C"/><line x1="40" y1="120" x2="200" y2="280" stroke="#D7261E" stroke-width="18"/><circle cx="120" cy="200" r="92" fill="none" stroke="#D7261E" stroke-width="16"/></svg>
```

## 揺れている間は火を消そうとしない（`fire1`）

```html
<svg aria-label="揺れている間は無理に火を消さない" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="200" width="200" height="90" fill="#1C1C1C"/><rect x="90" y="160" width="140" height="40" rx="6" fill="#1C1C1C"/><path d="M160 70 C 130 110, 120 130, 140 155 C 150 140, 150 125, 160 115 C 170 130, 175 140, 180 155 C 200 130, 190 105, 160 70 Z" fill="#D7261E"/><circle cx="160" cy="245" r="0" fill="#1C1C1C"/></svg>
```

## おさまってから火の始末（`fire2`）

```html
<svg aria-label="揺れがおさまってから火を止める" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="200" width="200" height="90" fill="#1C1C1C"/><rect x="90" y="160" width="140" height="40" rx="6" fill="#1C1C1C"/><circle cx="160" cy="110" r="44" fill="none" stroke="#1C1C1C" stroke-width="14"/><rect x="153" y="66" width="14" height="44" fill="#1C1C1C"/><path d="M222 70 A 70 70 0 0 1 228 150" fill="none" stroke="#D7261E" stroke-width="12"/><polygon points="212,150 244,150 228,176" fill="#D7261E"/></svg>
```

## 塀や看板から離れる（`wall`）

```html
<svg aria-label="ブロック塀から離れる" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="30" y="250" width="58" height="36" fill="#1C1C1C"/><rect x="92" y="250" width="58" height="36" fill="#1C1C1C"/><rect x="154" y="250" width="58" height="36" fill="#1C1C1C"/><rect x="61" y="210" width="58" height="36" fill="#1C1C1C"/><rect x="123" y="210" width="58" height="36" fill="#1C1C1C"/><rect x="185" y="210" width="58" height="36" fill="#1C1C1C"/><rect x="30" y="170" width="58" height="36" fill="#1C1C1C"/><rect x="92" y="170" width="58" height="36" fill="#1C1C1C"/><rect x="154" y="170" width="58" height="36" fill="#1C1C1C"/><rect x="61" y="130" width="58" height="36" fill="#1C1C1C"/><rect x="123" y="130" width="58" height="36" fill="#1C1C1C"/><rect x="185" y="130" width="58" height="36" fill="#1C1C1C"/><rect x="30" y="90" width="58" height="36" fill="#1C1C1C"/><rect x="92" y="90" width="58" height="36" fill="#1C1C1C"/><rect x="154" y="90" width="58" height="36" fill="#1C1C1C"/><rect x="200" y="60" width="44" height="30" fill="#D7261E" transform="rotate(25 222 75)"/><rect x="230" y="120" width="40" height="26" fill="#D7261E" transform="rotate(-20 250 133)"/></svg>
```

## かばんで頭を守る（`bag`）

```html
<svg aria-label="かばんで頭を守る人" class="pic" width="230" height="230" viewBox="0 0 320 320"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g><rect x="104" y="30" width="112" height="34" rx="8" fill="#D7261E"/><rect x="118" y="60" width="14" height="70" fill="#1C1C1C"/><rect x="188" y="60" width="14" height="70" fill="#1C1C1C"/></svg>
```

## 丈夫なビルに入る（`bldg`）

```html
<svg aria-label="丈夫なビルに入る" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="120" y="40" width="160" height="250" fill="#1C1C1C"/><rect x="140" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="184" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="228" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="140" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="184" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="228" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="140" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="184" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="228" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="140" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="184" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="228" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="176" y="240" width="48" height="50" fill="#F7F7F4"/><rect x="30" y="200" width="60" height="16" fill="#D7261E"/><polygon points="86,184 116,208 86,232" fill="#D7261E"/></svg>
```

## 座席で頭を守る（`seat`）

```html
<svg aria-label="座席で頭を守る" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="40" y="200" width="200" height="24" fill="#1C1C1C"/><rect x="40" y="120" width="24" height="104" fill="#1C1C1C"/><rect x="60" y="224" width="14" height="70" fill="#1C1C1C"/><rect x="206" y="224" width="14" height="70" fill="#1C1C1C"/><circle cx="140" cy="110" r="26" fill="#1C1C1C"/><rect x="112" y="140" width="56" height="64" rx="18" fill="#1C1C1C"/><rect x="150" y="190" width="70" height="22" rx="10" fill="#1C1C1C"/><rect x="200" y="200" width="22" height="90" rx="10" fill="#1C1C1C"/><rect x="96" y="58" width="90" height="28" rx="6" fill="#D7261E"/></svg>
```

## つり革・手すりにつかまる（`strap`）

```html
<svg aria-label="手すりにつかまる" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="40" y="30" width="240" height="12" fill="#1C1C1C"/><circle cx="200" cy="78" r="18" fill="none" stroke="#D7261E" stroke-width="10"/><rect x="196" y="42" width="8" height="20" fill="#1C1C1C"/><circle cx="150" cy="130" r="26" fill="#1C1C1C"/><rect x="122" y="160" width="56" height="80" rx="20" fill="#1C1C1C"/><line x1="170" y1="170" x2="196" y2="96" stroke="#1C1C1C" stroke-width="16" stroke-linecap="round"/><rect x="124" y="226" width="20" height="70" rx="9" fill="#1C1C1C"/><rect x="156" y="226" width="20" height="70" rx="9" fill="#1C1C1C"/></svg>
```

## 改札へ向かわず待つ（`gate`）

```html
<svg aria-label="改札へ向かわず待つ" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="40" y="150" width="40" height="140" fill="#1C1C1C"/><rect x="180" y="150" width="40" height="140" fill="#1C1C1C"/><rect x="80" y="196" width="40" height="14" fill="#1C1C1C"/><rect x="140" y="196" width="40" height="14" fill="#1C1C1C"/><circle cx="130" cy="210" r="96" fill="none" stroke="#D7261E" stroke-width="14"/><line x1="62" y1="142" x2="198" y2="278" stroke="#D7261E" stroke-width="14"/><circle cx="276" cy="160" r="20" fill="#1C1C1C"/><rect x="256" y="184" width="40" height="60" rx="14" fill="#1C1C1C"/><rect x="258" y="236" width="14" height="56" fill="#1C1C1C"/><rect x="280" y="236" width="14" height="56" fill="#1C1C1C"/></svg>
```

## 海から高いところへ（`wave`）

```html
<svg aria-label="海から高いところへ" class="pic" width="230" height="230" viewBox="0 0 320 320"><path d="M20 230 Q 55 200 90 230 T 160 230" fill="none" stroke="#1C1C1C" stroke-width="14"/><path d="M20 270 Q 55 240 90 270 T 160 270" fill="none" stroke="#1C1C1C" stroke-width="14"/><polygon points="170,290 300,290 300,120" fill="#1C1C1C"/><line x1="120" y1="170" x2="250" y2="90" stroke="#D7261E" stroke-width="16"/><polygon points="240,66 282,72 258,108" fill="#D7261E"/></svg>
```

## 崖や斜面から離れる（`cliff`）

```html
<svg aria-label="崖や斜面から離れる" class="pic" width="230" height="230" viewBox="0 0 320 320"><polygon points="20,290 20,60 160,290" fill="#1C1C1C"/><circle cx="150" cy="190" r="18" fill="#D7261E"/><circle cx="186" cy="250" r="14" fill="#D7261E"/><rect x="200" y="160" width="70" height="16" fill="#D7261E"/><polygon points="266,142 300,168 266,194" fill="#D7261E"/></svg>
```

## 玄関のドアを開ける（`door`）

```html
<svg aria-label="玄関のドアを開けておく" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="90" y="50" width="140" height="240" fill="none" stroke="#1C1C1C" stroke-width="14"/><polygon points="97,57 160,82 160,312 97,283" fill="#1C1C1C"/><rect x="196" y="160" width="80" height="16" fill="#D7261E"/><polygon points="270,140 306,168 270,196" fill="#D7261E"/></svg>
```

## 窓を開けて換気（`gas`）

```html
<svg aria-label="ガスを使わず窓を開けて換気" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="50" y="60" width="220" height="220" fill="none" stroke="#1C1C1C" stroke-width="14"/><line x1="160" y1="60" x2="160" y2="280" stroke="#1C1C1C" stroke-width="10"/><rect x="57" y="67" width="96" height="206" fill="#1C1C1C"/><path d="M180 130 q 20 -14 40 0 t 40 0" fill="none" stroke="#D7261E" stroke-width="10"/><path d="M180 170 q 20 -14 40 0 t 40 0" fill="none" stroke="#D7261E" stroke-width="10"/><path d="M180 210 q 20 -14 40 0 t 40 0" fill="none" stroke="#D7261E" stroke-width="10"/></svg>
```

## エレベーターを使わない（`elev`）

```html
<svg aria-label="動いていてもエレベーターを使わない" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="100" y="90" width="120" height="180" fill="none" stroke="#1C1C1C" stroke-width="14"/><rect x="113" y="103" width="44" height="154" fill="#1C1C1C"/><rect x="163" y="103" width="44" height="154" fill="#1C1C1C"/><circle cx="160" cy="180" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="94" x2="246" y2="266" stroke="#D7261E" stroke-width="16"/></svg>
```

## 硬い物でたたく（`hammer`）

```html
<svg aria-label="硬い物でたたく" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="30" y="40" width="30" height="260" fill="#1C1C1C"/><line x1="270" y1="300" x2="110" y2="190" stroke="#1C1C1C" stroke-width="24"/><line x1="72" y1="235" x2="138" y2="150" stroke="#1C1C1C" stroke-width="48"/><path d="M84 112 A 70 70 0 0 1 134 162" fill="none" stroke="#D7261E" stroke-width="14"/><path d="M94 74 A 110 110 0 0 1 172 152" fill="none" stroke="#D7261E" stroke-width="14"/><path d="M105 35 A 150 150 0 0 1 211 141" fill="none" stroke="#D7261E" stroke-width="14"/></svg>
```

## 音の鳴るアプリ（`phone`）

```html
<svg aria-label="音を鳴らす" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="90" y="50" width="120" height="230" rx="18" fill="#1C1C1C"/><rect x="104" y="80" width="92" height="160" fill="#F7F7F4"/><path d="M232 120 A 50 50 0 0 1 232 200" fill="none" stroke="#D7261E" stroke-width="12"/><path d="M256 96 A 80 80 0 0 1 256 224" fill="none" stroke="#D7261E" stroke-width="12"/></svg>
```

## とどまる（`stay`）

```html
<svg aria-label="建物の中にとどまる人" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="50" y="50" width="220" height="240" fill="#1C1C1C"/><rect x="74" y="76" width="28" height="28" fill="#F7F7F4"/><rect x="122" y="76" width="28" height="28" fill="#F7F7F4"/><rect x="170" y="76" width="28" height="28" fill="#F7F7F4"/><rect x="218" y="76" width="28" height="28" fill="#F7F7F4"/><rect x="104" y="132" width="112" height="158" fill="#F7F7F4"/><g transform="translate(64 100) scale(0.6)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g></svg>
```

## 一斉に帰る（`rush`）

```html
<svg aria-label="道にあふれる人" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(-60 96) scale(0.62)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g><g transform="translate(14 96) scale(0.62)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g><g transform="translate(88 96) scale(0.62)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g><g transform="translate(162 96) scale(0.62)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g><rect x="20" y="292" width="280" height="10" fill="#1C1C1C"/><rect x="40" y="50" width="200" height="16" fill="#D7261E"/><polygon points="234,30 270,58 234,86" fill="#D7261E"/></svg>
```

# 仕事と日常

## 書類（`doc`）

```html
<svg aria-label="書類" class="pic" width="230" height="230" viewBox="0 0 320 320"><polygon points="70,30 196,30 250,84 250,290 70,290" fill="#1C1C1C"/><polyline points="196,30 196,84 250,84" fill="none" stroke="#F7F7F4" stroke-width="8"/><rect x="100" y="124" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="164" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="204" width="76" height="14" fill="#F7F7F4"/></svg>
```

## 承認（`approve`）

```html
<svg aria-label="承認された書類" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(-20 0) scale(1)"><polygon points="70,30 196,30 250,84 250,290 70,290" fill="#1C1C1C"/><polyline points="196,30 196,84 250,84" fill="none" stroke="#F7F7F4" stroke-width="8"/><rect x="100" y="124" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="164" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="204" width="76" height="14" fill="#F7F7F4"/></g><circle cx="226" cy="232" r="70" fill="#F7F7F4"/><circle cx="226" cy="232" r="58" fill="#D7261E"/><polyline points="198,232 220,254 256,210" fill="none" stroke="#F7F7F4" stroke-width="16"/></svg>
```

## 台帳に書く（`note`）

```html
<svg aria-label="台帳に書きこむ" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="50" y="40" width="180" height="250" rx="8" fill="#1C1C1C"/><rect x="78" y="40" width="8" height="250" fill="#F7F7F4"/><rect x="106" y="100" width="100" height="14" fill="#F7F7F4"/><rect x="106" y="140" width="100" height="14" fill="#F7F7F4"/><rect x="106" y="180" width="60" height="14" fill="#F7F7F4"/><line x1="290" y1="110" x2="222" y2="212" stroke="#F7F7F4" stroke-width="40" stroke-linecap="round"/><line x1="290" y1="110" x2="222" y2="212" stroke="#D7261E" stroke-width="20" stroke-linecap="round"/></svg>
```

## 期限（`cal`）

```html
<svg aria-label="期限の日に印のあるカレンダー" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="50" y="70" width="220" height="214" rx="12" fill="#1C1C1C"/><rect x="96" y="44" width="18" height="52" rx="9" fill="#1C1C1C"/><rect x="206" y="44" width="18" height="52" rx="9" fill="#1C1C1C"/><rect x="66" y="120" width="188" height="148" fill="#F7F7F4"/><rect x="79" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="123" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="167" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="211" y="133" width="30" height="30" fill="#1C1C1C"/><rect x="79" y="175" width="30" height="30" fill="#1C1C1C"/><rect x="123" y="175" width="30" height="30" fill="#1C1C1C"/><rect x="167" y="175" width="30" height="30" fill="#D7261E"/><rect x="211" y="175" width="30" height="30" fill="#1C1C1C"/><rect x="79" y="217" width="30" height="30" fill="#1C1C1C"/><rect x="123" y="217" width="30" height="30" fill="#1C1C1C"/><rect x="167" y="217" width="30" height="30" fill="#1C1C1C"/><rect x="211" y="217" width="30" height="30" fill="#1C1C1C"/></svg>
```

## 時間（`clock`）

```html
<svg aria-label="時計" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="160" cy="160" r="112" fill="none" stroke="#1C1C1C" stroke-width="20"/><line x1="160" y1="160" x2="160" y2="92" stroke="#1C1C1C" stroke-width="18" stroke-linecap="round"/><line x1="160" y1="160" x2="212" y2="190" stroke="#D7261E" stroke-width="18" stroke-linecap="round"/></svg>
```

## パソコン（`pc`）

```html
<svg aria-label="ノートパソコン" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/></svg>
```

## 画面をロックする（`lock`）

```html
<svg aria-label="画面に鍵のかかったパソコン" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/><rect x="128" y="132" width="64" height="50" rx="6" fill="#D7261E"/><path d="M142 134 v-12 a18 18 0 0 1 36 0 v12" fill="none" stroke="#D7261E" stroke-width="12"/></svg>
```

## スマホ（`sp`）

```html
<svg aria-label="スマートフォン" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="100" y="40" width="120" height="240" rx="18" fill="#1C1C1C"/><rect x="114" y="70" width="92" height="170" fill="#F7F7F4"/></svg>
```

## 電話する（`call`）

```html
<svg aria-label="電話の受話器" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="56" y="52" width="70" height="92" rx="22" fill="#1C1C1C" transform="rotate(-12 91 98)"/><rect x="178" y="196" width="92" height="70" rx="22" fill="#1C1C1C" transform="rotate(-12 224 231)"/><path d="M84 120 C 90 196, 132 236, 208 244" fill="none" stroke="#1C1C1C" stroke-width="34"/><path d="M165 98 A 74 74 0 0 1 222 155" fill="none" stroke="#D7261E" stroke-width="14"/><path d="M175 55 A 118 118 0 0 1 265 145" fill="none" stroke="#D7261E" stroke-width="14"/></svg>
```

## メール（`mail`）

```html
<svg aria-label="封筒" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="40" y="86" width="240" height="164" rx="8" fill="#1C1C1C"/><polyline points="46,96 160,182 274,96" fill="none" stroke="#F7F7F4" stroke-width="12"/></svg>
```

## USBメモリ（`usb`）

```html
<svg aria-label="USBメモリ" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="110" y="120" width="100" height="170" rx="14" fill="#1C1C1C"/><rect x="128" y="40" width="64" height="86" fill="#1C1C1C"/><rect x="141" y="62" width="14" height="24" fill="#F7F7F4"/><rect x="165" y="62" width="14" height="24" fill="#F7F7F4"/></svg>
```

## Wi-Fi（`wifi`）

```html
<svg aria-label="無線の電波" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="160" cy="246" r="18" fill="#1C1C1C"/><path d="M116 202 A 62 62 0 0 1 204 202" fill="none" stroke="#1C1C1C" stroke-width="22"/><path d="M81 167 A 112 112 0 0 1 239 167" fill="none" stroke="#1C1C1C" stroke-width="22"/><path d="M45 131 A 162 162 0 0 1 275 131" fill="none" stroke="#1C1C1C" stroke-width="22"/></svg>
```

## 充電器（`charger`）

```html
<svg aria-label="充電器" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="100" y="104" width="120" height="116" rx="14" fill="#1C1C1C"/><rect x="126" y="52" width="20" height="58" fill="#1C1C1C"/><rect x="174" y="52" width="20" height="58" fill="#1C1C1C"/><path d="M160 218 v26 q0 38 50 38 h80" fill="none" stroke="#1C1C1C" stroke-width="14"/></svg>
```

## 更新する（`update`）

```html
<svg aria-label="更新の回る矢印" class="pic" width="230" height="230" viewBox="0 0 320 320"><path d="M254 126 A 100 100 0 1 1 110 73" fill="none" stroke="#1C1C1C" stroke-width="24"/><polygon points="98,30 186,56 122,116" fill="#D7261E"/></svg>
```

## 電源を切る（`power`）

```html
<svg aria-label="電源のしるし" class="pic" width="230" height="230" viewBox="0 0 320 320"><path d="M210 83 A 100 100 0 1 1 110 83" fill="none" stroke="#1C1C1C" stroke-width="24"/><rect x="148" y="36" width="24" height="120" fill="#D7261E"/></svg>
```

## パスワード（`pass`）

```html
<svg aria-label="パスワードの入力欄" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="30" y="106" width="260" height="108" rx="16" fill="none" stroke="#1C1C1C" stroke-width="16"/><circle cx="82" cy="160" r="17" fill="#1C1C1C"/><circle cx="134" cy="160" r="17" fill="#1C1C1C"/><circle cx="186" cy="160" r="17" fill="#1C1C1C"/><rect x="226" y="132" width="12" height="56" fill="#D7261E"/></svg>
```

## 鍵（`key`）

```html
<svg aria-label="鍵" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="100" cy="160" r="52" fill="none" stroke="#1C1C1C" stroke-width="28"/><rect x="150" y="147" width="144" height="26" fill="#1C1C1C"/><rect x="232" y="172" width="22" height="38" fill="#1C1C1C"/><rect x="270" y="172" width="22" height="28" fill="#1C1C1C"/></svg>
```

## 保管庫に鍵をかける（`safe`）

```html
<svg aria-label="鍵のかかった保管庫" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="40" width="200" height="236" fill="none" stroke="#1C1C1C" stroke-width="16"/><rect x="156" y="40" width="8" height="236" fill="#1C1C1C"/><rect x="76" y="280" width="26" height="14" fill="#1C1C1C"/><rect x="218" y="280" width="26" height="14" fill="#1C1C1C"/><rect x="118" y="146" width="84" height="74" fill="#F7F7F4"/><rect x="126" y="160" width="68" height="54" rx="6" fill="#D7261E"/><path d="M141 162 v-14 a19 19 0 0 1 38 0 v14" fill="none" stroke="#D7261E" stroke-width="12"/></svg>
```

## かばん（`bag`）

```html
<svg aria-label="かばん" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="110" width="200" height="160" rx="14" fill="#1C1C1C"/><path d="M116 112 v-28 a14 14 0 0 1 14 -14 h60 a14 14 0 0 1 14 14 v28" fill="none" stroke="#1C1C1C" stroke-width="16"/><rect x="60" y="176" width="200" height="10" fill="#F7F7F4"/></svg>
```

## 社員証（`card`）

```html
<svg aria-label="首から下げる社員証" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="150" y="16" width="20" height="62" fill="#1C1C1C"/><rect x="88" y="70" width="144" height="214" rx="14" fill="#1C1C1C"/><rect x="134" y="86" width="52" height="12" rx="6" fill="#F7F7F4"/><circle cx="160" cy="150" r="26" fill="#F7F7F4"/><rect x="120" y="184" width="80" height="44" rx="20" fill="#F7F7F4"/><rect x="116" y="246" width="88" height="12" fill="#F7F7F4"/></svg>
```

## 共有フォルダに入れる（`folder`）

```html
<svg aria-label="フォルダに入れる" class="pic" width="230" height="230" viewBox="0 0 320 320"><polygon points="40,96 130,96 152,122 280,122 280,276 40,276" fill="#1C1C1C"/><rect x="207" y="14" width="16" height="50" fill="#D7261E"/><polygon points="187,58 243,58 215,98" fill="#D7261E"/></svg>
```

## 消す・捨てる（`trash`）

```html
<svg aria-label="ごみ箱" class="pic" width="230" height="230" viewBox="0 0 320 320"><polygon points="80,112 240,112 224,290 96,290" fill="#1C1C1C"/><rect x="60" y="76" width="200" height="24" fill="#1C1C1C"/><rect x="130" y="48" width="60" height="30" rx="6" fill="#1C1C1C"/><rect x="122" y="140" width="12" height="122" fill="#F7F7F4"/><rect x="154" y="140" width="12" height="122" fill="#F7F7F4"/><rect x="186" y="140" width="12" height="122" fill="#F7F7F4"/></svg>
```

## 人（`person`）

```html
<svg aria-label="立つ人" class="pic" width="230" height="230" viewBox="0 0 320 320"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></svg>
```

## 引き継ぐ・渡す（`pair`）

```html
<svg aria-label="向かい合う2人" class="pic" width="230" height="230" viewBox="0 0 320 320"><g fill="#1C1C1C"><circle cx="72" cy="90" r="28"/><rect x="42" y="126" width="60" height="100" rx="24"/><rect x="44" y="210" width="22" height="100" rx="10"/><rect x="78" y="210" width="22" height="100" rx="10"/></g><g fill="#1C1C1C"><circle cx="248" cy="90" r="28"/><rect x="218" y="126" width="60" height="100" rx="24"/><rect x="220" y="210" width="22" height="100" rx="10"/><rect x="254" y="210" width="22" height="100" rx="10"/></g><rect x="136" y="162" width="48" height="16" fill="#D7261E"/><polygon points="140,142 112,170 140,198" fill="#D7261E"/><polygon points="180,142 208,170 180,198" fill="#D7261E"/></svg>
```

## 聞く・知らせる（`ask`）

```html
<svg aria-label="話しかける人" class="pic" width="230" height="230" viewBox="0 0 320 320"><g fill="#1C1C1C"><circle cx="104" cy="90" r="28"/><rect x="74" y="126" width="60" height="100" rx="24"/><rect x="76" y="210" width="22" height="100" rx="10"/><rect x="110" y="210" width="22" height="100" rx="10"/></g><rect x="170" y="44" width="124" height="84" rx="18" fill="#D7261E"/><polygon points="188,120 180,160 222,124" fill="#D7261E"/></svg>
```

## 会議（`meet`）

```html
<svg aria-label="机を囲む3人" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="84" cy="112" r="24" fill="#1C1C1C"/><rect x="54" y="142" width="60" height="70" rx="20" fill="#1C1C1C"/><circle cx="160" cy="112" r="24" fill="#1C1C1C"/><rect x="130" y="142" width="60" height="70" rx="20" fill="#1C1C1C"/><circle cx="236" cy="112" r="24" fill="#1C1C1C"/><rect x="206" y="142" width="60" height="70" rx="20" fill="#1C1C1C"/><rect x="30" y="200" width="260" height="24" fill="#1C1C1C"/><rect x="52" y="224" width="16" height="68" fill="#1C1C1C"/><rect x="252" y="224" width="16" height="68" fill="#1C1C1C"/></svg>
```

## 確かめる（`check`）

```html
<svg aria-label="虫めがねと確認のしるし" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="138" cy="138" r="84" fill="none" stroke="#1C1C1C" stroke-width="22"/><line x1="204" y1="204" x2="276" y2="276" stroke="#1C1C1C" stroke-width="32" stroke-linecap="round"/><polyline points="100,140 128,168 178,110" fill="none" stroke="#D7261E" stroke-width="18"/></svg>
```

## やる（○）（`ok`）

```html
<svg aria-label="まる" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="160" cy="160" r="106" fill="none" stroke="#1C1C1C" stroke-width="34"/></svg>
```

## やらない（×）（`ng`）

```html
<svg aria-label="ばつ" class="pic" width="230" height="230" viewBox="0 0 320 320"><line x1="66" y1="66" x2="254" y2="254" stroke="#D7261E" stroke-width="38"/><line x1="254" y1="66" x2="66" y2="254" stroke="#D7261E" stroke-width="38"/></svg>
```

## 禁止の円（重ねる）（`ban`）

```html
<svg aria-label="禁止" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/></svg>
```

## 注意（`warn`）

```html
<svg aria-label="注意の三角" class="pic" width="230" height="230" viewBox="0 0 320 320"><polygon points="160,44 292,276 28,276" fill="#1C1C1C" stroke="#1C1C1C" stroke-width="16" stroke-linejoin="round"/><rect x="148" y="116" width="24" height="88" fill="#F7F7F4"/><circle cx="160" cy="238" r="14" fill="#F7F7F4"/></svg>
```

## 見られている（`eye`）

```html
<svg aria-label="見ている目" class="pic" width="230" height="230" viewBox="0 0 320 320"><path d="M30 160 Q 160 40 290 160 Q 160 280 30 160 Z" fill="#1C1C1C"/><circle cx="160" cy="160" r="50" fill="#F7F7F4"/><circle cx="160" cy="160" r="24" fill="#D7261E"/></svg>
```

## 自宅（`home`）

```html
<svg aria-label="家" class="pic" width="230" height="230" viewBox="0 0 320 320"><polygon points="160,36 296,154 24,154" fill="#1C1C1C"/><rect x="60" y="150" width="200" height="140" fill="#1C1C1C"/><rect x="134" y="198" width="52" height="92" fill="#F7F7F4"/></svg>
```

## 会社（`office`）

```html
<svg aria-label="ビル" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="80" y="40" width="160" height="250" fill="#1C1C1C"/><rect x="100" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="64" width="28" height="28" fill="#F7F7F4"/><rect x="100" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="110" width="28" height="28" fill="#F7F7F4"/><rect x="100" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="156" width="28" height="28" fill="#F7F7F4"/><rect x="100" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="144" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="188" y="202" width="28" height="28" fill="#F7F7F4"/><rect x="136" y="244" width="48" height="46" fill="#F7F7F4"/></svg>
```

## 電車（`train`）

```html
<svg aria-label="電車" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="70" y="36" width="180" height="214" rx="30" fill="#1C1C1C"/><rect x="94" y="68" width="132" height="84" rx="8" fill="#F7F7F4"/><circle cx="112" cy="202" r="14" fill="#F7F7F4"/><circle cx="208" cy="202" r="14" fill="#F7F7F4"/><line x1="104" y1="250" x2="72" y2="298" stroke="#1C1C1C" stroke-width="16"/><line x1="216" y1="250" x2="248" y2="298" stroke="#1C1C1C" stroke-width="16"/></svg>
```

## 喫茶店（`cup`）

```html
<svg aria-label="カップ" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="232" cy="186" r="36" fill="none" stroke="#1C1C1C" stroke-width="16"/><polygon points="64,130 232,130 214,268 82,268" fill="#1C1C1C"/><rect x="44" y="276" width="208" height="14" fill="#1C1C1C"/><path d="M118 104 q-18 -22 0 -44" fill="none" stroke="#1C1C1C" stroke-width="12"/><path d="M172 104 q-18 -22 0 -44" fill="none" stroke="#1C1C1C" stroke-width="12"/></svg>
```

# 組み合わせ

## 申請を出す（`apply`）

```html
<svg aria-label="書類を出す" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(-40 0) scale(1)"><polygon points="70,30 196,30 250,84 250,290 70,290" fill="#1C1C1C"/><polyline points="196,30 196,84 250,84" fill="none" stroke="#F7F7F4" stroke-width="8"/><rect x="100" y="124" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="164" width="120" height="14" fill="#F7F7F4"/><rect x="100" y="204" width="76" height="14" fill="#F7F7F4"/></g><rect x="228" y="152" width="44" height="16" fill="#D7261E"/><polygon points="266,132 302,160 266,188" fill="#D7261E"/></svg>
```

## 会社のスマホでつなぐ（`tether`）

```html
<svg aria-label="スマートフォンの回線でパソコンをつなぐ" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(-30 70) scale(0.62)"><rect x="100" y="40" width="120" height="240" rx="18" fill="#1C1C1C"/><rect x="114" y="70" width="92" height="170" fill="#F7F7F4"/></g><g transform="translate(110 96) scale(0.62)"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/></g><path d="M108 77 A 44 44 0 0 1 143 112" fill="none" stroke="#D7261E" stroke-width="12"/><path d="M114 43 A 78 78 0 0 1 177 106" fill="none" stroke="#D7261E" stroke-width="12"/></svg>
```

## 持ち出す（`bagout`）

```html
<svg aria-label="かばんを持ち出す" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(-36 0) scale(1)"><rect x="60" y="110" width="200" height="160" rx="14" fill="#1C1C1C"/><path d="M116 112 v-28 a14 14 0 0 1 14 -14 h60 a14 14 0 0 1 14 14 v28" fill="none" stroke="#1C1C1C" stroke-width="16"/><rect x="60" y="176" width="200" height="10" fill="#F7F7F4"/></g><rect x="238" y="178" width="40" height="16" fill="#D7261E"/><polygon points="272,158 308,186 272,214" fill="#D7261E"/></svg>
```

## 持って行く（`carry`）

```html
<svg aria-label="かばんを持って歩く人" class="pic" width="230" height="230" viewBox="0 0 320 320"><g fill="#1C1C1C"><circle cx="130" cy="90" r="28"/><rect x="100" y="126" width="60" height="100" rx="24"/><rect x="102" y="210" width="22" height="100" rx="10"/><rect x="136" y="210" width="22" height="100" rx="10"/></g><rect x="170" y="204" width="84" height="64" rx="8" fill="#1C1C1C"/><path d="M190 206 v-14 a8 8 0 0 1 8 -8 h28 a8 8 0 0 1 8 8 v14" fill="none" stroke="#1C1C1C" stroke-width="10"/><line x1="156" y1="150" x2="212" y2="186" stroke="#1C1C1C" stroke-width="16" stroke-linecap="round"/></svg>
```

## 席で使う（`desk`）

```html
<svg aria-label="机でパソコンを使う人" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="56" y="130" width="20" height="162" fill="#1C1C1C"/><rect x="56" y="216" width="104" height="18" fill="#1C1C1C"/><circle cx="118" cy="96" r="26" fill="#1C1C1C"/><rect x="90" y="126" width="56" height="92" rx="20" fill="#1C1C1C"/><rect x="112" y="192" width="92" height="24" rx="12" fill="#1C1C1C"/><rect x="182" y="200" width="22" height="92" rx="10" fill="#1C1C1C"/><rect x="176" y="164" width="124" height="14" fill="#1C1C1C"/><rect x="278" y="178" width="14" height="114" fill="#1C1C1C"/><rect x="206" y="152" width="56" height="12" rx="4" fill="#1C1C1C"/><line x1="258" y1="156" x2="274" y2="100" stroke="#1C1C1C" stroke-width="12" stroke-linecap="round"/></svg>
```

## 壁を背にして座る（`wallseat`）

```html
<svg aria-label="壁を背にしてパソコンを使う人" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="14" y="24" width="24" height="268" fill="#1C1C1C"/><rect x="56" y="130" width="20" height="162" fill="#1C1C1C"/><rect x="56" y="216" width="104" height="18" fill="#1C1C1C"/><circle cx="118" cy="96" r="26" fill="#1C1C1C"/><rect x="90" y="126" width="56" height="92" rx="20" fill="#1C1C1C"/><rect x="112" y="192" width="92" height="24" rx="12" fill="#1C1C1C"/><rect x="182" y="200" width="22" height="92" rx="10" fill="#1C1C1C"/><rect x="176" y="164" width="124" height="14" fill="#1C1C1C"/><rect x="278" y="178" width="14" height="114" fill="#1C1C1C"/><rect x="206" y="152" width="56" height="12" rx="4" fill="#1C1C1C"/><line x1="258" y1="156" x2="274" y2="100" stroke="#1C1C1C" stroke-width="12" stroke-linecap="round"/></svg>
```

## 店のWi-Fiにつながない（`nowifi`）

```html
<svg aria-label="無料の無線につながない" class="pic" width="230" height="230" viewBox="0 0 320 320"><circle cx="160" cy="246" r="18" fill="#1C1C1C"/><path d="M116 202 A 62 62 0 0 1 204 202" fill="none" stroke="#1C1C1C" stroke-width="22"/><path d="M81 167 A 112 112 0 0 1 239 167" fill="none" stroke="#1C1C1C" stroke-width="22"/><path d="M45 131 A 162 162 0 0 1 275 131" fill="none" stroke="#1C1C1C" stroke-width="22"/><circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/></svg>
```

## 私物のUSBをささない（`nousb`）

```html
<svg aria-label="USBメモリをささない" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="110" y="120" width="100" height="170" rx="14" fill="#1C1C1C"/><rect x="128" y="40" width="64" height="86" fill="#1C1C1C"/><rect x="141" y="62" width="14" height="24" fill="#F7F7F4"/><rect x="165" y="62" width="14" height="24" fill="#F7F7F4"/><circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/></svg>
```

## 画面を見せない（`nopeek`）

```html
<svg aria-label="のぞき見をさせない" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(32 32) scale(0.8)"><path d="M30 160 Q 160 40 290 160 Q 160 280 30 160 Z" fill="#1C1C1C"/><circle cx="160" cy="160" r="50" fill="#F7F7F4"/><circle cx="160" cy="160" r="24" fill="#D7261E"/></g><circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/></svg>
```

## 置いたまま離れない（`noleave`）

```html
<svg aria-label="パソコンを置いたまま離れない" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(34 120) scale(0.5)"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/></g><rect x="40" y="250" width="170" height="12" fill="#1C1C1C"/><g transform="translate(150 82) scale(0.56)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g><circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/></svg>
```

## 人に使わせない（`nolend`）

```html
<svg aria-label="パソコンを人に貸さない" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(-30 82) scale(0.56)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g><g transform="translate(90 130) scale(0.44)"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/></g><g transform="translate(170 82) scale(0.56)"><g fill="#1C1C1C"><circle cx="160" cy="90" r="28"/><rect x="130" y="126" width="60" height="100" rx="24"/><rect x="132" y="210" width="22" height="100" rx="10"/><rect x="166" y="210" width="22" height="100" rx="10"/></g></g><circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/></svg>
```

## 開かない（`nopc`）

```html
<svg aria-label="パソコンを開かない" class="pic" width="230" height="230" viewBox="0 0 320 320"><g transform="translate(32 40) scale(0.8)"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/></g><circle cx="160" cy="160" r="122" fill="none" stroke="#D7261E" stroke-width="16"/><line x1="74" y1="74" x2="246" y2="246" stroke="#D7261E" stroke-width="16"/></svg>
```

## なくした（`lost`）

```html
<svg aria-label="見当たらないパソコン" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="70" width="200" height="144" rx="10" fill="none" stroke="#1C1C1C" stroke-width="12" stroke-dasharray="26 16"/><line x1="34" y1="240" x2="286" y2="240" stroke="#1C1C1C" stroke-width="16" stroke-dasharray="26 16"/><line x1="128" y1="110" x2="192" y2="174" stroke="#D7261E" stroke-width="18"/><line x1="192" y1="110" x2="128" y2="174" stroke="#D7261E" stroke-width="18"/></svg>
```

## 壊れた（`broken`）

```html
<svg aria-label="画面の割れたパソコン" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/><polyline points="118,86 156,128 132,150 176,198" fill="none" stroke="#D7261E" stroke-width="12"/></svg>
```

## あやしい画面が出た（`alert`）

```html
<svg aria-label="警告の出たパソコン" class="pic" width="230" height="230" viewBox="0 0 320 320"><rect x="60" y="70" width="200" height="144" rx="10" fill="#1C1C1C"/><rect x="76" y="86" width="168" height="112" fill="#F7F7F4"/><rect x="30" y="226" width="260" height="24" rx="8" fill="#1C1C1C"/><polygon points="160,98 210,184 110,184" fill="#D7261E"/><rect x="154" y="124" width="12" height="32" fill="#F7F7F4"/><circle cx="160" cy="170" r="7" fill="#F7F7F4"/></svg>
```
