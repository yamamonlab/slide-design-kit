# ProcessFlow

業務の流れを、「これまで」と「今のやり方」の2段で見せる図。AIの工程だけを黒にします。

## 決まり

- 上段が「これまで」、下段が「今のやり方」。左に段の名前（明朝44px）と人物（上半身）を置き、右に4つの箱を矢印でつなぐ。
- 箱は白（`sheet`）・2pxの墨の縁・角は立てる。文字は26px 700。AIの工程は `ink` 塗り・`sheet` 文字。
- 矢印は2〜3pxの墨の線に、小さな塗りの矢じり。
- 注目させたい工程の上に、白抜きの番号の丸（①②③）を置き、下の凡例（番号＋見出し＋1行の説明）とつなぐ。
- 例の手順は足元に「例（イメージ）です」と書く。作った数値を載せない。

## Claudeのスライドでの書き方

```html
<div style="position:absolute;left:800px;top:650px;width:280px;height:110px;display:flex;align-items:center;justify-content:center;background:#1A1A18;border:2px solid #1A1A18"><p style="font-size:26px;font-weight:700;line-height:1.3;color:#FFFFFF;text-align:center">AIが要点を出す</p></div>
<x-connector x1="720" y1="705" x2="800" y2="705" head="end" head-end="filled" route="straight" style="color:#1A1A18;border-width:3px"></x-connector>
```
