# Comparison

比較。左に現状（As-Is、`surface-subtle`）、右にあるべき姿（To-Be、`surface-key` とkeyの枠）を置き、間を矢印でつなぐ。

**使う側が用意するもの**：`div.bs-compare` の中に、`div.bs-compare-pane.bs-compare-asis`、`div.bs-compare-arrow`、`div.bs-compare-pane.bs-compare-tobe` の3つ。各パネルに `h3` と `ul.bs-list`。

- 左右の項目数と順番を揃え、1行目同士・2行目同士が対応するように書く。
- 「現状 → あるべき姿」以外にも「他社 → 当社」「案A / 案B」に使えるが、優劣のない2案の比較では矢印を外し、両方を `surface-subtle` にする。
- 右側だけを強調する。左側に赤やリスク色を使って「悪さ」を演出しない。
