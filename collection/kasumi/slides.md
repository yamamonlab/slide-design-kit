# Slides 形式で写して使う見本

「霞ヶ関スライド」のデッキは、Slides の `format` つきのデッキ（共有の `project/deck.css` とクラス）で組む。下の「deck.css」をそのままデッキの `project/deck.css` に置き、各スライドは見本のマークアップを写して中身を入れ替える。値は `tokens.json` の hex（Slides の中では `var()` を使えないため直書き）。

## 寸法

- 余白：左右 96px、上 64px。本文領域の幅 1728px。足元の注とページ番号は下から 32px。
- 4:4:4 の1列は 544px、列の間 48px（列の左端は 96・688・1280）。6:6 の1列は 840px。
- 縦の目安（1枚目）：ヘッダー（ラベル・タイトル・メッセージ・罫）で約 245px、基本情報の帯 78px、上段 約 320px、下段 約 300px。下段の下端は y 990 まで。
- 和文は文字の途中で折れる。行の長さは 文字数×24px が箱の内幅（544−32＝512px なら約21字）に収まるように書く。

## ヘッダー（全ページ共通）

```html
<div class="doc"><p class="docno">資料1</p><p class="docdate">令和X年（20XX年）X月X日<br>企画ドラフト</p></div>
<div class="topic"><p class="tno">01</p><p class="tname">事業概要</p></div>
<h2>「〇〇」の概要</h2>
<p class="msg">1枚の結論を1文で</p>
<div class="hrule"></div>
```

## 基本情報の帯（区切りを下の列の端にそろえる）

```html
<div class="facts">
<div class="fc first" style="flex:0 0 544px;box-sizing:border-box;"><p class="fk">開催日時</p><p class="fv">令和X年X月X日（X）18:00〜20:00</p></div>
<div class="fc" style="flex:0 0 380px;box-sizing:border-box;"><p class="fk">会場</p><p class="fv">…</p></div>
<div class="fc" style="flex:0 0 212px;box-sizing:border-box;"><p class="fk">規模・費用</p><p class="fv">…</p></div>
<div class="fc" style="flex:1;"><p class="fk">対象</p><p class="fv">…</p></div>
</div>
```

## 上段（4:4:4 と三角）

```html
<div class="row3">
<div class="box"><p class="bh">現状・課題</p><div class="bb"><ul class="ul"><li>…</li></ul></div></div>
<div class="box"><p class="bh">取組の方向性</p><div class="bb"><p class="pt"><b style="color:#1a1a1a;">【見出し語】</b>説明</p></div></div>
<div class="box"><p class="bh">内容</p><div class="bb">…</div></div>
<svg aria-label="次へ" style="position:absolute;left:558px;top:150px;" width="20" height="40" viewBox="0 0 20 40"><polygon points="0,0 20,20 0,40" fill="#0017c1"/></svg>
<svg aria-label="次へ" style="position:absolute;left:1150px;top:150px;" width="20" height="40" viewBox="0 0 20 40"><polygon points="0,0 20,20 0,40" fill="#0017c1"/></svg>
</div>
```

下段は同じ `row3` で、見出し帯を `class="bh sub"` にする。

## 時間の帯と時刻の行

1分あたりの幅を1つ決める（箱の内幅 508px で 120分なら 4.23px）。主役の区間だけ `seg key`。5分などの細い区間はラベルを置かず、時刻の行で書く。

```html
<div class="band"><div class="seg first lo" style="flex:0 0 169px;"><p class="sl">導入40分</p></div><div class="seg key" style="flex:0 0 191px;"><p class="sl inv">体験45分</p></div><div class="seg kb" style="flex:1;"><p class="sl">交流30分</p></div><div class="seg lo" style="flex:0 0 21px;"></div></div>
<div class="tt"><p class="tm">18:00</p><p class="tx">受付・開会・乾杯</p></div>
```

## 予算の行

```html
<div class="br"><p class="bk">品目（元の表記のまま）</p><p class="bv">30,000〜40,000円（例）</p></div>
<div class="br total"><p class="bk">合計（目安）</p><p class="bv">40,000〜50,000円（例）</p></div>
<p class="note">上限 50,000円（例）。前提を1行で</p>
```

## 体制図（線で上下関係を描かない）

```html
<div style="position:relative;height:360px;margin:12px 0 0 0;">
<div class="ob" style="left:8px;top:0;"><p class="or">主催</p><p class="on">名前</p><p class="od">役割1<br>役割2</p></div>
<div class="ob" style="left:428px;top:0;">…</div>
<div class="ob" style="left:8px;top:200px;"><p class="or">会場</p><p class="on">…</p><p class="od">…<br>確保・申請：〇〇</p></div>
<div class="ob" style="left:428px;top:200px;">…</div>
</div>
```

## 工程表（決まった日付だけ菱形、未定は文字）

```html
<div class="gr"><p class="gl">確認事項の回答</p><x-shape kind="diamond" style="position:absolute;left:226px;top:10px;width:28px;height:28px;background:#0017c1;"></x-shape><p class="gdl" style="left:262px;top:9px;width:200px;">X/X 正午</p></div>
<div class="gr"><p class="gl">告知の公開</p><p class="gdl" style="left:200px;top:9px;width:600px;color:#4d4d4d;font-weight:400;">公開日は確認事項4で決定</p></div>
<p class="leg"><span style="color:#0017c1;">◆</span> 期日（確定）。そのほかの日程は確認事項の回答を受けて決める</p>
```

見出し（`.gh`）は1段目に月、2段目に旬。列は 旬＝103px、ラベル列 200px。

## 確認事項の表

```html
<table class="ct">
<tr class="hd"><th style="width:6%;">No.</th><th style="width:24%;">項目</th><th style="width:70%;">確認したいこと</th></tr>
<tr><td>1</td><td>…</td><td>…</td></tr>
</table>
```

## 足元

```html
<p class="src">注：検討中・未確定のことを1行で。</p>
<p class="pg">1 / 2</p>
```

## deck.css

```css
/* 霞ヶ関スライド（土台：行政デザインスライド）。配布・印刷を前提に密度を上げ、最小の文字は24px */
section {
  background:#ffffff; color:#1a1a1a;
  font-family:'Noto Sans JP','BIZ UDPGothic','Hiragino Sans','Yu Gothic',Meiryo,sans-serif;
  padding:64px 96px 0 96px; display:flex; flex-direction:column;
}
section .topic { display:flex; flex-direction:row; align-items:center; gap:12px; }
section .tno { margin:0; font-size:24px; line-height:1; font-weight:700; color:#ffffff; background:#0017c1; padding:6px 12px; }
section .tname { margin:0; font-size:24px; line-height:1; font-weight:700; color:#0017c1; }
section h2 { margin:12px 0 0 0; width:1500px; font-size:48px; line-height:1.4; font-weight:700; color:#1a1a1a; }
section .msg { margin:0; width:1500px; font-size:32px; line-height:1.5; font-weight:700; color:#0017c1; }
section .doc { position:absolute; left:1384px; top:64px; width:440px; display:flex; flex-direction:column; align-items:flex-end; gap:8px; }
section .docno { margin:0; border:2px solid #1a1a1a; padding:4px 20px; font-size:24px; line-height:1.3; font-weight:700; color:#1a1a1a; }
section .docdate { margin:0; font-size:24px; line-height:1.3; color:#4d4d4d; text-align:right; }
section .hrule { margin-top:12px; height:3px; background:#1a1a1a; }

/* 開催の基本情報の帯 */
section .facts { margin-top:16px; display:flex; flex-direction:row; border:2px solid #949494; }
section .fc { display:flex; flex-direction:column; gap:2px; padding:6px 16px; border-left:2px solid #949494; }
section .fc.first { border-left:none; }
section .fk { margin:0; font-size:24px; line-height:1.3; font-weight:700; color:#4d4d4d; }
section .fv { margin:0; font-size:24px; line-height:1.3; font-weight:700; color:#1a1a1a; }

/* 4:4:4 の箱 */
section .row3 { position:relative; margin-top:16px; display:grid; grid-template-columns:544px 544px 544px; column-gap:48px; }
section .box { border:2px solid #949494; display:flex; flex-direction:column; }
section .bh { margin:0; background:#0017c1; color:#ffffff; font-size:26px; line-height:1.3; font-weight:700; padding:6px 16px; }
section .bh.sub { background:#e8f1fe; color:#0017c1; }
section .bb { flex:1; padding:12px 16px; display:flex; flex-direction:column; gap:10px; }
section .ul { margin:0; padding-left:28px; font-size:24px; line-height:1.45; color:#1a1a1a; }
section .ul li { margin-top:6px; margin-bottom:0; }
section .pt { margin:0; font-size:24px; line-height:1.45; color:#1a1a1a; }
section .pt b, section .ul b { color:#0017c1; }
section .note { margin:0; font-size:24px; line-height:1.4; color:#4d4d4d; }

/* 当日の流れ */
section .band { display:flex; flex-direction:row; height:48px; border:2px solid #1a1a1a; }
section .seg { display:flex; align-items:center; justify-content:center; border-left:2px solid #1a1a1a; }
section .seg.first { border-left:none; }
section .seg.lo { background:#f2f2f2; }
section .seg.key { background:#0017c1; }
section .seg.kb { background:#ffffff; }
section .sl { margin:0; font-size:24px; line-height:1; font-weight:700; color:#1a1a1a; }
section .sl.inv { color:#ffffff; }
section .tt { display:flex; flex-direction:row; gap:12px; }
section .tm { margin:0; width:80px; font-size:24px; line-height:1.35; font-weight:700; color:#4d4d4d; font-variant-numeric:tabular-nums; }
section .tx { margin:0; flex:1; font-size:24px; line-height:1.35; color:#1a1a1a; }

/* 手順 */
section .step { display:flex; flex-direction:row; gap:12px; align-items:flex-start; }
section .sn { margin:0; width:36px; height:36px; border-radius:9999px; background:#0017c1; color:#ffffff; font-size:24px; line-height:36px; font-weight:700; text-align:center; }
section .sx { margin:0; flex:1; font-size:24px; line-height:1.4; color:#1a1a1a; }

/* 予算 */
section .br { display:flex; flex-direction:row; justify-content:space-between; padding:4px 0; border-bottom:2px solid #e6e6e6; }
section .br.total { border-bottom:none; border-top:3px solid #1a1a1a; padding-top:8px; }
section .bk { margin:0; font-size:24px; line-height:1.35; color:#1a1a1a; }
section .bv { margin:0; font-size:24px; line-height:1.35; color:#1a1a1a; text-align:right; font-variant-numeric:tabular-nums; }
section .br.total .bk, section .br.total .bv { font-weight:700; }

/* 2枚目：6:6 */
section .row2 { margin-top:16px; display:grid; grid-template-columns:840px 840px; column-gap:48px; }
section .ob { position:absolute; width:404px; height:160px; box-sizing:border-box; border:2px solid #949494; background:#ffffff; padding:10px 16px; display:flex; flex-direction:column; gap:2px; }
section .ob.key { border:3px solid #0017c1; }
section .or { margin:0; font-size:24px; line-height:1.3; font-weight:700; color:#4d4d4d; }
section .on { margin:0; font-size:26px; line-height:1.3; font-weight:700; color:#1a1a1a; }
section .od { margin:0; font-size:24px; line-height:1.3; color:#1a1a1a; }
section .olab { position:absolute; margin:0; font-size:24px; line-height:1.3; font-weight:700; color:#0017c1; text-align:center; }

section .gh { position:relative; height:70px; border-bottom:2px solid #1a1a1a; }
section .gy { position:absolute; margin:0; font-size:24px; line-height:1.3; font-weight:700; color:#1a1a1a; text-align:center; }
section .gp { position:absolute; margin:0; font-size:24px; line-height:1.3; color:#4d4d4d; text-align:center; }
section .gr { position:relative; height:48px; border-bottom:2px solid #e6e6e6; }
section .gl { position:absolute; left:0; top:9px; width:196px; margin:0; font-size:24px; line-height:1.3; font-weight:700; color:#1a1a1a; }
section .gbar { position:absolute; top:14px; height:20px; background:#949494; }
section .gdl { position:absolute; margin:0; font-size:24px; line-height:1.3; font-weight:700; color:#0017c1; }
section .leg { margin:8px 0 0 0; font-size:24px; line-height:1.4; color:#4d4d4d; }

section .ct { font-size:24px; line-height:1.3; color:#1a1a1a; }
section .ct .hd { background:#f2f2f2; }

/* 足元 */
section .src { position:absolute; left:96px; bottom:32px; width:1500px; margin:0; font-size:24px; line-height:1.3; color:#666666; }
section .pg { position:absolute; left:1624px; bottom:32px; width:200px; margin:0; font-size:24px; line-height:1.3; color:#666666; text-align:right; font-variant-numeric:tabular-nums; }
```
