#!/usr/bin/env node
// Slides 形式のデッキ（deck.json・deck.css・slides/*.html）を、普通のブラウザで開ける1つの HTML と、1枚ずつの PNG にする。
// Claude 以外のエージェント・人が、このキットの見本と同じ見た目で書き出すための道具。
//
// 使い方:
//   node scripts/render-deck.mjs <デッキのフォルダ> [出力フォルダ] [--html-only]
//   例: node scripts/render-deck.mjs samples/osusume/source /tmp/osusume
//
// 出力:
//   <出力>/deck.html   … 全スライドを縦に並べた1つの HTML（ブラウザで開ける・印刷で PDF にできる）
//   <出力>/NN-<id>.png … 1920×1080 の PNG（--html-only のときは作らない）
//
// PNG には Playwright（Chromium）が要る。無ければ deck.html だけを作って止まる。
// 決まりは design-systems/kiban/html.md。
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const args = process.argv.slice(2);
const htmlOnly = args.includes('--html-only');
const pos = args.filter((a) => !a.startsWith('--'));
if (pos.length < 1) {
  console.error('使い方: node scripts/render-deck.mjs <デッキのフォルダ> [出力フォルダ] [--html-only]');
  process.exit(2);
}
const src = resolve(pos[0]);
const out = resolve(pos[1] || join(src, '..', 'render'));

const deckPath = join(src, 'deck.json');
const deck = existsSync(deckPath) ? JSON.parse(readFileSync(deckPath, 'utf8')) : {};
const cssPath = ['deck.css', 'project/deck.css'].map((p) => join(src, p)).find(existsSync);
if (!cssPath) {
  console.error(`deck.css が見つからない: ${src}`);
  process.exit(1);
}
const css = readFileSync(cssPath, 'utf8').replace(/(["'(])project\//g, '$1');

let order = Array.isArray(deck.order) ? deck.order : null;
if (!order) {
  const { readdirSync } = await import('node:fs');
  order = readdirSync(join(src, 'slides')).filter((f) => f.endsWith('.html')).sort().map((f) => f.replace(/\.html$/, ''));
}
// Slides 形式の "project/..." はデッキのフォルダの中を指す。普通のブラウザ向けに、デッキのフォルダからの相対に直す
const unproject = (t) => t.replace(/(["'(])project\//g, '$1');
// Slides 形式の x-icon は普通のブラウザでは何も出ない。見本で使う6つを、同じ大きさの線の SVG に置き換える（kiban/html.md の表と同じ）
const ICONS = {
  Clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  Users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><circle cx="17" cy="9" r="2.8"/><path d="M17 14c2.7 0 4.5 2 4.5 5"/>',
  Star: '<path d="M12 3l2.8 5.8 6.2.9-4.5 4.4 1.1 6.2L12 17.4 6.4 20.3l1.1-6.2L3 9.7l6.2-.9z"/>',
  Search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
  CheckCircle: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16.5 9.5"/>',
  Check: '<path d="M4.5 12.5l5 5L19.5 7"/>',
};
const iconize = (t) => t.replace(/<x-icon\b([^>]*)><\/x-icon>/g, (m, attrs) => {
  const name = (attrs.match(/name="([^"]+)"/) || [])[1];
  const body = ICONS[name];
  if (!body) return m;
  const rest = attrs.replace(/\s*name="[^"]*"/, '');
  return `<svg${rest} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;
});
const slides = order.map((id) => ({ id, html: iconize(unproject(readFileSync(join(src, 'slides', `${id}.html`), 'utf8'))) }));

const DEFAULT_FONT = 'https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700;900&display=swap';
const fonts = Object.values(deck.faces || {}).map((f) => f.href).filter((h) => typeof h === 'string' && h.startsWith('https://'));
if (fonts.length === 0) fonts.push(DEFAULT_FONT);
// 手元の書体ファイル（faces の src）は @font-face にする。パスはデッキのフォルダからの相対
const localFaces = Object.values(deck.faces || {})
  .filter((f) => typeof f.src === 'string' && typeof f.family === 'string' && !/^[a-z]+:/i.test(f.src))
  .map((f) => `@font-face{font-family:'${f.family.replace(/'/g, '')}';src:url('${f.src.replace(/'/g, '')}');font-display:block;}`)
  .join('\n');

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

// Slides 形式が暗黙に与えている土台（kiban/html.md の「土台の CSS」と同じ）
const BASE = `html,body{margin:0;padding:0;}
body{background:#6B6B6B;}
section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;margin:0 auto 40px;}
section *{box-sizing:border-box;}
@media print{@page{size:1920px 1080px;margin:0;}body{background:none;}section{margin:0;break-after:page;}}`;

const page = `<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<base href="${esc(pathToFileURL(src + '/').href)}">
<title>${esc(deck.title || 'deck')}</title>
${fonts.map((h) => `<link rel="stylesheet" href="${esc(h)}">`).join('\n')}
<style>
${BASE}
${localFaces}
</style>
<style>
${css}
</style>
</head><body>
${slides.map((s) => s.html).join('\n')}
</body></html>
`;
mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'deck.html'), page);
console.log(`deck.html: ${join(out, 'deck.html')}（${slides.length}枚）`);
if (htmlOnly) process.exit(0);

let chromium;
try {
  chromium = createRequire(import.meta.url)('playwright').chromium;
} catch {
  console.error('playwright が無いので PNG は作らない（deck.html はできている）。');
  process.exit(0);
}
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
const p = await ctx.newPage();
await p.goto('file://' + join(out, 'deck.html'));
await p.evaluate(() => document.fonts.ready);
await p.waitForTimeout(500);
const problems = [];
for (const [i, s] of slides.entries()) {
  const el = p.locator('section').nth(i);
  const box = await el.boundingBox();
  if (!box || Math.round(box.width) !== 1920 || Math.round(box.height) !== 1080) {
    problems.push(`${s.id}: 大きさが ${box ? `${box.width}×${box.height}` : 'なし'}`);
  }
  // スライドの外（1920×1080 の外）へ出た文字を探す
  const over = await el.evaluate((sec) => {
    const o = sec.getBoundingClientRect();
    const r = [];
    for (const n of sec.querySelectorAll('p,h1,h2,h3,li')) {
      const b = n.getBoundingClientRect();
      if (b.width === 0 || b.height === 0) continue;
      if (b.left < o.left - 1 || b.top < o.top - 1 || b.right > o.right + 1 || b.bottom > o.bottom + 1) {
        r.push((n.textContent || '').trim().slice(0, 20));
      }
    }
    return r.slice(0, 5);
  });
  if (over.length) problems.push(`${s.id}: スライドの外に出た文字 ${over.map((t) => `「${t}」`).join(' ')}`);
  const name = `${String(i + 1).padStart(2, '0')}-${s.id}.png`;
  await el.screenshot({ path: join(out, name) });
}
await browser.close();
console.log(`PNG: ${slides.length}枚 → ${out}`);
if (problems.length) {
  console.log('確かめること:');
  for (const m of problems) console.log(`- ${m}`);
}
