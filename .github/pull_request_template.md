## 目的

<!-- 何を変えるか、なぜか -->

## 公開してよいかの確認

- [ ] `python3 scripts/check-private.py` が通った（`.private-words.txt` を手元に置いて回した）
- [ ] 見本の名前・会社・日程・会場・数字は架空か「例」になっている
- [ ] 実際の催しのデッキ、参加者や登壇者の名前、連絡先、社内資料へのリンクを入れていない
- [ ] 他人の作品を参考にした部分は、CREDITS.md に出典と利用条件を書いた

## 確かめたこと

- [ ] `python3 scripts/build-tokens-css.py --check design-systems/* collection/*`
- [ ] `python3 scripts/build-readme-base.py --check design-systems/*`
