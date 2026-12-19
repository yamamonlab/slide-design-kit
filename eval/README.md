# エージェントごとの点数を測る

同じ課題を、Claude・Codex・Gemini などのエージェントに作らせ、同じ道具で書き出して点数を比べる。キットの決まりを直したら回し直し、点数が下がっていないかを見る。

## 回し方

```bash
npm install                       # Playwright（書き出しと採点に使う）
npx playwright install chromium   # 初めてのときだけ
bash eval/run.sh codex kozu       # Codex に構成図スライドの課題を作らせる
bash eval/run.sh claude mitsuzu   # Claude Code にデータ図解スライドの課題を作らせる
AGENT_CMD='my-agent --prompt-file "$PROMPT_FILE"' bash eval/run.sh custom yohaku
```

- 課題は `eval/tasks/<システム>.md`（6つ。素材はすべて架空）。依頼文の型は `eval/prompt.md`。どのエージェントにも同じ文を渡す。
- エージェントは `AGENTS.md` から読み始め、`eval/runs/<回>/deck/` に正本の形でデッキを書く。
- 書き出しと採点は、エージェントが終わったあとに `run.sh` が `scripts/render-deck.mjs` で行う（エージェントのサンドボックスでブラウザが動かなくても測れる）。
- 結果は `eval/runs/<回>/`（`render/*.png`・`report.json`・`agent.log`）と、全部の回を1行ずつ並べた `eval/runs/results.tsv`。`eval/runs/` はコミットしない。

## 点数

`report.json` の `score` は、項目ごとの「守れた枚の割合（%）」。項目は [`design-systems/kiban/html.md`](../design-systems/kiban/html.md) の「書き出したあとに確かめること」。`合計` はその平均。

機械の点数は「決まりを守れたか」の下限で、見た目の質の全部ではない。回すたびに、PNG を見て次の3つも書き留める。

| 見ること | 1〜5 |
|---|---|
| 見本と同じシステムに見えるか（並べて見分けがつかないか） | |
| 図の選び方・情報の量が見本の水準か | |
| 迷ったところ（エージェントの最後の報告）がキットの穴を指していないか | |

迷ったところは、キットを直す手がかりになる。直したら同じ課題で回し直す。

## 測るときの注意

- **エージェントの個人設定。** 手元の設定（グローバルの指示、スキル、MCP）があると、キットだけの力より高く出る。キットだけを測るなら、設定を外した利用者・環境で回し、`results.md` にどちらで測ったかを書く。
- **サンドボックスの中のブラウザ。** Codex の `workspace-write` のサンドボックスでは、macOS で Chromium が起動しない（`MachPortRendezvous` の権限エラー）。エージェントは `--html-only` に切り替え、自分の PNG を見ずに終わる。`run.sh` の採点は外で行うので点数は出るが、「PNG を見て直す」工程は測れていない。
- **1回ではばらつきが分からない。** 決まりを変えた前後を比べるときは、同じ課題を2〜3回回す。
- **機械で見ていないこと。** 左右の余白は見本でも図のラベルを余白に出すことがあるので、点数に入れていない。数字の丸め方（「約」）と、関係のない線が図を横切るかも、PNG を見て確かめる。

## 記録

回した結果は [`results.md`](results.md) に1行ずつ足す（コミットとエージェントの版、点数、見た目の3項目、気づいたこと）。
