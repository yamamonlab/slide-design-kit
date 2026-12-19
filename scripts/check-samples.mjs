#!/usr/bin/env node
// 見本（samples/*/source と、らくがき図解の図の見本）がすべて
//   1. 正本の形（Claude の Slides だけの書き方を含まない）で、
//   2. Claude の Slides 形式に変えて戻すと同じになり、
//   3. 書き出すと必ず守る項目（大きさ・24px 以上・スライドの中・書体）を守る
// ことを確かめる。GitHub Actions と手元で使う。使い方: node scripts/check-samples.mjs [--no-render]
import { readdirSync, readFileSync, existsSync, mkdtempSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { tmpdir } from 'node:os';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { CLAUDE_ONLY_KEYS, readDeck } from './lib/deck.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const noRender = process.argv.includes('--no-render');
const decks = readdirSync(join(ROOT, 'samples')).map((n) => join(ROOT, 'samples', n, 'source')).filter(existsSync);
decks.push(join(ROOT, 'design-systems/rakugaki/figures/source'));

const errors = [];
const tmp = mkdtempSync(join(tmpdir(), 'sdk-check-'));
for (const src of decks) {
  const name = src.slice(ROOT.length + 1);
  const deck = JSON.parse(readFileSync(join(src, 'deck.json'), 'utf8'));
  for (const k of CLAUDE_ONLY_KEYS) if (k in deck) errors.push(`${name}/deck.json: Claude の Slides だけの項目 "${k}" がある（正本には書かない。to-claude-slides.mjs が足す）`);
  const { css, slides } = readDeck(src);
  for (const s of slides) {
    if (/<x-icon\b/.test(s.html)) errors.push(`${name}/slides/${s.id}.html: x-icon がある（kiban/html.md の SVG にする）`);
    if (/["'(]project\//.test(s.html)) errors.push(`${name}/slides/${s.id}.html: project/ で始まるパスがある（デッキのフォルダからの相対にする）`);
  }
  if (/["'(]project\//.test(css)) errors.push(`${name}/deck.css: project/ で始まるパスがある`);
  // 往復：Slides 形式に変えて、project/ を外すと元に戻る
  const out = join(tmp, name.replace(/\//g, '_'));
  execFileSync('node', [join(ROOT, 'scripts/to-claude-slides.mjs'), src, out], { stdio: 'pipe' });
  const back = JSON.parse(readFileSync(join(out, 'deck.json'), 'utf8'));
  if (back.format?.shared?.[0] !== 'project/deck.css') errors.push(`${name}: Slides 形式の deck.json に format がない`);
  for (const s of slides) {
    const conv = readFileSync(join(out, 'slides', `${s.id}.html`), 'utf8').replace(/(["'(])project\//g, '$1');
    if (conv !== s.html) errors.push(`${name}/slides/${s.id}.html: Slides 形式に変えて戻すと同じにならない`);
  }
  if (!noRender) {
    try {
      const log = execFileSync('node', [join(ROOT, 'scripts/render-deck.mjs'), src, join(out, '_render'), '--strict'], { encoding: 'utf8', stdio: 'pipe' });
      const line = log.split('\n').find((l) => l.startsWith('点数'));
      console.log(`${name}: ${line || '書き出した'}`);
    } catch (e) {
      errors.push(`${name}: 書き出しで必ず守る項目に外れ\n${e.stdout || ''}${e.stderr || ''}`);
    }
  } else {
    console.log(`${name}: 正本の形と往復を確かめた`);
  }
}
if (errors.length) {
  console.error('\n見本の検査に外れ:');
  for (const e of errors) console.error('- ' + e);
  process.exit(1);
}
console.log(`\n見本 ${decks.length} 本: すべて通った`);
