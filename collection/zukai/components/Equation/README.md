# Equation

「A ＋ B ＝ C」の式。何と何が合わさって何になるかを、人物と結果の紙で見せます。

## 決まり

- 左から、人物A（全身・高さ440px前後）、「＋」、人物B（上半身・高さ330px前後）、「＝」、結果の紙。
- 「＋」「＝」は Zen Old Mincho 100px 500。色は `ink`。
- 人物の足元に細い地の線（2px）を引き、その下に役の名前（`heading` 40px）と1〜2行の補足（`caption` ・tan）を中央に揃える。
- 結果の紙は白・2pxの墨の縁。ラベル（`caption` 700・tan）、結果の言葉（`cover-title` に近い64px明朝）、短い罫、説明の2行。
- 動きは左から順に出す（人物A → ＋ → 人物B → ＝ → 紙がぽんと出る）。

## Claudeのスライドでの書き方

```html
<p data-build-in="fade 2" style="position:absolute;left:600px;top:470px;width:110px;font-family:'Zen Old Mincho', Georgia, serif;font-size:100px;font-weight:500;line-height:1.25;color:#1A1A18;text-align:center">＋</p>
```
