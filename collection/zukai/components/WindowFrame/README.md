# WindowFrame

オンライン配信の画面を表す窓。角丸を許す唯一の部品です。

## 決まり

- 白（`sheet`）の面に2pxの墨の縁、角は `radius-window`（16px）。上部に高さ44pxの帯（`sunk`、下に2pxの墨の線）。
- 帯の左に、墨の丸（14px）と「LIVE」（Plex Mono 24px、字間2px）。
- 中には、会場で見えているものと同じ人物とスライドを小さく入れる。
- 窓の下に「オンライン｜ライブ配信（アーカイブなし）」のようなキャプションを置く。

## Claudeのスライドでの書き方

窓の本体と帯は別の固定位置の `div` にします（角丸の窓は `overflow:hidden`）。

```html
<div style="position:absolute;left:1190px;top:300px;width:610px;height:400px;background:#FFFFFF;border:2px solid #1A1A18;border-radius:16px;overflow:hidden"></div>
<div style="position:absolute;left:1192px;top:302px;width:606px;height:44px;background:#F2EFE8;border-bottom:2px solid #1A1A18"></div>
```
