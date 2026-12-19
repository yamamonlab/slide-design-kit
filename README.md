# slide-design-kit

スライドのデザインシステム7つと、それぞれを使って作った見本のスライド9本、作者が使ってきた見た目7つのコレクションです。AI（Claude）にスライドを作ってもらうときの「見た目の決まり」として使えます。AI を使わない人も、PowerPoint や Googleスライドで色と組み方を真似できます。

Biz-Terrace.ai の勉強会で配るために公開しています。

デザインシステムの名前は 2026-11-28 に日本語の名前へ変えました（旧称：Kozu・余白・密図・標識・和色・Kiban）。フォルダ名と URL は変わりません。

## 入っているもの

### 見本のスライド

| 見本 | デザインシステム | 向いている資料 |
|---|---|---|
| [備品の貸し出しを、予約表に移す](samples/kashidashi/)<br>![](samples/kashidashi/preview.jpg) | [構成図スライド](design-systems/kozu/) | 今の流れとこれからの流れを構成図で見比べる提案（架空の会社の例） |
| [おすすめ欄は、どう決まるか](samples/osusume/)<br>![](samples/osusume/preview.jpg) | [構成図スライド](design-systems/kozu/) | 構成図・流れ・画面や会話のイメージが主役の解説 |
| [空き家は、900万戸。](samples/akiya/)<br>![](samples/akiya/preview.jpg) | [一言スライド](design-systems/yohaku/) | 大きな1文・1つの数字・写真で見せる短い発表（登壇LT） |
| [電気は、何でつくられているか](samples/denki/)<br>![](samples/denki/preview.jpg) | [データ図解スライド](design-systems/mitsuzu/) | たくさんの数字の関係を1枚で見せる分析・報告 |
| [地震だ、と思ったら](samples/jishin/)<br>![](samples/jishin/preview.jpg) | [ピクトグラムスライド](design-systems/hyoshiki/) | 行動・手順・注意を記号で伝える資料 |
| [パソコンを持ち出すとき](samples/mochidashi/)<br>![](samples/mochidashi/preview.jpg) | [ピクトグラムスライド](design-systems/hyoshiki/) | 社内の手順（架空の会社の例） |
| [冬の二十四節気](samples/sekki/)<br>![](samples/sekki/preview.jpg) | [和の伝統色スライド](design-systems/washoku/) | 暦・季節の解説 |
| [冬のうつわ市](samples/utsuwa/)<br>![](samples/utsuwa/preview.jpg) | [和の伝統色スライド](design-systems/washoku/) | 催しの案内・品書き（架空の窯の例） |
| [注文が集まると、なぜ止まるのか](samples/konzatsu/)<br>![](samples/konzatsu/preview.jpg) | [らくがき図解スライド](design-systems/rakugaki/) | 仕組みを手描きの図と棒人間で順に見せる解説。本物のロゴや写真を、手描きの箱に少しだけ置ける（架空の通販の例） |

### デザインシステム

| フォルダ | 役割 |
|---|---|
| [`design-systems/kiban/`](design-systems/kiban/) | **スライド共通の土台**。どの見た目でも変えない決まり（読みやすさ・文章・1枚の骨格・デッキの型）と、システムの選び方。ほかの6つはこれに従う |
| [`design-systems/kozu/`](design-systems/kozu/) ほか6つ | 個別の見た目。それぞれ `README.md`（決まり）・`tokens.json` と `tokens.css`（色・文字・余白の値）・`components/`（部品の見本）・`slides.md`（スライドの書き方の見本）を持つ |

### コレクション（`collection/`）

作者が Claude で作り、勉強会や催しで使ってきた見た目です。見本の文言・名前・数字はすべて架空か「例」で、実際の催しのデッキは入れていません。使い方は上の7つと同じです（URL の `design-systems/kozu` を `collection/<フォルダ名>` に置き換える）。

| フォルダ | 名前 | 向いている資料 |
|---|---|---|
| [`collection/brand/`](collection/brand/) | Biz-Terrace ブランド | Biz-Terrace.ai の色・書体・言葉と、キャラクター5体「ヒョイと仲間たち」（SVG つき） |
| [`collection/nijimi/`](collection/nijimi/) | Biz-Terrace コミュニティスライド | コミュニティの会の投影（にじみ面・手描きの線・キャラクター） |
| [`collection/zukai/`](collection/zukai/) | Biz-Terrace 図解スライド | 1枚＝1つの図解で語る勉強会 |
| [`collection/sumishu/`](collection/sumishu/) | 墨と朱の図解スライド | 図で語る勉強会・説明 |
| [`collection/shorttalk/`](collection/shorttalk/) | AI活用ショートトーク登壇スライド | 5〜7分で自分の AI の使い方を話す登壇 |
| [`collection/gyosei/`](collection/gyosei/) | 行政デザインスライド | 提案書・報告書など、正式に社外へ出す資料（デジタル庁デザインシステムの考え方。公式のテンプレートではありません） |
| [`collection/kasumi/`](collection/kasumi/) | 霞ヶ関スライド | 官公庁に出す1〜2枚の概要資料（ポンチ絵） |

## 3分で始める

ダウンロードは要りません。このページを見ながら進めます。

1. [見本](#見本のスライド)を見て、作りたい資料に近いものを1つ選ぶ。
2. **Claude を使うとき**：Claude の新しいチャットに、次の形で送る。`kozu` は選んだデザインシステムのフォルダ名に置き換える（`yohaku`・`mitsuzu`・`hyoshiki`・`washoku`・`rakugaki`）。

   ```text
   次のデザインシステムを読んで、その決まりどおりに、下の素材から日本語のスライドを5枚作ってください。
   https://raw.githubusercontent.com/yamamonlab/slide-design-kit/main/design-systems/kozu/README.md
   https://raw.githubusercontent.com/yamamonlab/slide-design-kit/main/design-systems/kozu/slides.md

   【素材】
   〈ここに材料を貼る〉
   ```

3. **PowerPoint・Googleスライドで作るとき**：選んだデザインシステムのフォルダの `tokens.css` をこのページで開き、色と文字の大きさを写す。
4. **Codex など、ほかのコーディングエージェントで作るとき**：このリポジトリを手元に置き、次の形で頼む。HTML と PNG ができる。

   ```text
   AGENTS.md を読み、構成図スライド（design-systems/kozu）の決まりどおりに、下の素材から日本語のスライドを5枚作ってください。
   AGENTS.md の手順どおり、正本の形（deck.json・deck.css・slides/*.html）で書き、
   node scripts/render-deck.mjs で PNG に書き出して、点数と PNG を見て直してください。

   【素材】
   〈ここに材料を貼る〉
   ```

詳しい手順は [`docs/はじめての人へ.md`](docs/はじめての人へ.md) にあります。

| 読むもの | 中身 |
|---|---|
| [はじめての人へ](docs/はじめての人へ.md) | デザインシステムを選んでから1枚目のスライドまでの手順（Claude を使う道／使わない道） |
| [依頼文の例](docs/依頼文の例.md) | 資料の型ごとの、コピーして使える依頼文 |
| [チェックリスト](docs/チェックリスト.md) | できあがったスライドを確かめる項目 |

## ライセンス

- このリポジトリの文章・デザインシステム・見本のスライド・スクリプトは [MIT ライセンス](LICENSE) です。
- 写真・統計・参照した資料には、それぞれの利用条件があります。再配布するときは [CREDITS.md](CREDITS.md) を確かめてください。
- 書体（Noto Sans JP / Noto Serif JP）は同梱していません。Google Fonts から読み込みます。

## 開発者向け

- **エージェント向けの入口は [`AGENTS.md`](AGENTS.md)**（Claude・Codex・Gemini など共通。`CLAUDE.md` はそれを読み込む）。
- デッキの正本は普通の HTML（`deck.json`・`deck.css`・`slides/*.html`）。形と、Claude の Slides 形式との違いは [`design-systems/kiban/html.md`](design-systems/kiban/html.md)。
- `scripts/render-deck.mjs`：正本のデッキを、普通のブラウザで開ける1つの HTML と 1920×1080 の PNG にし、決まり（大きさ・24px 以上・スライドの中・コントラスト・文字の重なり・システムの色・書体）を機械で確かめて点数と `report.json` を出す（Node.js と Playwright。`npm install`）。`node scripts/render-deck.mjs samples/osusume/source /tmp/osusume` で試せる。
- `scripts/to-claude-slides.mjs`：正本を Claude の Slides 形式に変える（`deck.json` の `format` などを足し、パスに `project/` を付ける）。
- `scripts/check-samples.mjs`：見本がすべて正本の形で、Slides 形式と往復でき、書き出しで外れがないかを確かめる。`npm run check` で、下の検査とまとめて回る。GitHub Actions（`.github/workflows/check.yml`）でも Pull Request ごとに回る。
- [`eval/`](eval/README.md)：同じ課題をエージェントごとに作らせて点数を比べる（`bash eval/run.sh codex kozu`）。結果は [`eval/results.md`](eval/results.md)。
- `scripts/check-private.py`：公開してはいけない中身（メール・電話・非公開のリンク・手元のパス・`.private-words.txt` の語）を探す。見つかれば止まる。
- `scripts/build-tokens-css.py`：`tokens.json` から `tokens.css` を作る（Python 3 の標準ライブラリだけで動く）。`tokens.json` を変えたら作り直し、`python3 scripts/build-tokens-css.py --check design-systems/* collection/*` で全システムの一致を確かめる。
- `scripts/build-readme-base.py`：スライド共通の土台（`kiban`）の決まりを、6つの見た目の README に写す。「目的ごとの構成の型」は `kiban/types.md` と `scripts/readme-base.json` から作る。「どの見た目でも守る決まり」は見た目ごとに手で読み替えた節で、その見た目の見本（`slides.md`）とぶつかる決まりは写していない。どの版の土台（`kiban/README.md` の「変えない決まり」）から書いたかを記録している。`kiban` を直したら `python3 scripts/build-readme-base.py --check design-systems/*` を回し、ずれた README を作り直すか書き直す。作った節は各 README の「やらないこと」の直後に置く。`kiban/types.md` の項目のうち写さないものは、`readme-base.json` の `dropped` に理由を書く（知らない項目が増えると止まる）。区切りの重複・置き場所の違い・設定にない見た目のフォルダ・README のないフォルダ・フォルダのない設定・早見表に増えた型・設定で2か所に書いた型・型の節の書式外の行も、`--check` が止めて知らせる。

## 公開のしかた（型は公開、中身は非公開）

- このリポジトリに入れるのは**型**だけです：決まり（README）、色と文字の値（`tokens.json`）、部品の見本、キャラクターの絵、架空の題材で作った見本。
- 実際の催しのデッキ、参加者や登壇者の名前、日程・会場・連絡先、社内の資料へのリンクは入れません。作者の手元の非公開の場所で管理します。
- `python3 scripts/check-private.py` が、メールアドレス・電話番号・非公開のリンク・手元のパスを探して止めます。実名や催しの名前など、公開の一覧に書くこと自体が漏れになる語は、コミットしない `.private-words.txt` に1行1語で書くと、それも探します。Pull Request の前に回してください。

## 変更の提案と確認

目的と確認内容を記した小さな Pull Request で変更を提案してください。GitHubの公式記録で、課金・利用上限のため全ステップが未実行と確認できた検査だけ、信頼済みのDocker環境で代替できます。実行済みの失敗は修正し、待機中や原因不明なら判断を保留します。PRには検証した先端・比較先、実施項目、残項目を記録し、公開はこのリポジトリの担当者が判断します。
