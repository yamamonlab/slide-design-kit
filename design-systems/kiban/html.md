# 普通の HTML で作る（正本の形）

このキットのデッキの**正本は普通の HTML** で書く。どのエージェント（Claude・Codex・Gemini など）でも、人でも、同じ形で書き、同じスクリプトで書き出して確かめる。Claude の Slides で使うときだけ、正本から Slides 形式に変える（下の「正本と Claude の Slides 形式」）。

## 正本と Claude の Slides 形式

| | 正本（普通の HTML） | Claude の Slides 形式 |
|---|---|---|
| フォルダ | `deck.json`・`deck.css`・`slides/<id>.html`・写真など | 同じ |
| `deck.json` | `title`・`created`・`cover`・`order`・`sections`・`faces`・`designSystems` | 先頭に `v`・`createdOnFiles`・`lists`・`format` が付く |
| 写真などのパス | デッキのフォルダからの相対（`photos/a.jpg`） | `project/photos/a.jpg` |
| 小さなアイコン | 線の SVG（下の表） | 同じ（`x-icon` は使わない） |
| 土台の CSS | 自分で置く（`render-deck.mjs` が足す） | Slides が裏で用意する |
| 変え方 | — | `node scripts/to-claude-slides.mjs <正本> <出力>` |

見本（`samples/*/source/`）は正本の形。`to-claude-slides.mjs` で変えると、Slides 形式のときと同じ `deck.json`・スライドに戻ることを確かめてある。

## いちばん早い道：見本と同じ形のフォルダを作って、スクリプトで書き出す

見本デッキ（`samples/<名前>/source/`）と同じ形のフォルダを作り、`scripts/render-deck.mjs` で書き出す。土台の CSS・書体の読み込み・`project/` のパス・`x-icon` の置き換えを、スクリプトが行う。

```text
my-deck/
  deck.json        … スライドの順番と書体（見本の deck.json を写し、title・created・order・faces を直す）
  deck.css         … 選んだシステムの slides.md の「deck.css」をそのまま
  slides/<id>.html … 1枚ずつ。<section id="<id>"> … </section> だけを書く
  photos/…         … 写真があれば。スライドからは "photos/…" で指す
```

```bash
node scripts/render-deck.mjs my-deck out/            # out/deck.html と out/01-<id>.png …
node scripts/render-deck.mjs my-deck out/ --html-only # PNG を作らず HTML だけ
```

- PNG には Node.js と Playwright（Chromium）が要る。無ければ `deck.html` だけを作る。
- `deck.html` はブラウザで開ける。印刷（PDF に保存）すると1枚1ページになる。
- 書き出したら、PNG を1枚ずつ目で見る。スクリプトは、大きさが 1920×1080 でない枚と、スライドの外に出た文字を知らせる。
- 見本デッキで動作を確かめた：見本9本を書き出して `preview.jpg`（Claude の Slides で描いたもの）と縮小画像で比べると、画素の差は平均 5/255 以下（らくがき図解は一覧の組み方が違うので除く）。
- スクリプトは、書き出しのあとに決まりを機械で確かめ、点数と `report.json` を出す（下の「書き出したあとに確かめること」）。

## 土台の CSS（Slides 形式が裏で用意しているもの）

スクリプトを使わずに1枚の HTML に書くときは、システムの CSS より**前に**これを置く。

```css
html, body { margin:0; padding:0; }
section { width:1920px; height:1080px; box-sizing:border-box; position:relative; overflow:hidden; }
@media print { @page { size:1920px 1080px; margin:0; } section { break-after:page; } }
```

`section` だけを `border-box` にする（余白を含めて 1920×1080）。**中の要素の `box-sizing` は変えない**（Slides と同じ `content-box`）。`* { box-sizing:border-box }` を足すと、`padding` のある箱の文字の幅が狭くなり、見本と違う位置で折り返す（データ図解スライドの注記が数字に重なる）。

これがないと、次のように崩れる（Codex で確かめた値）。

| システム | 土台なし | 土台あり |
|---|---|---|
| 構成図スライド（`section` が flex で上から積む） | 1904×838、パネル幅 約507、左端 104 | 1920×1080、パネル幅 512、左端 96 |
| データ図解スライド（中身がすべて `position:absolute`） | 1904×**0**（何も出ない） | 1920×1080 |

## 1枚の HTML の最小の形

```html
<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700;900&display=swap">
<style>
/* 1. 土台の CSS（上の節） */
/* 2. 選んだシステムの slides.md の「deck.css」をそのまま */
</style>
</head><body>
<section id="cover"> … slides.md の表紙のマークアップ … </section>
<section id="youshi"> … </section>
</body></html>
```

順番は「書体 → 土台の CSS → システムの CSS → スライド」。システムの CSS は `section` で始まるので、ほかのページの中に置いてもほかの要素に効かない。

## 書体の読み込み

`tokens.json` の `fonts` は空にしてある（読み込みの URL は見本の `deck.json` の `faces` にある）。普通の HTML では、次の `<link>` を `<head>` に置く。

| システム | 読み込む書体 |
|---|---|
| 構成図（kozu）・ピクトグラム（hyoshiki） | `https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700;900&display=swap` |
| 一言（yohaku） | `https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@200;300;400&display=swap` |
| データ図解（mitsuzu） | `https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@200;300;400;700;900&display=swap` |
| 和の伝統色（washoku） | 上の Noto Sans JP（200〜900）と `https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@300;400;600;700&display=swap` |
| らくがき図解（rakugaki） | `https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap` と、`design-systems/rakugaki/fonts/` の2つ（`@font-face` で読む。名前は `Excalifont`・`Kosefont JP`） |

PNG に書き出す前に、書体の読み込みを待つ（Playwright なら `await page.evaluate(() => document.fonts.ready)`）。待たないと、代わりの書体で文字の幅が変わり、折り返しがずれる。

## Slides 形式で書いたデッキを正本にするとき（読み替え）

| Slides 形式 | 正本（普通の HTML）では |
|---|---|
| `deck.json` の `format.shared: ["project/deck.css"]` | `deck.css` を `<style>` か `<link>` で読む。`deck.json` はブラウザは読まない（`render-deck.mjs` は順番と書体だけ読む） |
| `project/…` で始まるパス（写真など） | デッキのフォルダからの相対パスにする（`project/photos/a.jpg` → `photos/a.jpg`） |
| `var()` が使えないので hex を直書き | そのままでよい（`slides.md` の直書きの値を写す）。`var()` を使うなら、そのシステムの `tokens.css` を先に読む。部品の見本（`components/*/preview.html`）は `tokens.css` を読む前提で `var()` を使っている |
| `<x-icon name="…">` | 何も出ない。下の表の SVG に置き換える（`render-deck.mjs` は自動で置き換える） |
| 1つの箱に固定要素24個まで | Slides 形式の技術的な上限。普通の HTML にはない。ただし各 README の「ノード8つ・線10本まで」などの量の決まりは読みやすさのためなので、そのまま守る |

### `x-icon` の置き換え

構成図スライドの見本で使う6つだけ。正本のスライドには、この SVG を直接書く。線の太さ 2、`currentColor`、24×24 の枠で描く。大きさと色は、元の `x-icon` に付いていた `class="ico"` と `style` をそのまま `<svg>` に移す。

| 名前 | 置き換える SVG の中身（`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">` の中） |
|---|---|
| `Clock` | `<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>` |
| `Users` | `<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><circle cx="17" cy="9" r="2.8"/><path d="M17 14c2.7 0 4.5 2 4.5 5"/>` |
| `Star` | `<path d="M12 3l2.8 5.8 6.2.9-4.5 4.4 1.1 6.2L12 17.4 6.4 20.3l1.1-6.2L3 9.7l6.2-.9z"/>` |
| `Search` | `<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>` |
| `CheckCircle` | `<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16.5 9.5"/>` |
| `Check` | `<path d="M4.5 12.5l5 5L19.5 7"/>` |

これ以外の名前は使わない。絵が要るときは、そのシステムの `slides.md` にある線の絵（構成図スライドなら `pic`）を使う。

## 書き出したあとに確かめること

`render-deck.mjs` が機械で確かめ、項目ごとに「守れた枚の割合」を点数にして、`report.json` に書く。

| 項目 | 確かめ方 | `--strict` で止めるか |
|---|---|---|
| 大きさ | 全枚 1920×1080 | 止める |
| 文字24px以上 | 字の大きさ（SVG の中の文字は画面上の高さ） | 止める |
| スライドの中 | 文字がスライドの外に出ていない（`transform` で寄せ・引きする図の中は除く） | 止める |
| 書体 | `deck.json` の書体が読み込まれている | 止める |
| コントラスト | 文字の色と、描いた画面の文字の後ろの色。24px 以上の太字と 32px 以上は 3:1、ほかは 4.5:1 | 知らせるだけ |
| 重なりなし | 文字どうしの字面が重なっていない | 知らせるだけ |
| システムの色 | 使った色が、そのシステムの `tokens.json`・`slides.md`・`README.md` に出てくる色の中にある | 知らせるだけ |

機械で見られないもの（話の筋、1枚1メッセージ、図の選び方、出典の正しさ）は、PNG を1枚ずつ見て [`docs/チェックリスト.md`](../../docs/チェックリスト.md) で確かめる。エージェントごとの点数の測り方は [`eval/README.md`](../../eval/README.md)。

## 決まりが食い違ったとき

[README の「決まりが食い違ったとき」](README.md#決まりが食い違ったとき) の順に従う。
