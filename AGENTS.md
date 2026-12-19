# AGENTS.md — このリポジトリでスライドを作る・直すエージェントへ

Claude・Codex・Gemini・Cursor など、どのエージェントもまずこのファイルを読む。人が読んでもよい。

## このリポジトリ

スライド用のデザインシステム（見た目の決まり）6つと共通の土台、その見本デッキ。決まりは日本語で書いてある。

| 場所 | 中身 |
|---|---|
| `design-systems/kiban/` | 共通の土台。どの見た目でも変えない決まり、システムの選び方（`routing.md`）、デッキの型（`types.md`）、**普通の HTML で作る形（`html.md`）** |
| `design-systems/<名前>/` | 見た目ごとの決まり。`README.md`（決まり）・`slides.md`（写して使う CSS とマークアップ）・`tokens.json`（値）・`components/`（部品の見本） |
| `samples/<名前>/source/` | 見本デッキの正本。`preview.jpg` がその見た目 |
| `scripts/` | 書き出しと採点（`render-deck.mjs`）、Claude の Slides 形式への変換（`to-claude-slides.mjs`）、検査 |
| `eval/` | エージェントごとの点数を測る課題と道具 |
| `collection/` | 作者の Claude 用のコレクション。まだ Claude の Slides 形式のまま。新しいデッキは `design-systems/` を使う |

## スライドを作るとき

1. **見た目を選ぶ。** `design-systems/kiban/routing.md` の問いを上から聞く。ユーザーが名指ししたらそれ。
2. **型を選ぶ。** 選んだシステムの `README.md` の「この見た目で作る資料の組み立て」から、目的と枚数に合う並びを使う。
3. **読む。** `design-systems/kiban/html.md` → 選んだシステムの `README.md` → `slides.md`。値が食い違ったら `kiban/README.md` の「決まりが食い違ったとき」の順（`slides.md` と見本が寸法・色の正）。見本デッキ（`samples/` の、そのシステムのもの）も読んでよい。
4. **正本の形で書く。** `deck.json`・`deck.css`・`slides/<id>.html`。`deck.css` は `slides.md` の「deck.css」をそのまま写す。スライドは `<section id="…">…</section>` だけを書き、`slides.md` のマークアップを写して中身を入れ替える。
   - 色は `slides.md` と `tokens.json` にある hex だけを直書きする（`var()` は使わない）。
   - 写真などのパスはデッキのフォルダからの相対。`project/` を付けない。
   - アイコンは `kiban/html.md` の線の SVG だけ。`x-icon` は使わない。
   - JavaScript は使わない。
5. **書き出して確かめる。** `node scripts/render-deck.mjs <デッキ> <出力> --system <名前>`。出た点数と「確かめること」をすべて直し、PNG を1枚ずつ見る。最後に `docs/チェックリスト.md`。
6. **Claude の Slides で使うなら**、`node scripts/to-claude-slides.mjs <デッキ> <出力>` で変える。

書き出しには Node.js 20 以上と Playwright（Chromium）が要る（`npm install`）。サンドボックスでブラウザが起動しないときは `--html-only` で HTML だけを作り、ユーザーに書き出しを頼む。

## 数字と出典

- 「数字を出さない」と頼まれたら、題材の数字（件数・金額・割合）を出さないという意味。ページ番号と手順の番号は、見本どおりに付ける。
- 「約」は丸めた値だけに付ける。ちょうどの値には付けない。

作った数字を本物として載せない。例は「例」、架空は「架空」と書く。自分で計算した値は出典の行に「当資料の計算」。出典は「出典：発行者「資料名」（発行年）」。ユーザーが渡していない資料名や数字を作らない。

## キットを直すとき

- 公開リポジトリ。実在の催しのデッキ、人の名前、連絡先、社内資料へのリンク、手元のパスを入れない。
- 直したら回す（`npm run check` でまとめて回る）:
  - `python3 scripts/build-tokens-css.py --check design-systems/* collection/*`（`tokens.json` を変えたら `--check` なしで作り直す）
  - `python3 scripts/build-readme-base.py --check design-systems/*`（`kiban/README.md` の「変えない決まり」や `types.md` を変えたら、各 README の写しを直す）
  - `python3 scripts/check-private.py`
  - `node scripts/check-samples.mjs`（見本が正本の形で、Slides 形式と往復でき、書き出しで外れがない）
- 見本を直したら `render-deck.mjs` で書き出して目で見る。`preview.jpg` を作り直すときは、全枚の一覧画像（4列）にする。
- 決まりを直したら、`eval/` で少なくとも1つのエージェント・1つのシステムを回し、`eval/results.md` に記録する。
- `design-system.json`・`manifest.json` は Claude のデザインシステムの目録のための情報。ファイルを足したらここにも足す。
- 変更は小さな Pull Request で。目的と、回した検査を書く（`.github/pull_request_template.md`）。
