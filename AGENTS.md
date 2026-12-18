# slide-design-kit

このファイルだけで、このリポジトリでの作業の入口が分かる。別の場所にある契約は前提にしない。

## 責務

公開するのは型だけです。決まり（README）、色と文字の値（`tokens.json` / `tokens.css`）、部品の見本、架空の題材で作った見本です。

- `design-systems/kiban/` は、どの見た目でも変えない土台です。ほかの見た目はこれに従います。
- `design-systems/` の個別の見た目と `collection/` は、それぞれの決まり・トークン・部品を公開できる形で保ちます。
- `samples/` の名前・会社・日程・会場・数字は架空か「例」にします。
- 実際の催しのデッキ、参加者や登壇者の名前、連絡先、社内資料へのリンクは入れません。
- 他人の作品を参考にした部分は `CREDITS.md` に出典と利用条件を書きます。
- `tokens.json` を変えたら、同じフォルダの `tokens.css` を `scripts/build-tokens-css.py` で作り直します。
- `design-systems/kiban` の「変えない決まり」や `kiban/types.md` を変えたら、`scripts/build-readme-base.py` で各見た目の README を揃え直すか、ずれた節を書き直します。生成節（`<!-- base-types -->`）は手で直しません。

## 検証コマンド

リポジトリのルートで、次の3つを実行し、すべて成功させてから Pull Request を出します。Python 3 の標準ライブラリだけで動きます。同じコマンドを GitHub Actions（`.github/workflows/ci.yml`）が `push` と `pull_request` で実行します。

```bash
python3 scripts/check-private.py
python3 scripts/build-tokens-css.py --check design-systems/* collection/*
python3 scripts/build-readme-base.py --check design-systems/*
```

実名や催しの名前など、公開の一覧に書くこと自体が漏れになる語は、コミットしない `.private-words.txt` に1行1語で書きます。手元で `check-private.py` を回すときは、そのファイルを置いて探します。CI にはこのファイルが無いので、パターン検査（メール、電話、非公開のリンク、手元のパス）だけを見ます。

## Issue と Pull Request のクローズ

目的と確認内容を記した小さな Pull Request で変更を提案します。Issue は、受入条件を満たし、上の検証を現在の先端と比較先で記録してから閉じます。検査が未了のまま閉じません。

- Pull Request には、検証した先端・比較先、実施した項目、残った項目を書きます。
- 実行済みの検査が失敗したら直して、同じ先端でやり直します。待機中や原因不明のときは判断を保留します。
- GitHub の公式記録で、課金・利用上限のため全ステップが未実行と確認できた検査だけ、信頼済みの Docker 環境で代替できます。代替した範囲と残った項目を記録します。ファイル一覧の検査だけでは、見本の中身や出典の確認は終わりません。
- マージと公開の判断は、このリポジトリの担当者が行います。
