@AGENTS.md

## Claude だけのこと

- Claude の Slides でデッキを作るときも、正本（普通の HTML）の形で書いてから `node scripts/to-claude-slides.mjs` で変える。Slides の中で直接書くときは `deck.css` を `project/deck.css` に置き、写真などのパスの先頭に `project/` を付ける（`design-systems/kiban/html.md`）。
