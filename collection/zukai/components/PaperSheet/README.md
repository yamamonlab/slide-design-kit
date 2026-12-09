# PaperSheet

記入シートの実物イメージ。登壇者に書いてもらうスライドを、実際のスライドの縮小版として見せる紙の物です。

## 決まり

- 白（`sheet`）・2pxの墨の縁・角は立てる・16:9に近い縦横比。影は付けない（紙の資料を表す場合だけ `shadow-paper`）。
- 右上に朱の判（`SealMark` 56px）。これが「お渡しするテンプレート」の印。上端の朱の帯は引かない。
- 中身は実物と同じ構成にする。区分のラベル（`caption` ・tan）、見出し（`heading`）、記入欄の行。
- 記入欄は【 】の中に何を書くかを、`caption`（tan）で示す。行は1pxの罫（`kei`）で区切り、箇条書きの黒丸は使わない。
- 右下に `1 / 2` のように、シートの番号を Plex Mono で置く。

## Claudeのスライドでの書き方

行は `padding:8px 0; border-top:1px solid #D5CFC3` の `p` を並べます。

```html
<div style="display:flex;align-items:baseline;gap:20px;padding:8px 0px;border-top:1px solid #D5CFC3"><p style="width:170px;font-size:24px;font-weight:700;line-height:1.4">お名前・所属</p><p style="flex:1;font-size:24px;line-height:1.4;color:#66635D">【お名前と所属】</p></div>
```
