# tools：手描きの形を作る道具

コミュニティスライドの「手描きの線・にじみ面・小物の絵」を、SVG の文字列として作る Python の道具です（Python 3 の標準ライブラリだけで動く）。乱数の種を決めてあるので、何度作っても同じ形になります。

| ファイル | 中身 |
|---|---|
| `hand.py` | 揺れのフィルター（`wobble_filter`）、にじみ面（`blob` / `pane`）、手描きの区切り線（`hline`）、キャラが立つ地面（`ground`）、マーカー（`marker`） |
| `gfx.py` | 小物の絵（乾杯・マイク・会話・挙手など、200×200 の座標で描いて揺らす）、AI 同僚の顔3体、券の形、小旗、時間に比例した帯（`ribbon`）、円のワーク時間（`ring`）、矢印 |

```python
import sys; sys.path.insert(0, 'collection/nijimi/tools')
import gfx
svg = gfx.mic(160)          # 160px 四方のマイクの絵（<svg>…</svg> の文字列）
band = gfx.ribbon(1600, 90) # 90分の会の時間の帯（区間は gfx.EVENING。例の値なので、自分の会に合わせて渡す）
```

- Slides 形式のデッキでは、SVG の width・height を viewBox と同じにする。フィルターは SVG ごとに持つ（ほかの SVG の `id` を参照しない）。
- 絵の色はトークンの値（`INK` と、キャラの色を淡くした面の色）を直書きしている。色を変えるときは `hand.py` の先頭の値を変える。
- 会の中身（進行・名前・時刻）はここに書かない。デッキを作るスクリプトの側で渡す。
