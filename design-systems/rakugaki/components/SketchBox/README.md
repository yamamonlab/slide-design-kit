# SketchBox

2度なぞった手描きの箱と矢印、章の見出し。らくがき図解スライドの基本の形。

- 箱は `tools/sketch.py` の `box`。角丸 18px、面を 2〜3px ずらして塗り、枠（`rule` 3px）を2度なぞる。
- 面の色：その章の箱は `tint-n`、済み・選ばない側は `sunk`、それ以外は `surface`。焦点の箱は枠を `accent` 4px（1つまで）。
- 先の段・未確定は `rule-mid` 2.5px の破線で、面を塗らない。ラベルは `ink-3`。
- 矢印は `arrow`（折れ線）か `curve_arrow`（ゆるい曲線）。開いた矢じり。
- 見出し：番号の丸（`tint-n` の面・`deep-n` 4px の縁）＋タイトル＋章の色の下線（5px）。
- ラベルは SVG に入れず、HTML の文字（Klee One 30px）を箱の上に重ねる。
