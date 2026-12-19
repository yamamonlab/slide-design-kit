# 普通の HTML で作る（Claude の Slides 以外）

このキットの `slides.md` と見本デッキは、Claude の Slides 形式で書いている。Slides 形式は、スライドの大きさや共有の CSS を裏で用意してくれる。ほかのエージェント（Codex など）や、普通のブラウザで作るときは、その分をこのページのとおりに自分で用意する。用意すれば、`slides.md` の CSS とマークアップをそのまま写して、見本と同じ見た目になる。

## いちばん早い道：見本と同じ形のフォルダを作って、スクリプトで書き出す

見本デッキ（`samples/<名前>/source/`）と同じ形のフォルダを作り、`scripts/render-deck.mjs` で書き出す。土台の CSS・書体の読み込み・`project/` のパス・`x-icon` の置き換えを、スクリプトが行う。

```text
my-deck/
  deck.json        … スライドの順番と書体（見本の deck.json を写し、title・order・faces を直す）
  deck.css         … 選んだシステムの slides.md の「deck.css」をそのまま
  slides/<id>.html … 1枚ずつ。<section id="<id>"> … </section> だけを書く
  photos/…         … 写真があれば。スライドからは "project/photos/…" で指す
```

```bash
node scripts/render-deck.mjs my-deck out/            # out/deck.html と out/01-<id>.png …
node scripts/render-deck.mjs my-deck out/ --html-only # PNG を作らず HTML だけ
```

- PNG には Node.js と Playwright（Chromium）が要る。無ければ `deck.html` だけを作る。
- `deck.html` はブラウザで開ける。印刷（PDF に保存）すると1枚1ページになる。
- 書き出したら、PNG を1枚ずつ目で見る。スクリプトは、大きさが 1920×1080 でない枚と、スライドの外に出た文字を知らせる。
- 見本デッキで動作を確かめた：`node scripts/render-deck.mjs samples/osusume/source /tmp/osusume` で、`preview.jpg` と同じ見た目になる。

## 土台の CSS（Slides 形式が裏で用意しているもの）

スクリプトを使わずに1枚の HTML に書くときは、システムの CSS より**前に**これを置く。

```css
html, body { margin:0; padding:0; }
section { width:1920px; height:1080px; box-sizing:border-box; position:relative; overflow:hidden; }
section * { box-sizing:border-box; }
@media print { @page { size:1920px 1080px; margin:0; } section { break-after:page; } }
```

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

## Slides 形式だけのものと、普通の HTML での読み替え

| Slides 形式 | 普通の HTML では |
|---|---|
| `deck.json` の `format.shared: ["project/deck.css"]` | `deck.css` を `<style>` か `<link>` で読む。`deck.json` はブラウザは読まない（`render-deck.mjs` は順番と書体だけ読む） |
| `project/…` で始まるパス（写真など） | デッキのフォルダからの相対パスにする（`project/photos/a.jpg` → `photos/a.jpg`） |
| `var()` が使えないので hex を直書き | そのままでよい（`slides.md` の直書きの値を写す）。`var()` を使うなら、そのシステムの `tokens.css` を先に読む。部品の見本（`components/*/preview.html`）は `tokens.css` を読む前提で `var()` を使っている |
| `<x-icon name="…">` | 何も出ない。下の表の SVG に置き換える（`render-deck.mjs` は自動で置き換える） |
| 1つの箱に固定要素24個まで | Slides 形式の技術的な上限。普通の HTML にはない。ただし各 README の「ノード8つ・線10本まで」などの量の決まりは読みやすさのためなので、そのまま守る |

### `x-icon` の置き換え

見本で使っている6つだけ。線の太さ 2、`currentColor`、24×24 の枠で描く。大きさと色は、元の `x-icon` に付いていた `class="ico"` と `style` をそのまま `<svg>` に移す。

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

- PNG が全枚 1920×1080。
- いちばん小さい文字が 24px 以上（ブラウザの開発者ツールか、`getComputedStyle(el).fontSize` で）。
- 文字切れ・重なり・スライドの外に出た文字がない（PNG を1枚ずつ見る）。
- 書体が読み込まれている（「ゴシック」の代わりの書体になっていない）。
- そのあと [`docs/チェックリスト.md`](../../docs/チェックリスト.md) を通す。

## 決まりが食い違ったとき

[README の「決まりが食い違ったとき」](README.md#決まりが食い違ったとき) の順に従う。
