# デッキの組み方

1枚ずつの決まり（README・`layout.md`・`diagram.md`）を守っても、デッキ全体が「同じ型の繰り返し」や「空いたスライド」になると、図で語る資料にならない。このページは、デッキを組む前と組み終えた後に確かめる決まりと、Slides 形式でそのまま写して使える見本。

## 組む前に決めること

- **型の配分を先に決める。** 本文スライドの3分の1以上を、仕組みの図（流れ・構成・段階・式）にする。残りがグラフ・表・タイル・比較。全部がグラフなら、どれか1枚を「その数字が生まれる仕組み」の図に置き換える。
- **隣り合う2枚を同じ型にしない。** 「棒グラフ＋右に読み取り」が2枚続いたら、片方を滝グラフ・段階の流れ・タイルのどれかに変える。
- **要旨の1枚は「結果3つ＋構造3つ＋論点」。** 上の段に今回の結果（3枚のカード）、下の段にその裏の関係を示す数字3つ、最後に論点の帯。人物を1人添えてよい。
- **最後の論点は数字で書く。** 「今後の注目点」は文の列挙にせず、見るべき数字が大きく出るタイル（3×2）にする。

## 1枚ごとに確かめること

- **注記は図の中に。** グラフと図には、点線で対象を指す注記（`callout`、明朝 32px）を1〜2つ必ず付ける。右の読み取り欄だけで済ませない。読み取り欄を残すときは、注記と同じことを繰り返さない。
- **増減は矢印で見せる。** 前期比・計画比など「差」が主張のときは、比べる2本の棒の間に、比較元の高さの破線と朱の矢印を引き、差の数字を矢印の横に書く。
- **本文領域の7割を使う。** 本文領域（約 1728×640px）の下3割以上が空いたら、図を大きくする・数字の段を足す・型を変える。文字を大きくして埋めない。
- **焦点は2つまで。** 朱は「この図で一番見てほしい所」。棒1本・ノード1つ・線1本・タイルの枠など、合わせて2つまで。
- **試算と発表を書き分ける。** 自分で計算した数字は、出典の行に「当資料の試算」と書く。

## Slides 形式で組むときの注意

Slides の1枚は決められた範囲の HTML で、「墨と朱の図解スライド」の部品（`Diagram` など）はそのままでは動かない。入るのは色と書体のトークンだけなので、見本を写して値を差し替える。

- 色はトークンの hex を直接書く（`var()` は使えない）：`washi #fbfaf7`・`sheet #ffffff`・`sunk #f2efe8`・`ink #1a1a18`・`ink-2 #3d3b36`・`tan #66635d`・`kei #d5cfc3`・`shu #a6321e`・`shu-bg #f6e9e5`・`ai #23408e`・`ai-bg #eaeef7`・`chart-base #857f74`。
- 書体は `'Zen Old Mincho', Georgia, serif`・`'Noto Sans JP', Arial, sans-serif`・`'IBM Plex Mono', 'Courier New', monospace`。
- 枠は `padding:64px 96px 128px`。出典とページ番号は `bottom:40px` に固定する。
- 図は `position:relative` の箱（幅 1728px）の中に、座標を4の倍数で置く。接続線は `<x-connector>`。1つの箱に置ける固定要素は24個まで。
- `margin` は使えない。間隔は `gap` と `padding` で取る。
- 人物の線画は、「墨と朱の図解スライド」の素材をデッキにコピーしてから `<img>` で置く。
- inline SVG の中に `<text>` は書けない。文字は SVG の上に `position:absolute` の `<p>` で重ねる。
- 図を inline SVG で書くときは、正しい XML にする。文字の `<` `>` `&` は `&lt;` `&gt;` `&amp;` と書く（`</>` は `&lt;/&gt;`）。崩れた SVG があると、ページ上でそのスライドが読めず、編集もできなくなる。

## 見本

### 見出し（全スライド共通）

```html
<div style="display:flex;flex-direction:column;gap:24px">
<div style="display:flex;flex-direction:row;align-items:center;gap:16px"><div style="width:44px;height:2px;background:#1a1a18"></div><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;letter-spacing:2px;color:#1a1a18;line-height:1">01</p><p style="font-size:24px;font-weight:700;letter-spacing:1px;color:#66635d;line-height:1">章名</p></div>
<div style="display:flex;flex-direction:column;gap:16px"><h2 style="font-family:'Zen Old Mincho', Georgia, serif;font-size:64px;font-weight:700;letter-spacing:-1px;line-height:1.3;color:#1a1a18">論点の名詞句</h2><p style="font-size:34px;font-weight:700;line-height:1.5;color:#3d3b36">結論を言い切る1文</p></div>
</div>
```

### 差を矢印で見せる棒グラフ

棒の列を `position:relative` にして、比較元の高さの破線・朱の矢印・注記を重ねる。列 k の左端は `左の余白 + k × (列の幅 + 間隔)`、棒の上端は `箱の高さ − 棒の高さ`。

```html
<div style="position:relative;height:420px;display:flex;flex-direction:row;align-items:flex-end;gap:48px;padding:0 24px">
  <!-- 5本の棒（列の幅160、棒120）。最後の1本だけ朱 -->
  <div style="width:160px;display:flex;flex-direction:column;align-items:center;gap:8px"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:28px;color:#1a1a18">25.8</p><div style="width:120px;height:254px;background:#23408e"></div></div>
  <div style="width:160px;display:flex;flex-direction:column;align-items:center;gap:8px"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:28px;font-weight:700;color:#a6321e">36.6</p><div style="width:120px;height:360px;background:#a6321e"></div></div>
  <x-connector x1="788" y1="166" x2="872" y2="166" head="none" style="color:#66635d;border-width:2px;border-style:dashed"></x-connector>
  <x-connector x1="832" y1="164" x2="832" y2="64" style="color:#a6321e;border-width:3px"></x-connector>
  <p style="position:absolute;left:560px;top:0px;width:256px;font-family:'Zen Old Mincho', Georgia, serif;font-size:32px;font-weight:500;line-height:1.4;color:#a6321e;text-align:right">前期比<br>+10.9億ドル</p>
</div>
```

### 段階の流れ（数字が生まれる仕組み）

左から右へ4段。数字はノードの中に大きく、焦点の段だけ朱。上に注記、下に段ごとの補足（進み具合のゲージ、小さな推移）。

```html
<div style="position:relative;width:1728px;height:544px">
  <div style="position:absolute;left:0px;top:104px;width:352px;height:168px;background:#f2efe8;border:2px solid #1a1a18;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px"><p style="font-size:28px;font-weight:700;color:#1a1a18;text-align:center">段階1</p><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:48px;color:#1a1a18;text-align:center">1,325</p><p style="font-size:24px;color:#66635d;text-align:center">単位・補足</p></div>
  <!-- 段階2〜4：left 458 / 916 / 1376、焦点は background:#f6e9e5;border:3px solid #a6321e -->
  <x-connector x1="352" y1="188" x2="458" y2="188" style="color:#1a1a18;border-width:2px"></x-connector>
  <p style="position:absolute;left:788px;top:0px;width:608px;font-family:'Zen Old Mincho', Georgia, serif;font-size:32px;font-weight:500;line-height:1.4;color:#1a1a18;text-align:center">この段階が速さを決める</p>
  <x-connector x1="1092" y1="56" x2="1092" y2="100" style="color:#66635d;border-width:2px;border-style:dashed"></x-connector>
  <!-- 進み具合のゲージ：外枠 ai-bg＋藍の破線、中を藍で塗る -->
  <div style="position:absolute;left:458px;top:336px;width:810px;height:56px;background:#eaeef7;border:2px dashed #23408e"></div>
  <div style="position:absolute;left:460px;top:338px;width:298px;height:52px;background:#23408e"></div>
</div>
```

### 滝グラフ（お金の出入り）

0の線を引き、各棒を前の棒の終わりから始める。入りは藍、出は `chart-base`、差し引きの焦点は朱、残りは墨。1億あたりの高さを1つ決め、全部の棒に使う。

```html
<div style="position:relative;width:1000px;height:552px">
  <div style="position:absolute;left:40px;top:38px;width:120px;height:102px;background:#23408e"></div>
  <div style="position:absolute;left:240px;top:38px;width:120px;height:424px;background:#857f74"></div>
  <div style="position:absolute;left:440px;top:140px;width:120px;height:323px;background:#a6321e"></div>
  <div style="position:absolute;left:0px;top:139px;width:1000px;height:2px;background:#1a1a18"></div>
  <p style="position:absolute;left:20px;top:0px;width:160px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:28px;color:#1a1a18;text-align:center">+56.4</p>
  <p style="position:absolute;left:0px;top:516px;width:200px;font-size:24px;color:#3d3b36;text-align:center">項目名</p>
</div>
```

### 数字のタイル（注目点・主要指標）

```html
<div style="display:grid;grid-template-columns:repeat(3, 1fr);gap:32px 48px">
  <div style="display:flex;flex-direction:column;gap:8px;background:#ffffff;border:3px solid #a6321e;padding:24px 28px">
    <p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;letter-spacing:2px;color:#a6321e">01　見る項目</p>
    <p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:56px;line-height:1.1;color:#1a1a18">16〜17%</p>
    <p style="font-size:24px;line-height:1.5;color:#3d3b36">何が、いつまでに、どうなるかを1文で</p>
  </div>
  <!-- 焦点でないタイルは border:2px solid #1a1a18 -->
</div>
```

### 出典とページ番号

```html
<p style="position:absolute;left:96px;bottom:40px;width:1500px;font-size:24px;line-height:1.4;color:#66635d">出典：発行者「資料名」（発行年）。○○は当資料の試算</p>
<p style="position:absolute;right:96px;bottom:40px;width:200px;text-align:right;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;letter-spacing:2px;color:#66635d">03 / 14</p>
```

## イベントの進行スライド

勉強会・イベントの司会や進行で投影するデッキは、数字の資料とちがって、場面の絵で伝える。次の形は、ある勉強会の司会デッキで、見本を2枚ずつ見比べて決めた。組み方の見本は `components/EventSlide`。

### 1枚の組み方

- **主役は1枚に1つ。** 線画の小道具（`assets/Props`）か、太い墨の枠（3px）の箱1つ（QR・画面・名札・教材ページ）。文字の箱だけで主役を作らない。小道具は墨 4〜6px の丸い端、面は `sheet`、朱は一番見てほしい1か所。小道具は図の一部として描くもので、README の「アイコン」の決まり（2px・ラベルと組）とは別に扱う。
- **ほかは枠なし。** 並ぶ項目は `kei` の 1px 罫で区切った行にし、頭に 56〜64px の線のアイコン（`assets/Icons`）を付ける。行は「項目名 34px 太字＋補足 26px `tan` の1行」まで。2行目に入る説明はスピーカーノートへ移し、司会が口で補う。
- **余白は本文スライドより広く。** 左右 160px・上 80px（`event-margin-x`・`event-margin-top`）。見出しの下の一文は 32px・太さ 500（`event-message`）。本文は上から 330px・幅 1600px で始め、列の間は 64〜80px。
- **黒く塗ったラベルを欄の見出しに使わない。** 欄の見出しは灰の小さな文字（24px 太字・`tan`）か、朱の等幅の番号。墨塗りは小道具の中（名札の帯、演台の道具名、時間の帯の担当名）だけ。
- **下は一行だけ。** 3列の帯を置かない。上から 900px の `kei` の罫の上に、参加者への一言と、右に次の予定（「19:40　次の登壇者へ」のように、等幅の時刻と次の人）を1行。その下に足元（会の名前・ページ番号）。
- **見出しは2段のまま。** タイトルに論点、その下に問いや結論を1文。パネルの枚は、司会が読む問いをそのまま書く。
- **例には「例」と添える。** 図の中の依頼や質問の吹き出しは、本当の声と取られないよう小さく「例」と書く。
- **クリックで後半を出す。** 問いの答えなど、話の後半で見せるものはクリックで出す。

### 登壇者の写真

- 登壇者を紹介する枚（表紙の登壇順、自己紹介、演台、質問の時間）では、本人から預かった写真を使ってよい。README の「実在の人物の写真は使わない」の例外はここだけ。
- 丸く切り抜き、墨 4px の枠（`photo-ring`）を付ける。大きさは、表紙の登壇順 84px、名札の中 176px、演台の後ろ 180px、行の中 44px。
- 演台では写真を先に置き、`lectern-mic` を後に重ねて、演台が写真の下を隠すようにする。
- 写真はデッキの素材にだけ入れ、このデザインシステムには入れない。
- 誰の写真かはファイル名で決めず、作り手に確かめてから使う。
- 所属は、本人が出してよいと言った書き方にする。配信や公開がある会で迷ったら、社名を出さず業種で書く（「大手通信会社」）。

### 告知と QR

- 次のイベントの告知は URL を並べず、イベントごとに QR を置く。各列は `cal` のアイコンと等幅の日時、明朝の会名、場所・参加費・主催を灰で3行まで、その下に QR。列の間は `kei` の縦の罫。
- QR は公開の前に読み取り、出てくる URL が案内したいページと一致するか確かめる。
- 足元に「QR が読めないときは、チャットの URL から」と書き、URL はチャットに貼る。

### 作り方の順番

- 見本を2枚作って見せ、形が決まってから全部の枚に広げる。文字を整えただけの版、枠と帯で埋めた版、余白だけ広げて絵を抜いた版は、どれも選ばれなかった。
- 1枚ずつ 1920×1080 で撮り、折り返し・はみ出し・重なりを確かめてから渡す。
- 全枚のスピーカーノートを「担当・話す一言・補足・次へ」の順にそろえる。並びは run-of-show の「誰がいつ話すか」に合わせ、担当が替わる所でずれていないかを最初に照らし合わせる。

## 組み終えたら

- [ ] タイトルだけ、メッセージだけを順に読んで、構成と主張が通る
- [ ] 本文スライドの3分の1以上が仕組みの図
- [ ] 同じ型が2枚続いていない
- [ ] すべてのグラフと図に、図の中の注記がある
- [ ] 本文領域の下3割が空いたスライドがない
- [ ] 朱は各スライド2つまで
- [ ] 試算した数字に「当資料の試算」と書いてある
- [ ] 図の inline SVG が正しい XML で読める

イベントの進行スライドは、上の代わりに次を確かめる。

- [ ] 各枚の主役が1つで、太い墨の枠もその1つだけ
- [ ] 各項目は項目名と補足1行に収まり、それ以上の説明はノートにある
- [ ] 下は一行（一言と次の予定）だけ
- [ ] 登壇者の写真は本人から預かったもので、誰の写真か作り手に確かめた
- [ ] QR を読み取り、出てくる URL を確かめた
- [ ] 全枚のノートに担当・話す一言・補足・次へがある
