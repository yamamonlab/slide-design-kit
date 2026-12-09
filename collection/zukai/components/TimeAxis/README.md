# TimeAxis

当日の流れを、実際の長さの比率で横に並べた時間軸。登壇予定者の出番を黒い帯にします。

## 決まり

- 長さは時間に比例させる（例: 1分＝14px。18:30〜20:30の120分＝1680px）。短い区間のラベルは「開会」「締め」のように縮める。
- 登壇予定者の出番は `ink` 塗り・`sheet` 文字の帯。運営の区間は `sunk`、前後の区間（集合・交流）は点線の枠。
- 隣り合う帯は2pxだけずらして、黒い帯どうしの間に紙の色の線が出るようにする。
- 時刻は帯の下に Plex Mono 24px、境界に2px×16pxの目盛り。登壇予定者の出番は括弧（上辺と両端の線）でくくり、上に「登壇予定者の出番（約45分）」と書く。
- 人物と吹き出しは括弧の上に置く。足元に「黒い帯が登壇予定者の出番です」と注記する。

## Claudeのスライドでの書き方

各区間は `position:absolute` の `div`（`left` と `width` で長さを決める）。

```html
<div style="position:absolute;left:680px;top:600px;width:282px;height:90px;display:flex;align-items:center;justify-content:center;background:#1A1A18;border:2px solid #1A1A18"><p style="font-family:'Zen Old Mincho', Georgia, serif;font-size:30px;font-weight:700;line-height:1.2;color:#FFFFFF">LT　20分</p></div>
<div style="position:absolute;left:680px;top:554px;width:632px;height:18px;border-top:2px solid #1A1A18;border-left:2px solid #1A1A18;border-right:2px solid #1A1A18"></div>
```
