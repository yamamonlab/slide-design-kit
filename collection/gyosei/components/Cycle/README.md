# Cycle

循環図。PDCAのように繰り返す3〜5段階を円周上に置き、時計回りの矢印でつなぐ。今の段階だけをkeyの塗りにする。

**使う側が用意するもの**：`figure.bs-cycle` の中にインラインSVG。円周は `circle.ring`、矢印は `polygon.arrow`、段階は `circle.node`（今の段階は `circle.node.node-key`）、頭文字は `text.letter`（塗りの段階は `.letter-on`）、段階名は `text.bs-cycle-label`。SVGに `role="img"` と、段階と現在地を書いた `aria-label` を付ける。

- 段階は上から時計回りに置く（4段階なら上・右・下・左）。
- 段階名は2〜4字。各段階の内容と時期は、右の表（DataTable）に書く。
- 今の段階は、円の塗りと表の強調行（`.bs-hl`）の両方で示す。
- 円の中や矢印の上に説明文を書かない。
