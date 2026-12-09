# SpeechBubble

人物の言葉を見せる、四角い白い枠。左向きの小さなしっぽが人物を指します。

## 決まり

- 白（`sheet`）の面に、2pxの墨の縁。角は立てる。影は付けない。
- 文字は `bubble`（34px 700）。1〜2行。長い説明は吹き出しに入れず、下に `caption` で添える。
- しっぽは `x-shape kind="diamond"`（28px、白地・2pxの墨の縁）を枠の左端に置き、枠をその上に重ねる。半分が枠に隠れて、左向きの三角に見える。
- 人物の頭の高さに、人物の右へ置く。登壇予定者・参加者・司会それぞれの言葉に使う。

## Claudeのスライドでの書き方

```html
<x-shape kind="diamond" style="position:absolute;left:276px;top:373px;width:28px;height:28px;background:#FFFFFF;border:2px solid #1A1A18"></x-shape>
<div style="position:absolute;left:290px;top:345px;width:900px;background:#FFFFFF;border:2px solid #1A1A18;padding:16px 28px"><p style="font-size:34px;font-weight:700;line-height:1.4;color:#1A1A18">AIが好きな人の、いつもの使い方を話します</p></div>
```

しっぽを先に書き、枠を後に書きます（あとに書いたものが上に重なります）。
