# Panel

内容を載せる半透明のパネル。地の光がうっすら透けます。

- `.stk-panel`：標準（プロフィール、使い方の3枚）。`radius-panel`・`shadow-panel`・縁は `hairline`。
- `.stk-panel--card`：小さいカード（AIとの出会いの3枚）。影なし、`radius-card`。
- `.stk-panel--soft`：一段控える面（事例の「これまで」）。主役と比べて退かせたいときに使う。
- 中はラベル（`.stk-label`）→ 本文の順。見出しが要るときは32px / 700。
- 縁の片側だけ色を付けない。パネルどうしは gap で離し、重ねない。
