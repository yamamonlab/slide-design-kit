#!/usr/bin/env node
// 正本のデッキ（普通の HTML：deck.json・deck.css・slides/*.html・写真など）を、Claude の Slides 形式のフォルダにする。
// 使い方: node scripts/to-claude-slides.mjs <正本のフォルダ> <出力フォルダ>
// 出力のフォルダを、そのまま Claude の Slides のプロジェクトに上げる。
//
// 変えるのは次の3つだけ（design-systems/kiban/html.md「正本と Claude の Slides 形式」）:
//   1. deck.json の先頭に v・createdOnFiles・lists・format を足す（created があれば createdOnFiles.at に使う）
//   2. スライドと deck.css の中の相対パス（photos/a.jpg）を project/photos/a.jpg にする
//   3. ほかのファイル（写真など）はそのまま写す
import { mkdirSync, writeFileSync, cpSync, readdirSync, statSync, readFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { readDeck, toProject } from './lib/deck.mjs';

const [srcArg, outArg] = process.argv.slice(2);
if (!srcArg || !outArg) {
  console.error('使い方: node scripts/to-claude-slides.mjs <正本のフォルダ> <出力フォルダ>');
  process.exit(2);
}
const src = resolve(srcArg);
const out = resolve(outArg);
if (out === src) {
  console.error('出力は正本と別のフォルダにする');
  process.exit(2);
}
const { deck, css, slides } = readDeck(src);
void slides;

const { created, ...rest } = deck;
const claude = {
  v: 5,
  ...(created ? { createdOnFiles: { v: 1, at: created } } : {}),
  lists: 'css',
  format: { v: 1, shared: ['project/deck.css'] },
  ...rest,
};

mkdirSync(join(out, 'slides'), { recursive: true });
for (const name of readdirSync(src)) {
  if (['deck.json', 'deck.css', 'slides'].includes(name)) continue;
  cpSync(join(src, name), join(out, name), { recursive: statSync(join(src, name)).isDirectory() });
}
writeFileSync(join(out, 'deck.json'), JSON.stringify(claude) + '\n');
writeFileSync(join(out, 'deck.css'), toProject(css));
// 順番に入っていないスライドも写す（下書き・控えの枚）
for (const f of readdirSync(join(src, 'slides'))) {
  const p = join(src, 'slides', f);
  if (f.endsWith('.html')) writeFileSync(join(out, 'slides', f), toProject(readFileSync(p, 'utf8')));
  else cpSync(p, join(out, 'slides', f), { recursive: statSync(p).isDirectory() });
}
console.log(`Claude の Slides 形式: ${out}（${slides.length}枚）`);
