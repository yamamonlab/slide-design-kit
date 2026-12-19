# 写して使う見本（HTML）

見本は普通の HTML（正本）で書いている。どのエージェントでも、[`../kiban/html.md`](../kiban/html.md) の形（`deck.json`・`deck.css`・`slides/*.html`）で書き、`node scripts/render-deck.mjs` で PNG に書き出して確かめる。Claude の Slides で使うときは `node scripts/to-claude-slides.mjs` で変える。Slides の中で直接書くときは、`deck.css` を `project/deck.css` に置き、写真などのパスの先頭に `project/` を付ける。値を hex で直書きしているのは、Slides の中では `var()` を使えないため（普通の HTML でも直書きのまま写す）。

構成図スライドのデッキは、共有の `deck.css` とクラスで組む。下の「deck.css」をそのままデッキの `deck.css` に置き、各スライドは見本のマークアップを写して中身を入れ替える。値はすべて `tokens.json` の hex。

値が食い違ったら、このファイルの CSS とマークアップ（見本デッキと同じもの）を正とする。README・`tokens.json` は考え方と既定の値で、見本で調整した寸法はここに書く。

見本の実物：[おすすめ欄は、どう決まるか](../../samples/osusume/)（解説・勉強会型）。下の各見本の後ろに、そのデッキの何枚目かを書く。見本デッキにない形は「見本デッキになし」と書く。

## 寸法

- キャンバス 1920×1080、余白 左右 96px・上 64px、本文領域の幅 1728px。
- タイトル（48px）＋リード文（34px・太字・1行、50字まで）で上から約 230px。図の領域は高さ約 750px。`.main` の `padding-bottom:112px` で、図の下端は上から 968px になる（`tokens.json` の `margin-bottom` 96px に、足元の文字との間の 16px を足した値。足元の文字は下から 40px）。
- 3パネル＋矢印2本：パネル幅 512px（512×3＋56×2＋20×4＝1728）。
- 時間の帯：1分＝1728÷（全体の分数）px。120分なら 14.4px（15分＝216px）。
- 文字は折り返し位置を選べない（和文は文字の途中で折れる）。行の長さは 文字数×文字サイズ が箱の内幅に収まるように書く。

## 骨格（全スライド共通）

```html
<section id="xxx">
<div class="hd"><div class="bar"></div><h2>論点の名詞句</h2></div>
<p class="lead">その枚で言いたい1文。<span class="em">結論の語</span>だけ強調。</p>
<div class="main">
  <!-- 図 -->
</div>
<p class="ft">資料名 ｜ 日付</p>
<p class="pg">2 / 13</p>
</section>
```

## パネルの流れ（3パネル＋矢印、下端の帯）— 2枚目・6枚目

```html
<div class="rowc grow" style="align-items:stretch;">
<div class="pnl grow">
<p class="num">1</p>
<p class="ph">見出し</p>
<p class="pt">本文を2〜3行</p>
<div class="sp"></div>
<div class="chip"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg><p class="cx">このパネルから残るもの</p></div>
</div>
<div class="colc" style="justify-content:center;"><svg aria-label="次へ" width="56" height="28" viewBox="0 0 56 28"><line x1="2" y1="14" x2="50" y2="14" stroke="#2A2A2A" stroke-width="3"/><polyline points="40,5 51,14 40,23" fill="none" stroke="#2A2A2A" stroke-width="3"/></svg></div>
<!-- パネル2、矢印、パネル3 -->
</div>
<div class="pnl ask"><svg class="ico" style="color:#A8245A;width:40px;height:40px;" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16.5 9.5"/></svg><p class="pt" style="font-weight:700;color:#1A1A1A;">お願い：…</p></div>
```

## 提案の資料で使う形 — 見本：[備品の貸し出しを、予約表に移す](../../samples/kashidashi/)

提案（決めてもらう資料）も、構成図スライドでは図で語る。今の流れと、これからの流れを、同じ配置の構成図2枚で見せるのが軸になる。順番は 結論 → 今の流れ（構成図）→ 案の比較（分岐）→ 推す案の画面 → これからの流れ（構成図）→ 進め方（パネルの流れ）→ 費用と測る数字 → 心配な点と手当て → お願い。構成図の枚を除き、`<section class="lg">` にする（「大きい段」を見る）。

### 大きい段（`lg`）

1枚の箱が6つ以下なら、`<section id="…" class="lg">` にする。文字が1段大きくなる（本文 32px、補足 28px）。5〜10枚の提案や報告は、ほとんどの枚がこれに当たる。箱が7つ以上の細かい図（構成図、段の地図）だけ、`lg` を付けない。

箱の数え方：枠か地の色で囲まれ、文字を持つものを、入れ子も含めてすべて数える。パネル、パネルの中の工程ボックス、下端の成果物の帯、吹き出し、論点の行、行の中の結論の箱、表の見出しの行（`rhd`）がそれぞれ1つ。矢印・線・絵は数えない。例：見本の「読むときに注意したい点」（10枚目）は 見出しの行1＋論点の行3＋結論の箱3＝7 なので `lg` を付けない。3枚のパネルだけの枚は3つなので付ける。

### 主役を縦の中央に（`mid`）と、絵（`pic`）

パネルは 上から 札か見出し → **主役（`mid`）** → 下端の帯。主役を `<div class="mid">` で包むと、見出しと帯のあいだの高さを使い切り、中身が縦の中央に来る。パネルの中ほどが空かない。工程ボックスを幅いっぱいに積むときは `mid l`。

主役には、絵（`pic`）＋見出し（`ph`）＋説明2行（`pt`）か、工程ボックスの積み重ねか、数字を置く。絵は下の11個から選び、マークアップをそのまま写す（線の太さと大きさをそろえるため、自分で描き足さない。合う絵がなければ絵なしでよい）。小さく使うときは `class="pic s"`。小さなアイコン（`ico`）は、見本にある6つの線の SVG（時計・人・星・探す・確認の丸・確認。`kiban/html.md` の表）だけを使う。

```html
<!-- 人 -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="20" r="10"/><path d="M12 56 C12 42 22 36 32 36 C42 36 52 42 52 56"/></g></svg>
<!-- 席・PC -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="12" width="36" height="24" rx="3"/><path d="M26 36 V44 M38 36 V44 M18 44 H46 M6 54 H58"/></g></svg>
<!-- 棚・置き場 -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="8" width="44" height="48" rx="3"/><path d="M10 24 H54 M10 40 H54"/><rect x="18" y="13" width="10" height="11"/><rect x="34" y="29" width="12" height="11"/></g></svg>
<!-- 紙の帳面・書類 -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 12 H46 a6 6 0 0 1 6 6 V54 H18 a6 6 0 0 1 -6 -6 Z"/><path d="M22 24 H42 M22 34 H42 M22 44 H34"/></g></svg>
<!-- 表・一覧 -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="12" width="48" height="40" rx="3"/><path d="M8 24 H56 M8 38 H56 M24 12 V52 M40 12 V52"/></g></svg>
<!-- 歩く・移動 -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="34" cy="12" r="6"/><path d="M34 20 L28 36 L36 44 L34 58 M28 36 L20 56 M30 26 L20 32 M34 24 L44 32"/></g></svg>
<!-- できない・だめ -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="22"/><path d="M22 22 L42 42 M42 22 L22 42"/></g></svg>
<!-- できる・よい -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="32" r="22"/><path d="M21 33 L29 41 L44 24"/></g></svg>
<!-- 知らせ -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M16 44 C20 40 20 34 20 28 a12 12 0 0 1 24 0 C44 34 44 40 48 44 Z"/><path d="M27 50 a5 5 0 0 0 10 0"/></g></svg>
<!-- 日付・予定 -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="14" width="44" height="40" rx="3"/><path d="M10 26 H54 M22 8 V18 M42 8 V18"/></g></svg>
<!-- 物・荷物 -->
<svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M10 22 L32 12 L54 22 V46 L32 56 L10 46 Z"/><path d="M10 22 L32 32 L54 22 M32 32 V56"/></g></svg>
```

### 結論（何を・どこで・いつまで＋お願い）— 2枚目・10枚目

```html
<div class="row grow">
<div class="pnl grow"><p class="num">何を</p><div class="mid"><svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="12" width="48" height="40" rx="3"/><path d="M8 24 H56 M8 38 H56 M24 12 V52 M40 12 V52"/></g></svg><p class="ph">共有の予約表</p><p class="pt">席から空きを見て、<br>その場で予約する</p></div><div class="chip"><p class="cx">紙の台帳はやめる</p></div></div>
<div class="pnl grow"><p class="num">どこで</p><div class="mid"><svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="8" width="44" height="48" rx="3"/><path d="M10 24 H54 M10 40 H54"/><rect x="18" y="13" width="10" height="11"/><rect x="34" y="29" width="12" height="11"/></g></svg><p class="ph">総務課の備品 24点</p><p class="pt">プロジェクター、<br>カメラ、台車など</p></div><div class="chip"><p class="cx">ほかの課の備品は対象外</p></div></div>
<div class="pnl grow"><p class="num">いつまで</p><div class="mid"><svg class="pic" aria-hidden="true" viewBox="0 0 64 64"><g fill="none" stroke="#1A1A1A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="14" width="44" height="40" rx="3"/><path d="M10 26 H54 M22 8 V18 M42 8 V18"/></g></svg><p class="ph">3か月</p><p class="pt">3か月目に、<br>続けるかを決める</p></div><div class="chip"><p class="cx">合わなければ台帳に戻す</p></div></div>
</div>
<div class="pnl ask"><p class="pt" style="font-weight:700;color:#1A1A1A;">お願い：来月から3か月の試行を、承認してください</p></div>
```

### 今の流れ（構成図に、数字の注記）— 3枚目

提案でも、今の困りごとは「人・物・場所がどう動いているか」の構成図で見せる。困っている量（件数・時間）は、表や札に分けず、その動きのすぐ横に注記で置く。仕組みの要の注記（`acall`）は1つだけで、困りごとの数字を書く。書き方は下の「構成図」と同じ（`lg` は付けない）。

```html
<div class="arch"><div class="zone ext" style="left:0px;top:0;width:460px;height:660px;"></div><p class="zh" style="left:20px;top:14px;width:420px;">各課の席</p><div class="zone " style="left:520px;top:0;width:1208px;height:660px;"></div><p class="zh" style="left:540px;top:14px;width:1168px;">3階　備品の棚の前</p><svg style="position:absolute;left:0;top:0;" width="1728" height="660" viewBox="0 0 1728 660"><g fill="none" stroke="#2A2A2A" stroke-width="3"><path d="M420 330 H560 V140 H636"/><polyline points="624,131 636,140 624,149"/><path d="M960 140 H1328"/><polyline points="1316,131 1328,140 1316,149"/><path d="M700 210 V560 H230 V412"/><polyline points="221,424 230,412 239,424"/><path d="M1340 550 H900 V222"/><polyline points="891,234 900,222 909,234"/></g></svg><div class="an ext" style="left:40px;top:260px;width:380px;"><p class="atag">人</p><p class="anm">借りる人</p><p class="asb">使う日を決める</p></div><div class="an store" style="left:640px;top:70px;width:320px;"><p class="atag">紙</p><p class="anm">貸し出し台帳</p><p class="asb">棚の横に1冊だけ</p></div><div class="an store" style="left:1340px;top:70px;width:340px;"><p class="atag">置き場</p><p class="anm">備品の棚</p><p class="asb">24点</p></div><div class="an " style="left:1340px;top:480px;width:340px;"><p class="atag">担当</p><p class="anm">総務課</p><p class="asb">月末に台帳を確かめる</p></div><p class="anote" style="left:40px;top:180px;width:380px;">台帳は、席からは見えない</p><p class="alab" style="left:572px;top:292px;width:110px;">見に行く</p><p class="alab" style="left:1110px;top:100px;width:110px;">空きなら</p><p class="alab" style="left:716px;top:316px;width:90px;">埋まり</p><p class="alab" style="left:572px;top:520px;width:90px;">出直す</p><p class="alab" style="left:1080px;top:510px;width:140px;">月末に見る</p><p class="anote" style="left:716px;top:222px;width:170px;">貸し出し<br>月120件</p><p class="anote" style="left:1080px;top:564px;width:240px;">返し忘れ：月8件</p><p class="acall" style="left:924px;top:370px;width:450px;">出直し：月30件。<br>4件に1件は、行っても借りられない</p></div><p class="legend">灰の面＝紙の台帳と置き場　白い面＝担当　破線の枠＝各課の席（ここから台帳は見えない）</p>
```

### 案の比較（分岐）— 4枚目

選ぶ基準（「席から、空きを見たい」）を墨の札にして、3つの案に分ける。案ごとのパネルに、同じ順で ○・× と短い語の工程ボックスを並べ、下端の帯に結論。選ばない今のやり方は破線、推す案は枠を accent。

```html
<div class="colc"><p class="num" style="font-size:36px;line-height:52px;padding:10px 48px;border-radius:16px;">席から、空きを見たい</p></div><svg aria-label="3つに分かれる線" width="1728" height="64" viewBox="0 0 1728 64"><path d="M864 0 V32 M281 32 H1447 M281 32 V64 M864 32 V64 M1447 32 V64" fill="none" stroke="#2A2A2A" stroke-width="3"/></svg><div class="row grow"><div class="pnl grow" style="border-style:dashed;background:#FBFAF8;"><p class="ph">紙の台帳のまま</p><div class="mid l"><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">×</b>席から空きが分からない</p></div><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">○</b>費用はかからない</p></div><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">○</b>このまま続けられる</p></div></div><div class="chip"><p class="cx">出直しは減らない</p></div></div><div class="pnl grow" style="border-color:#A8245A;"><p class="ph">共有の予約表</p><div class="mid l"><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">○</b>席から空きが分かる</p></div><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">○</b>費用はかからない</p></div><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">○</b>1か月で始められる</p></div></div><div class="chip"><p class="cx">来月から試せる</p></div></div><div class="pnl grow"><p class="ph">専用の予約システム</p><div class="mid l"><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">○</b>席から空きが分かる</p></div><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">×</b>費用がかかる（未見積）</p></div><div class="nd"><p class="nt" style="text-align:left;"><b style="font-weight:900;margin-right:14px;">×</b>始めるまで半年ほど</p></div></div><div class="chip"><p class="cx">今回は見送る</p></div></div></div><p class="cap" style="text-align:left;margin-top:12px;">○＝できる・よい　×＝できない・時間や費用がかかる</p>
```

### 推す案の中身（画面のイメージ）— 5枚目

表計算やアプリの画面を、枠（`scr`）と格子（`grd`、マスは `gc`）で描く。見出しのマスは `gc h`、行の名前は `gc k`、埋まったマスは `gc on`、注目させる1〜2マスだけ `gc me`（マゼンタ）。右に、番号つきの注記（`call`）を3つまで。下に必ず「画面はイメージ」と書く。格子の列と行は `style` の `grid-template-columns`・`grid-template-rows` で決める。

```html
<div class="row grow">
<div class="scr" style="flex:0 0 1080px;">
<div class="scb"><div class="scd"></div><div class="scd"></div><div class="scd"></div><p class="sct">備品の予約表（総務課）　12月 第2週</p></div>
<div class="grd" style="grid-template-columns:300px repeat(5,1fr);grid-template-rows:64px repeat(5,1fr);"><div class="gc h">備品</div><div class="gc h">月</div><div class="gc h">火</div><div class="gc h">水</div><div class="gc h">木</div><div class="gc h">金</div><div class="gc k">プロジェクター A</div><div class="gc on">予約あり</div><div class="gc"></div><div class="gc on">予約あり</div><div class="gc"></div><div class="gc"></div><div class="gc k">プロジェクター B</div><div class="gc"></div><div class="gc"></div><div class="gc"></div><div class="gc on">予約あり</div><div class="gc on">予約あり</div><div class="gc k">一眼カメラ</div><div class="gc"></div><div class="gc me">浜田</div><div class="gc me">浜田</div><div class="gc"></div><div class="gc"></div><div class="gc k">台車</div><div class="gc on">予約あり</div><div class="gc"></div><div class="gc"></div><div class="gc"></div><div class="gc"></div><div class="gc k">延長コード 10m</div><div class="gc"></div><div class="gc"></div><div class="gc"></div><div class="gc"></div><div class="gc on">予約あり</div></div>
</div>
<div class="grow" style="display:flex;flex-direction:column;justify-content:center;gap:36px;">
<div class="call"><p class="cno">1</p><p class="ctx"><b>灰色のマス</b>は予約あり。<br>白いマスは空いている</p></div>
<div class="call"><p class="cno">2</p><p class="ctx">空いたマスに、<br><b>名前</b>を入れると予約になる</p></div>
<div class="call"><p class="cno">3</p><p class="ctx">返す日の朝に、総務課が<br><b>チャットで知らせる</b></p></div>
</div>
</div>
<p class="cap" style="text-align:left;">画面はイメージ。名前は架空</p>
```

### これからの流れ（構成図）— 6枚目

推す案の仕組みを、3枚目と同じ配置の構成図で描く（人は左、物の置き場は右）。2枚を見比べると、どこが変わるかが分かる。新しく入る部品（ここでは予約表）を焦点（`focal`）にし、要の注記に「それで何がなくなるか」を書く。

```html
<div class="arch"><div class="zone ext" style="left:0px;top:0;width:440px;height:660px;"></div><p class="zh" style="left:20px;top:14px;width:400px;">各課の席</p><div class="zone " style="left:500px;top:0;width:700px;height:660px;"></div><p class="zh" style="left:520px;top:14px;width:660px;">共有の予約表（社内の表計算）</p><div class="zone " style="left:1260px;top:0;width:468px;height:660px;"></div><p class="zh" style="left:1280px;top:14px;width:428px;">3階　備品の棚</p><svg style="position:absolute;left:0;top:0;" width="1728" height="660" viewBox="0 0 1728 660"><g fill="none" stroke="#2A2A2A" stroke-width="3"><path d="M400 115 H548"/><polyline points="536,106 548,115 536,124"/><path d="M560 175 H412"/><polyline points="424,166 412,175 424,184"/><path d="M1300 140 H1132"/><polyline points="1144,131 1132,140 1144,149"/><path d="M840 210 V428"/><polyline points="831,416 840,428 849,416"/><path d="M560 510 H300 V222"/><polyline points="291,234 300,222 309,234"/><path d="M120 210 V630 H1495 V222"/><polyline points="1486,234 1495,222 1504,234"/></g></svg><div class="an ext" style="left:40px;top:70px;width:360px;"><p class="atag">人</p><p class="anm">借りる人</p><p class="asb">席で予約する</p></div><div class="an store focal" style="left:560px;top:70px;width:560px;"><p class="atag">表計算</p><p class="anm">備品の予約表</p><p class="asb">空きと予約が一目で分かる</p></div><div class="an " style="left:560px;top:440px;width:560px;"><p class="atag">担当</p><p class="anm">総務課</p><p class="asb">返す日の朝に知らせる</p></div><div class="an store" style="left:1300px;top:70px;width:390px;"><p class="atag">置き場</p><p class="anm">備品の棚</p><p class="asb">2次元コードを貼る</p></div><p class="alab" style="left:504px;top:78px;width:56px;">予約</p><p class="alab" style="left:504px;top:184px;width:56px;">空き</p><p class="alab" style="left:1206px;top:100px;width:52px;">開く</p><p class="alab" style="left:760px;top:300px;width:72px;">返す日</p><p class="anote" style="left:1300px;top:230px;width:180px;">コードから<br>予約表を開ける</p><p class="alab" style="left:320px;top:474px;width:90px;">知らせ</p><p class="alab" style="left:860px;top:594px;width:140px;">借りに行く</p><p class="acall" style="left:880px;top:250px;width:400px;">席で空きが分かるので、<br>出直しがなくなる</p></div><p class="legend">灰の面＝表と置き場　マゼンタの枠＝この仕組みの要　破線の枠＝各課の席</p>
```

### 進め方（パネルの流れ）— 7枚目

時期ごとのパネルを矢印でつなぎ、下端の帯に「その時期に残るもの」。決める時期の工程ボックスを `nd acc`。

```html
<div class="rowc grow" style="align-items:stretch;"><div class="pnl grow"><p class="num">1か月目</p><p class="ph">移す</p><div class="mid l"><div class="nd"><p class="nt">24点を予約表に書き写す</p></div><div class="nd"><p class="nt">使い方を全社に知らせる</p></div></div><div class="chip"><p class="cx">残るもの：予約表</p></div></div><div class="colc" style="justify-content:center;"><svg aria-label="次へ" width="56" height="28" viewBox="0 0 56 28"><line x1="2" y1="14" x2="50" y2="14" stroke="#2A2A2A" stroke-width="3"/><polyline points="40,5 51,14 40,23" fill="none" stroke="#2A2A2A" stroke-width="3"/></svg></div><div class="pnl grow"><p class="num">2か月目</p><p class="ph">使う</p><div class="mid l"><div class="nd lil"><p class="nt">予約表だけで貸し出す</p></div><div class="nd"><p class="nt">出直しと返し忘れを数える</p></div></div><div class="chip"><p class="cx">残るもの：2か月分の件数</p></div></div><div class="colc" style="justify-content:center;"><svg aria-label="次へ" width="56" height="28" viewBox="0 0 56 28"><line x1="2" y1="14" x2="50" y2="14" stroke="#2A2A2A" stroke-width="3"/><polyline points="40,5 51,14 40,23" fill="none" stroke="#2A2A2A" stroke-width="3"/></svg></div><div class="pnl grow"><p class="num">3か月目</p><p class="ph">決める</p><div class="mid l"><div class="nd"><p class="nt">件数を、今と比べる</p></div><div class="nd acc"><p class="nt">続けるか、戻すかを決める</p></div></div><div class="chip"><p class="cx">残るもの：部長会への報告</p></div></div></div>
```

### 費用と測る数字（数字の札＋比べる棒）— 8枚目

左に費用と手間の札、右に「何の数字で成否を見るか」を、今と目標の棒（`cb`）で。目標の棒は `cbf goal`。目標・見込みには、帯で「目標。まだ結果ではない」と書く。

```html
<div class="row grow">
<div class="grow" style="display:flex;flex-direction:column;gap:20px;flex:0 0 620px;">
<div class="kpi"><p class="kpk">追加の費用</p><p class="kpv">0<span class="u">円</span></p><p class="kpn">社内で使っている表計算を使う</p></div>
<div class="kpi dash"><p class="kpk">はじめの手間（見込み）</p><p class="kpv">2<span class="u">時間</span></p><p class="kpn">24点を書き写す。総務課の1名で</p></div>
</div>
<div class="pnl grow" style="align-items:stretch;">
<p class="ph">出直しの件数（1か月）</p>
<div class="mid l" style="gap:36px;">
<div class="cb"><div class="cbl"><p class="cbk">今（紙の台帳）</p><p class="cbv">30件</p></div><div class="cbt"><div class="cbf" style="width:100%;"></div></div></div>
<div class="cb"><div class="cbl"><p class="cbk">3か月目の目標</p><p class="cbv">10件以下</p></div><div class="cbt"><div class="cbf goal" style="width:33.3%;"></div></div></div>
</div>
<div class="chip"><p class="cx">10件以下は目標。まだ結果ではない</p></div>
</div>
</div>
```

### 心配な点と手当て — 9枚目

「論点の行」（`rhd`＋`rw`）を使い、列の見出しを「心配な点｜起きること｜手当て」にする。3行まで。

## 対比（選ばない案 » 推す案、縦の工程）— 見本デッキになし（「»」は対比だけに使う。順番には矢印。並べて見せる2つの仕組みは7枚目）

左のパネルに `dash`、工程ボックスに `gray` と `mute`、矢印は `#8A8985`。右は実線、最後の工程を `acc`、途中の体験を `lil`。間に `<p class="chev">»</p>`。

```html
<div class="nd gray"><p class="nt mute">選ばない案の工程</p></div>
<svg aria-label="下へ" width="28" height="40" viewBox="0 0 28 40"><line x1="14" y1="2" x2="14" y2="34" stroke="#8A8985" stroke-width="3"/><polyline points="5,24 14,35 23,24" fill="none" stroke="#8A8985" stroke-width="3"/></svg>
<div class="nd acc"><p class="nt">推す案の到達点を<span class="em">一語</span>で</p></div>
```

## 分岐（1つの考え → 3〜4つに分かれる）— 5枚目

線はパネルの数だけ下ろす。パネルの中心の x は、3枚なら 281・864・1447、4枚なら 208・645・1083・1520（パネル幅 417、間 20）。4枚の横線は `M208 32 H1520`。

```html
<div class="main" style="gap:0;">
<div class="colc"><p class="num" style="font-size:36px;line-height:52px;padding:10px 48px;border-radius:16px;">中心の考え</p></div>
<svg aria-label="3つに分かれる線" width="1728" height="64" viewBox="0 0 1728 64"><path d="M864 0 V32 M281 32 H1447 M281 32 V64 M864 32 V64 M1447 32 V64" fill="none" stroke="#2A2A2A" stroke-width="3"/></svg>
<div class="row grow"><!-- パネル3枚（grow） --></div>
</div>
```

## 会話のイメージ図（人とAI → 成果物）— 見本デッキになし

```html
<div class="msg"><div class="av"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><circle cx="17" cy="9" r="2.8"/><path d="M17 14c2.7 0 4.5 2 4.5 5"/></svg></div><div class="bub"><p class="bt">人の発言</p></div></div>
<div class="msg"><div class="av ai"><p class="avt">AI</p></div><div class="bub ai"><p class="bt">役割名：AIの発言</p></div></div>
<p class="cap" style="align-self:flex-start;">会話はあくまでイメージ</p>
```

## 時間の帯（長さ＝時間、上に括弧、下にラベル）— 見本デッキになし

```html
<div class="row" style="gap:0;">
<div class="brk" style="flex:0 0 576px;"><p class="brl">まとまりの名前</p><div class="brb"></div></div>
</div>
<div class="tlbar">
<div class="tb w first" style="flex:0 0 216px;"><p class="tbt">15分</p></div>
<div class="tb d" style="flex:0 0 504px;"><p class="tbt inv">35分</p></div>
<div class="tb l" style="flex:0 0 144px;"><p class="tbt">10分</p></div>
<div class="tb g grow"><p class="tbt">30分</p></div>
</div>
<div class="tlab">
<div class="tlc" style="flex:0 0 216px;"><p class="tlt">18:00</p><p class="tln">区間の名前</p></div>
</div>
```

`w`＝導入・締め（surface）、`d`＝主役の区間（ink 塗り）、`l`＝体験（tint）、`g`＝交流（sunk 寄り）。

## 仕様カード（3×2、または1行に4つ）— 11枚目の上の行

```html
<div class="spec">
<div class="sc"><div class="sk"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg><p class="skt">日時</p></div><p class="sv">値を2行まで</p></div>
</div>
```

## 段差の接続（今回 → 次回）— 見本デッキになし

幅 1728・高さ 600 の `position:relative` の箱に、左下に今回のパネル（実線）、右上に次回のパネル（`dash`＝未確定）、間を曲線の矢印（SVG）でつなぎ、矢印の下に「何を引き継ぐか」の帯を2本置く。固定要素は6個。

## 構成図（システム・アーキテクチャ）— 3枚目（下の書き方は別の見本「スライドの採点の仕組み」から）

幅 1728・高さ 660 の `.arch`（`position:relative`）に、ゾーン → ゾーン名 → 線の SVG → ノード → 線のラベル → 注記 の順で置く（後に書いたものが上に描かれる。SVG をゾーンより前に書くと線が隠れる）。固定要素は24個まで（見本は22個）。座標は `.arch` の左上から。

```html
<div class="main" style="margin-top:28px;gap:0;padding-bottom:0;">
<div class="arch">
<div class="zone ext" style="left:0;top:0;width:260px;height:660px;"></div>
<div class="zone" style="left:300px;top:0;width:1428px;height:660px;"></div>
<p class="zh" style="left:20px;top:14px;width:230px;">作業場の外</p>
<p class="zh" style="left:320px;top:14px;width:600px;">作業場（クラウドの作業環境）</p>
<svg style="position:absolute;left:0;top:0;" width="1728" height="660" viewBox="0 0 1728 660"><g fill="none" stroke="#2A2A2A" stroke-width="3">
  <path d="M700 140 H748"/><polyline points="736,131 748,140 736,149"/>          <!-- 横の線と右向きの矢じり -->
  <path d="M1270 140 H1400 V328"/><polyline points="1391,316 1400,328 1409,316"/> <!-- 直角に曲がって下向き -->
</g></svg>
<div class="an store" style="left:420px;top:70px;width:280px;"><p class="atag">HTML・CSS</p><p class="anm">デッキのファイル</p></div>
<div class="an" style="left:750px;top:70px;width:250px;"><p class="atag">Playwright</p><p class="anm">描画</p><p class="asb">HTML を画像に</p></div>
<div class="an ai focal" style="left:1370px;top:330px;width:330px;height:160px;"><p class="atag">AI</p><p class="anm">採点エージェント</p><p class="asb">指摘の表を返す</p></div>
<div class="an ext" style="left:20px;top:480px;width:220px;"><p class="atag">人</p><p class="anm">ユーザー</p></div>
<p class="alab" style="left:1410px;top:236px;width:52px;">画像</p>
<p class="anote" style="left:730px;top:236px;width:300px;">描画中は外への接続を遮断<br>はみ出し・24px未満を検出</p>
<p class="acall" style="left:1046px;top:236px;width:340px;">渡すのは画像と基準だけ。<br>経緯・意図は渡さない</p>
</div>
<p class="legend">灰の面＝ファイル・画像・基準　淡い紫の面＝AI　マゼンタの枠＝この仕組みの要　破線の枠＝作業場の外</p>
</div>
```

- ノードの格子：上の段 `top:70`、下の段 `top:480`、ノードの高さ 140。横の線はノードの縦の中央（上の段は y=140）、矢じりは線の終点から 12px 戻った所に幅 18px で。
- 線はノードの縁で止め、ノードの中に入れない（ノードは白い面なので、入った線は隠れるが矢じりも隠れる）。
- 未確定のノード：`class="an store"` に `style="border-style:dashed;border-color:#8A8985;"`、タグ「予定」。

## 段の地図（流れの段の下に、その段の工夫を吊るす）— 8枚目

設計の考え方・原則のように、同じ重さの項目が並ぶときに使う。カードを3×2に並べると、どの項目も文字だけの箱になり、どこに効くのかが分からない。段の流れ（工程ボックス＋矢印）を上に置き、各項目をカード（`dc`）にして、効く段の真下に短い縦線（`vl`）で吊るす。全体に効く項目は、上の括弧（`brk`）に書く。

- 列は `cols` の中に `col`（372px）と `gap56` を交互に。段の行（`rowc`）の工程ボックスも 372px にそろえ、矢印 56px と間 12px で列の位置を合わせる。
- カードは `dc`（見出し `dct` 28px・700、本文 `dcb` 24px、補足 `dcc`）。リード文で言う1つだけ `dc acc`。
- 1つの段に2枚まで縦に重ねてよい。本文は 24px で13字まで（改行を手で入れる）。

## 論点の行（論点｜原資料の記述 → 言えること）— 10枚目

注意点・よくある読み違い・判断の根拠のように「事実から何が言えるか」を並べるとき。3列のパネルにすると中身が少なく空きが出る。1行に1論点の横長のパネル（`rw`）を3つ重ね、左から 論点（`rwt`＋出どころ `dcc`）、原資料の記述（`rwx`）、矢印、言えること（`rwc` の箱、太字）。上に列の見出し（`rhd`）。

## 項目と値の行（注意事項）— 11枚目

注意事項・前提のように短い文が4〜5つ並ぶとき。箇条書きはパネルの上に寄って下が空く。`kv` の行（左に項目名 `kvk`、右に文 `kvv`、行の間に細い線）をパネルの高さいっぱいに等分する。

## 工程ボックスの変種と短い補足

- `nd list`：パネルの中に 4〜5 行の項目を並べるときの工程ボックス（24px・700・左寄せ）。見本 6枚目。
- `ndc`：工程ボックスの中の補足1〜2行（24px、`ink-3`、中央）。名前（`nt`）の下に置く。見本 2枚目・7枚目。
- 灰の工程ボックス（`nd gray`）は「除く・沈める・選ばない」だけ。割り引く・注記するなど、残るものには使わない。
- 章扉が1枚しかないデッキでは章番号に意味がないので、章を2つ以上に分けるか、章扉を使わない。

## 章扉 — 4枚目・9枚目

```html
<section id="div-x" class="div">
<!-- 右にタイルの飾りの SVG（700×700、left:1092px top:190px。角丸 20 のタイル 4×4、枠 #1A1A1A 3px、1枚 #A8245A・1枚 #1A1A1A で塗り、いくつか抜く。表紙と同じ並び） -->
<div class="crumb"><div class="crl"></div><div class="crd"></div><p class="crt">資料名</p></div>
<p class="dno">01</p>
<p class="dt">章の題</p>
<p class="dd">この章で話すことを1行</p>
</section>
```

## 表紙 — 1枚目

下をそのまま写し、文字だけ入れ替える。タイルの飾り（`svg`）は1文字も変えない（どのデッキでも同じ並び。章扉では同じ並びを 700×700・`left:1092px;top:190px` に広げる）。題（`ct`）は2行、1行11字まで、1語だけ `em`。

```html
<section id="cover" class="cover">
<svg aria-label="タイルの飾り" style="position:absolute;left:1304px;top:96px;" width="520" height="520" viewBox="0 0 520 520"><g fill="#FFFFFF" stroke="#1A1A1A" stroke-width="3"><rect x="30" y="30" width="104" height="104" rx="15"/><rect x="156" y="30" width="104" height="104" rx="15"/><rect x="408" y="30" width="104" height="104" rx="15"/><rect x="30" y="156" width="104" height="104" rx="15"/><rect x="282" y="156" width="104" height="104" rx="15"/><rect x="156" y="282" width="104" height="104" rx="15"/><rect x="408" y="282" width="104" height="104" rx="15"/><rect x="30" y="408" width="104" height="104" rx="15"/><rect x="282" y="408" width="104" height="104" rx="15"/><rect x="408" y="408" width="104" height="104" rx="15"/></g><rect x="156" y="156" width="104" height="104" rx="15" fill="#A8245A"/><rect x="282" y="282" width="104" height="104" rx="15" fill="#1A1A1A"/></svg>
<p class="evt">資料の種類｜場面</p>
<h1 class="ct">題の1行目<br>題の<span class="em">2行目</span></h1>
<p class="csub">何の資料かを1行で</p>
<p class="cmeta" style="margin-top:36px;">だれから、だれへ</p>
<p class="cmeta">断り（練習用・架空など）。日付は、素材にあるときだけ書く</p>
</section>
```

## deck.css

```css
/* 構成図スライド：温白の地、黒バーの見出し、角丸の黒枠パネルを細い矢印でつなぐ構成図。最小文字24px */
section {
  background:#F7F6F2; color:#2B2B2B;
  font-family:'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif; font-weight:400;
  padding:64px 96px 0 96px; display:flex; flex-direction:column;
}
section .hd { display:flex; flex-direction:row; align-items:center; gap:20px; }
section .bar { width:12px; height:56px; background:#1A1A1A; }
section h2 { margin:0; font-size:48px; line-height:60px; font-weight:700; color:#1A1A1A; }
section .lead { margin:14px 0 0 0; font-size:34px; line-height:50px; font-weight:700; color:#1A1A1A; }
section .em { color:#A8245A; font-weight:700; }
section .main { margin-top:36px; flex:1; display:flex; flex-direction:column; gap:24px; padding-bottom:112px; }
section .row { display:flex; flex-direction:row; gap:20px; align-items:stretch; }
section .rowc { display:flex; flex-direction:row; gap:20px; align-items:center; }
section .colc { display:flex; flex-direction:column; align-items:center; gap:12px; }
section .grow { flex:1; }
section .sp { flex:1; }

/* パネル */
section .pnl { background:#FFFFFF; border:3px solid #2A2A2A; border-radius:20px; padding:24px 28px; display:flex; flex-direction:column; align-items:center; gap:14px; }
section .pnl.dash { border-style:dashed; background:#FBFAF8; }
section .pnl.ask { border-color:#A8245A; flex-direction:row; justify-content:center; gap:20px; padding:20px 28px; }
section .ph { margin:0; font-size:36px; line-height:48px; font-weight:700; color:#1A1A1A; text-align:center; }
section .pt { margin:0; font-size:28px; line-height:44px; color:#2B2B2B; text-align:center; }
section .ps { margin:0; font-size:24px; line-height:38px; color:#555552; }
section .psc { margin:0; font-size:24px; line-height:38px; color:#555552; text-align:center; }
section .num { margin:0; font-size:24px; line-height:36px; font-weight:700; color:#FFFFFF; background:#1A1A1A; border-radius:999px; padding:2px 20px; }
section .num.acc { background:#A8245A; }
section .big { margin:0; font-size:88px; line-height:100px; font-weight:900; color:#1A1A1A; }

/* 下端の帯（成果物・要点） */
section .chip { display:flex; flex-direction:row; align-items:center; gap:14px; background:#EDECE8; border-radius:14px; padding:12px 20px; align-self:stretch; }
section .chip .cx { margin:0; font-size:26px; line-height:38px; font-weight:700; color:#1A1A1A; }
section .ico { width:32px; height:32px; color:#1A1A1A; }

/* 工程ボックス */
section .nd { align-self:stretch; background:#FFFFFF; border:3px solid #2A2A2A; border-radius:14px; padding:12px 20px; }
section .nd.gray { background:#EDECE8; border-color:#8A8985; }
section .nd.lil { background:#F3ECF6; }
section .nd.acc { border-color:#A8245A; }
section .nt { margin:0; font-size:28px; line-height:42px; color:#1A1A1A; text-align:center; font-weight:700; }
section .nt.mute { color:#555552; font-weight:400; }

/* チャット */
section .msg { display:flex; flex-direction:row; align-items:flex-start; gap:16px; align-self:stretch; }
section .av { width:56px; height:56px; border-radius:12px; border:3px solid #2A2A2A; background:#FFFFFF; display:flex; align-items:center; justify-content:center; }
section .av.ai { background:#1A1A1A; border-color:#1A1A1A; }
section .avt { margin:0; font-size:24px; line-height:30px; font-weight:900; color:#FFFFFF; }
section .bub { flex:1; background:#FFFFFF; border:3px solid #2A2A2A; border-radius:14px; padding:10px 20px; }
section .bub.ai { background:#F3ECF6; }
section .bt { margin:0; font-size:26px; line-height:40px; color:#1A1A1A; }

/* 注記 */
section .cap { margin:0; font-size:24px; line-height:36px; color:#555552; text-align:center; }
section .chev { margin:0; font-size:72px; line-height:72px; font-weight:900; color:#1A1A1A; }

/* フッター */
section .ft { position:absolute; left:96px; bottom:40px; width:1300px; margin:0; font-size:24px; line-height:30px; color:#555552; }
section .pg { position:absolute; left:1664px; bottom:40px; width:160px; margin:0; text-align:right; font-size:24px; line-height:30px; color:#555552; }

/* 表紙 */
section.cover { background:#FFFFFF; padding:72px 120px 0 120px; }
section .evt { margin:0; font-size:28px; line-height:40px; font-weight:700; color:#1A1A1A; }
section .ct { margin:190px 0 0 0; font-size:96px; line-height:122px; font-weight:900; color:#1A1A1A; }
section .csub { margin:28px 0 0 0; font-size:40px; line-height:58px; font-weight:700; color:#1A1A1A; }
section .cmeta { margin:12px 0 0 0; font-size:28px; line-height:44px; color:#333330; }

/* 章扉 */
section.div { padding:64px 96px 0 96px; }
section .crumb { display:flex; flex-direction:row; align-items:center; gap:16px; }
section .crl { width:160px; height:0; border-top:3px solid #8A8985; }
section .crd { width:14px; height:14px; border-radius:7px; background:#8A8985; }
section .crt { margin:0; font-size:24px; line-height:32px; color:#555552; }
section .dno { margin:300px 0 0 0; font-size:40px; line-height:52px; font-weight:900; color:#A8245A; }
section .dt { margin:8px 0 0 0; font-size:64px; line-height:84px; font-weight:900; color:#1A1A1A; }
section .dd { margin:20px 0 0 0; font-size:30px; line-height:46px; color:#333330; width:900px; }

/* タイムライン */
section .tlbar { display:flex; flex-direction:row; height:76px; border:3px solid #2A2A2A; border-radius:12px; overflow:hidden; }
section .tb { display:flex; align-items:center; justify-content:center; border-left:3px solid #2A2A2A; }
section .tb.first { border-left:none; }
section .tb.w { background:#FFFFFF; }
section .tb.l { background:#F3ECF6; }
section .tb.d { background:#1A1A1A; }
section .tb.g { background:#E4E3DE; }
section .tbt { margin:0; font-size:24px; line-height:30px; font-weight:700; color:#1A1A1A; }
section .tbt.inv { color:#FFFFFF; }
section .tlab { display:flex; flex-direction:row; }
section .tlc { display:flex; flex-direction:column; gap:2px; padding-left:6px; }
section .tlt { margin:0; font-size:24px; line-height:32px; color:#555552; font-variant-numeric:tabular-nums; }
section .tln { margin:0; font-size:26px; line-height:34px; font-weight:700; color:#1A1A1A; }
section .brk { display:flex; flex-direction:column; align-items:center; gap:6px; }
section .brl { margin:0; font-size:26px; line-height:36px; font-weight:700; color:#1A1A1A; text-align:center; }
section .brb { align-self:stretch; height:14px; border:3px solid #2A2A2A; border-bottom:none; }

/* 仕様カード */
section .spec { display:grid; grid-template-columns:1fr 1fr 1fr; gap:16px; }
section .sc { background:#FFFFFF; border:3px solid #2A2A2A; border-radius:16px; padding:14px 22px; display:flex; flex-direction:column; gap:4px; }
section .sk { display:flex; flex-direction:row; align-items:center; gap:10px; }
section .skt { margin:0; font-size:24px; line-height:34px; font-weight:700; color:#555552; }
section .sv { margin:0; font-size:26px; line-height:38px; color:#1A1A1A; }

/* 予算バー */
section .bud { align-self:stretch; display:flex; flex-direction:column; gap:6px; }
section .budl { display:flex; flex-direction:row; justify-content:space-between; }
section .budk { margin:0; font-size:24px; line-height:34px; color:#2B2B2B; }
section .budv { margin:0; font-size:24px; line-height:34px; font-weight:700; color:#1A1A1A; }
section .trk { height:20px; background:#EDECE8; border-radius:10px; overflow:hidden; }
section .fil { height:20px; background:#1A1A1A; border-radius:10px; }

/* 役割リスト */
section .who { align-self:stretch; display:flex; flex-direction:row; align-items:center; gap:14px; }
section .whot { margin:0; font-size:28px; line-height:40px; font-weight:700; color:#1A1A1A; }
section .lst { align-self:stretch; margin:0; padding-left:36px; font-size:24px; line-height:38px; color:#2B2B2B; }

/* 構成図（アーキテクチャ） */
section .arch { position:relative; width:1728px; height:660px; }
section .zone { position:absolute; box-sizing:border-box; border:3px solid #2A2A2A; border-radius:20px; background:#FFFFFF; }
section .zone.ext { border:3px dashed #8A8985; background:#F7F6F2; }
section .zh { position:absolute; margin:0; font-size:24px; line-height:32px; font-weight:700; color:#555552; }
section .an { position:absolute; box-sizing:border-box; height:140px; border:3px solid #2A2A2A; border-radius:14px; background:#FFFFFF; padding:10px 16px; display:flex; flex-direction:column; gap:4px; }
section .an.store { background:#EDECE8; }
section .an.ai { background:#F3ECF6; }
section .an.ext { border-style:dashed; border-color:#8A8985; }
section .an.focal { border-color:#A8245A; }
section .atag { margin:0; align-self:flex-start; font-size:24px; line-height:28px; font-weight:700; color:#FFFFFF; background:#1A1A1A; border-radius:8px; padding:0 10px; }
section .anm { margin:0; font-size:28px; line-height:36px; font-weight:700; color:#1A1A1A; }
section .asb { margin:0; font-size:24px; line-height:32px; color:#555552; }
section .alab { position:absolute; margin:0; font-size:24px; line-height:30px; font-weight:700; color:#2B2B2B; }
section .acall { position:absolute; margin:0; font-size:26px; line-height:36px; font-weight:700; color:#1A1A1A; }
section .legend { margin:12px 0 0 0; font-size:24px; line-height:32px; color:#555552; }
section .anote { position:absolute; margin:0; font-size:24px; line-height:32px; color:#555552; }
section .vf { display:grid; grid-template-columns:1fr 1fr; gap:14px; align-self:stretch; }
section .nd.list .nt { font-size:24px; line-height:34px; text-align:left; font-weight:700; }
section .nd .ndc { margin:0; font-size:24px; line-height:32px; color:#555552; text-align:center; }
section .sc.lg { padding:22px 28px; }
section .sc.lg .skt { font-size:30px; line-height:44px; color:#1A1A1A; }
section .sc.lg .sv { font-size:28px; line-height:46px; margin-top:8px; }
section .lst.lg { font-size:26px; line-height:42px; }
/* 段の地図（設計の考え方） */
section .cols { display:flex; flex-direction:row; gap:12px; align-items:flex-start; }
section .col { flex:0 0 372px; display:flex; flex-direction:column; align-items:stretch; gap:16px; }
section .gap56 { flex:0 0 56px; }
section .vl { align-self:center; width:3px; height:28px; background:#2A2A2A; margin:-16px 0 -16px 0; }
section .dc { background:#FFFFFF; border:3px solid #2A2A2A; border-radius:14px; padding:16px 22px; display:flex; flex-direction:column; gap:6px; }
section .dc.acc { border-color:#A8245A; }
section .dct { margin:0; font-size:28px; line-height:38px; font-weight:700; color:#1A1A1A; }
section .dcb { margin:0; font-size:24px; line-height:36px; color:#2B2B2B; }
section .dcc { margin:0; font-size:24px; line-height:32px; color:#555552; }
/* 論点の行（読むときの注意） */
section .rhd { display:grid; grid-template-columns:400px 1fr 56px 1fr; column-gap:24px; padding:0 31px; }
section .rhd p { margin:0; font-size:24px; line-height:32px; font-weight:700; color:#555552; }
section .rw { display:grid; grid-template-columns:400px 1fr 56px 1fr; column-gap:24px; align-items:center; background:#FFFFFF; border:3px solid #2A2A2A; border-radius:20px; padding:20px 28px; }
section .rwh { display:flex; flex-direction:column; gap:6px; }
section .rwt { margin:0; font-size:32px; line-height:44px; font-weight:700; color:#1A1A1A; }
section .rwx { margin:0; font-size:28px; line-height:42px; color:#2B2B2B; }
section .rwc { background:#FFFFFF; border:3px solid #2A2A2A; border-radius:14px; padding:14px 20px; }
section .rwc p { margin:0; font-size:28px; line-height:42px; font-weight:700; color:#1A1A1A; }
/* 項目と値の行（注意事項） */
section .kv { align-self:stretch; flex:1; display:flex; flex-direction:row; align-items:center; gap:24px; border-top:2px solid #C9C8C3; }
section .kv:first-of-type { border-top:none; }
section .kvk { margin:0; flex:0 0 120px; font-size:24px; line-height:34px; font-weight:700; color:#555552; }
section .kvv { margin:0; flex:1; font-size:28px; line-height:42px; color:#1A1A1A; }

/* ── 大きい段（lg）：箱が6つ以下の枚に付ける。文字を1段上げる ── */
section.lg .ph { font-size:40px; line-height:54px; }
section.lg .pt { font-size:32px; line-height:48px; }
section.lg .ps, section.lg .psc, section.lg .dcc, section.lg .cap { font-size:28px; line-height:40px; }
section.lg .num { font-size:28px; line-height:40px; padding:2px 24px; }
section.lg .nd { padding:16px 22px; }
section.lg .nt { font-size:32px; line-height:46px; }
section.lg .nd .ndc { font-size:28px; line-height:38px; }
section.lg .chip { padding:14px 22px; }
section.lg .chip .cx { font-size:30px; line-height:42px; }
section.lg .rhd p { font-size:28px; line-height:38px; }
section.lg .rwt { font-size:36px; line-height:50px; }
section.lg .rwx, section.lg .rwc p { font-size:32px; line-height:46px; }
section.lg .kvk { font-size:28px; line-height:40px; flex-basis:220px; }
section.lg .kvv { font-size:34px; line-height:48px; }
section.lg .tln { font-size:30px; line-height:40px; }
section.lg .tlt, section.lg .tbt { font-size:28px; line-height:36px; }
section.lg .brl { font-size:30px; line-height:40px; }
/* 主役を縦の中央に：パネルの中で、見出しと下端の帯のあいだを使い切る */
section .mid { flex:1; align-self:stretch; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px; }
section .mid.l { align-items:stretch; }
/* 絵（線の小さな絵。箱やパネルの中で、語と組で使う） */
section .pic { width:128px; height:128px; flex:none; }
section .pic.s { width:56px; height:56px; }
/* 数字の札（計画・見込み・結果の数字を1つずつ） */
section .kpi { flex:1; background:#FFFFFF; border:3px solid #2A2A2A; border-radius:20px; padding:22px 28px; display:flex; flex-direction:column; gap:4px; }
section .kpi.dash { border-style:dashed; border-color:#8A8985; background:#FBFAF8; }
section .kpk { margin:0; font-size:28px; line-height:40px; font-weight:700; color:#555552; }
section .kpv { margin:0; font-size:96px; line-height:108px; font-weight:900; color:#1A1A1A; font-variant-numeric:tabular-nums; }
section .kpv .u { font-size:44px; }
section .kpn { margin:0; font-size:28px; line-height:40px; color:#2B2B2B; }
/* 比較表（選択肢を行に、見る点を列に） */
section .cmp { flex:1; display:flex; flex-direction:column; gap:14px; }
section .cmh, section .cmr { display:grid; grid-template-columns:420px 1fr 1fr 1fr 1fr; column-gap:16px; align-items:center; }
section .cmh { padding:0 31px; }
section .cmh p { margin:0; font-size:28px; line-height:38px; font-weight:700; color:#555552; }
section .cmr { flex:1; background:#FFFFFF; border:3px solid #2A2A2A; border-radius:20px; padding:12px 28px; }
section .cmr.pick { border-color:#A8245A; }
section .cmr.off { background:#FBFAF8; border-style:dashed; border-color:#8A8985; }
section .cmn { margin:0; font-size:34px; line-height:46px; font-weight:700; color:#1A1A1A; }
section .cms { margin:0; font-size:28px; line-height:38px; color:#555552; }
section .cmc { margin:0; font-size:30px; line-height:42px; color:#1A1A1A; }
section .cmc b { font-weight:900; font-size:38px; margin-right:12px; }
/* 画面のイメージ（表計算やアプリの画面を、枠と格子で描く） */
section .scr { background:#FFFFFF; border:3px solid #2A2A2A; border-radius:20px; overflow:hidden; display:flex; flex-direction:column; }
section .scb { display:flex; flex-direction:row; align-items:center; gap:10px; padding:14px 22px; background:#EDECE8; border-bottom:3px solid #2A2A2A; }
section .scd { width:16px; height:16px; border-radius:8px; border:3px solid #2A2A2A; }
section .sct { margin:0 0 0 12px; font-size:28px; line-height:36px; font-weight:700; color:#1A1A1A; }
section .grd { flex:1; display:grid; }
section .gc { border-right:2px solid #C9C8C3; border-bottom:2px solid #C9C8C3; display:flex; align-items:center; padding:0 18px; font-size:28px; line-height:36px; color:#1A1A1A; }
section .gc.h { background:#F7F6F2; font-weight:700; color:#555552; justify-content:center; }
section .gc.k { font-weight:700; }
section .gc.on { background:#EDECE8; justify-content:center; }
section .gc.me { background:#A8245A; color:#FFFFFF; font-weight:700; justify-content:center; }
/* 図の横に置く注記（番号つき） */
section .call { display:flex; flex-direction:row; align-items:flex-start; gap:16px; }
section .cno { margin:0; flex:none; width:48px; height:48px; border-radius:24px; background:#1A1A1A; color:#FFFFFF; font-size:28px; line-height:48px; font-weight:700; text-align:center; }
section .ctx { margin:0; font-size:30px; line-height:44px; color:#1A1A1A; }
section .ctx b { font-weight:700; }
/* 手順の行（パネルの中に、番号・絵・語を横に） */
section .stp { align-self:stretch; display:flex; flex-direction:row; align-items:center; gap:18px; background:#FFFFFF; border:3px solid #2A2A2A; border-radius:14px; padding:12px 20px; }
section .stp.gray { background:#EDECE8; border-color:#8A8985; }
section .stp.acc { border-color:#A8245A; }
section .stt { margin:0; flex:1; font-size:32px; line-height:44px; font-weight:700; color:#1A1A1A; }
section .stp.gray .stt { color:#555552; font-weight:400; }
/* 比べる棒（今と目標を、同じ尺で） */
section .cb { align-self:stretch; display:flex; flex-direction:column; gap:8px; }
section .cbl { display:flex; flex-direction:row; justify-content:space-between; align-items:baseline; }
section .cbk { margin:0; font-size:28px; line-height:40px; color:#2B2B2B; }
section .cbv { margin:0; font-size:44px; line-height:52px; font-weight:900; color:#1A1A1A; font-variant-numeric:tabular-nums; }
section .cbt { height:36px; background:#EDECE8; border-radius:10px; overflow:hidden; }
section .cbf { height:36px; background:#1A1A1A; border-radius:10px; }
section .cbf.goal { background:#A8245A; }
```
