#!/usr/bin/env node
// 正本のデッキ（deck.json・deck.css・slides/*.html）を、普通のブラウザで開ける1つの HTML と、1枚ずつの PNG にし、
// 決まりを機械で確かめて点数を出す。どのエージェント・人も、これで書き出して確かめる。決まりは design-systems/kiban/html.md。
//
// 使い方:
//   node scripts/render-deck.mjs <デッキのフォルダ> [出力フォルダ] [--html-only] [--strict] [--system <名前>]
//   例: node scripts/render-deck.mjs samples/osusume/source /tmp/osusume
//
// 出力:
//   <出力>/deck.html    … 全スライドを縦に並べた1つの HTML（ブラウザで開ける・印刷で PDF にできる）
//   <出力>/NN-<id>.png  … 1920×1080 の PNG
//   <出力>/report.json  … 確かめた結果と点数（scripts/eval が集める）
//
// --strict      … 必ず守る項目（大きさ・24px 未満の文字・スライドの外の文字・書体）に1つでも外れがあれば終了コード 1
// --system 名前 … 色がそのシステムの値の中かを確かめる（既定は deck.json の designSystems から読む）
// PNG と確かめには Playwright（Chromium）が要る。無ければ deck.html だけを作って止まる。
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';
import { readDeck, iconize, unproject } from './lib/deck.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const flag = (n) => args.includes(n);
const opt = (n) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : undefined; };
const htmlOnly = flag('--html-only');
const strict = flag('--strict');
const pos = args.filter((a, i) => !a.startsWith('--') && args[i - 1] !== '--system');
if (pos.length < 1) {
  console.error('使い方: node scripts/render-deck.mjs <デッキのフォルダ> [出力フォルダ] [--html-only] [--strict] [--system <名前>]');
  process.exit(2);
}
const src = resolve(pos[0]);
const out = resolve(pos[1] || join(src, '..', 'render'));

const { deck, css: rawCss, slides: rawSlides } = readDeck(src);
// 古い Slides 形式のデッキ（project/ のパス・x-icon）も読めるように直す
const css = unproject(rawCss);
const slides = rawSlides.map((s) => ({ id: s.id, html: iconize(unproject(s.html)) }));

const DEFAULT_FONT = 'https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700;900&display=swap';
const faces = Object.values(deck.faces || {});
const fonts = faces.map((f) => f.href).filter((h) => typeof h === 'string' && h.startsWith('https://'));
if (fonts.length === 0 && !faces.some((f) => f.src)) fonts.push(DEFAULT_FONT);
// 手元の書体ファイル（faces の src）は @font-face にする。パスはデッキのフォルダからの相対
const localFaces = faces
  .filter((f) => typeof f.src === 'string' && typeof f.family === 'string' && !/^[a-z]+:/i.test(f.src))
  .map((f) => `@font-face{font-family:'${f.family.replace(/'/g, '')}';src:url('${f.src.replace(/'/g, '')}');font-display:block;}`)
  .join('\n');
const families = faces.map((f) => f.family).filter(Boolean);
if (families.length === 0) families.push('Noto Sans JP');

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

// Claude の Slides が裏で用意している土台（kiban/html.md の「土台の CSS」と同じ）
const BASE = `html,body{margin:0;padding:0;}
body{background:#6B6B6B;}
section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden;margin:0 auto 40px;}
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
  console.error('playwright が無いので PNG と確かめは行わない（deck.html はできている）。');
  process.exit(0);
}

// ── 色の値：使ってよい色（システムの tokens.json と slides.md に出てくる hex）──
const hexes = (t) => new Set((t.match(/#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b/g) || []).map(normHex));
function normHex(h) {
  h = h.toLowerCase();
  return h.length === 4 ? '#' + [...h.slice(1)].map((c) => c + c).join('') : h;
}
const systemName = opt('--system') || (deck.designSystems || [])[0]?.namespace;
let allowed = null;
if (systemName) {
  const dir = ['design-systems', 'collection'].map((d) => join(ROOT, d, systemName)).find(existsSync);
  if (dir) {
    allowed = new Set(['#ffffff', '#000000']);
    for (const f of ['tokens.json', 'slides.md', 'README.md']) {
      if (existsSync(join(dir, f))) for (const h of hexes(readFileSync(join(dir, f), 'utf8'))) allowed.add(h);
    }
  }
}

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
const p = await ctx.newPage();
await p.goto('file://' + join(out, 'deck.html'));
await p.evaluate(() => document.fonts.ready);
await p.waitForTimeout(500);

const fontsOk = await p.evaluate((fams) => fams.map((f) => ({ family: f, loaded: document.fonts.check(`16px "${f}"`) && [...document.fonts].some((ff) => ff.family.replace(/"/g, '') === f && ff.status === 'loaded') })), families);

const report = { deck: deck.title || src, system: systemName || null, slides: [], fonts: fontsOk };
for (const [i, s] of slides.entries()) {
  const el = p.locator('section').nth(i);
  const box = await el.boundingBox();
  const name = `${String(i + 1).padStart(2, '0')}-${s.id}.png`;
  const shot = await el.screenshot({ path: join(out, name) });
  const r = await el.evaluate(async (sec, b64) => {
    const o = sec.getBoundingClientRect();
    // 画面の画素（背景の色を測る）
    const img = new Image();
    img.src = 'data:image/png;base64,' + b64;
    await img.decode();
    const cv = document.createElement('canvas');
    cv.width = img.width; cv.height = img.height;
    const g = cv.getContext('2d', { willReadFrequently: true });
    g.drawImage(img, 0, 0);
    const lum = (c) => {
      const f = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
      return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]);
    };
    const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
    const parse = (s) => (s.match(/[\d.]+/g) || []).map(Number);
    // 文字を直に持つ要素
    const texts = [];
    const walker = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
    const seen = new Set();
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (!n.textContent.trim()) continue;
      const e = n.parentElement;
      if (!e || seen.has(e)) continue;
      seen.add(e);
      const cs = getComputedStyle(e);
      if (cs.visibility === 'hidden' || cs.display === 'none' || Number(cs.opacity) === 0) continue;
      const range = document.createRange();
      range.selectNodeContents(e);
      const rects = [...range.getClientRects()].filter((q) => q.width > 0 && q.height > 0);
      if (!rects.length) continue;
      const rb = rects.reduce((a, q) => ({ l: Math.min(a.l, q.left), t: Math.min(a.t, q.top), r: Math.max(a.r, q.right), b: Math.max(a.b, q.bottom) }), { l: 1e9, t: 1e9, r: -1e9, b: -1e9 });
      // 字面の箱：行の箱は書体の上下の余白を含むので、各行の中心から文字の大きさの 0.9 倍だけを取る（重なりの判定に使う）
      const fsz = parseFloat(cs.fontSize);
      const glyph = rects.map((q) => { const m = (q.top + q.bottom) / 2, hh = Math.min(q.height, fsz * 0.9) / 2; return { l: q.left, r: q.right, t: m - hh, b: m + hh }; });
      // カメラ（transform で寄せ・引きする図）の中の文字は、スライドの端で切れるのが意図どおりなので、外に出たかを見ない
      let moved = false;
      for (let a = e; a && a !== sec; a = a.parentElement) if (getComputedStyle(a).transform !== 'none') { moved = true; break; }
      texts.push({ e, cs, rb, glyph, moved, text: e.textContent.trim().slice(0, 24) });
    }
    const small = [], outside = [], lowContrast = [], overlaps = [];
    for (const t of texts) {
      const size = parseFloat(t.cs.fontSize);
      // SVG の中の文字は viewBox で縮むので、画面上の高さで測る
      const svgText = t.e instanceof SVGElement;
      const px = svgText ? (t.rb.b - t.rb.t) / 1.2 : size;
      if (px < 23.5) small.push(`${t.text}（${Math.round(px)}px）`);
      if (!t.moved && (t.rb.l < o.left - 1 || t.rb.t < o.top - 1 || t.rb.r > o.right + 1 || t.rb.b > o.bottom + 1)) outside.push(t.text);
      // 背景：文字の箱の中で、文字の色から遠い画素のうち一番多い色
      const fg = parse(svgText ? t.cs.fill : t.cs.color);
      if (fg.length >= 3) {
        const x0 = Math.max(0, Math.floor(t.rb.l - o.left)), y0 = Math.max(0, Math.floor(t.rb.t - o.top));
        const x1 = Math.min(cv.width, Math.ceil(t.rb.r - o.left)), y1 = Math.min(cv.height, Math.ceil(t.rb.b - o.top));
        if (x1 > x0 && y1 > y0) {
          const d = g.getImageData(x0, y0, x1 - x0, y1 - y0).data;
          const count = new Map();
          for (let k = 0; k < d.length; k += 16) {
            const c = [d[k], d[k + 1], d[k + 2]];
            if (Math.abs(c[0] - fg[0]) + Math.abs(c[1] - fg[1]) + Math.abs(c[2] - fg[2]) < 60) continue;
            const key = c.map((v) => v >> 3).join(',');
            count.set(key, (count.get(key) || 0) + 1);
          }
          let best = null, bn = 0;
          for (const [k, v] of count) if (v > bn) { best = k; bn = v; }
          if (best) {
            const bg = best.split(',').map((v) => Number(v) * 8 + 4);
            const cr = ratio(fg, bg);
            const bold = Number(t.cs.fontWeight) >= 700;
            const need = (px >= 24 && bold) || px >= 32 ? 3 : 4.5;
            if (cr < need - 0.05) lowContrast.push(`${t.text}（${cr.toFixed(2)}:1、要 ${need}:1）`);
          }
        }
      }
    }
    // 文字どうしの重なり（同じ要素の親子は除く）
    for (let a = 0; a < texts.length; a++) {
      for (let b = a + 1; b < texts.length; b++) {
        const A = texts[a], B = texts[b];
        if (A.e.contains(B.e) || B.e.contains(A.e)) continue;
        let hit = false;
        for (const x of A.glyph) for (const y of B.glyph) {
          const w = Math.min(x.r, y.r) - Math.max(x.l, y.l);
          const h = Math.min(x.b, y.b) - Math.max(x.t, y.t);
          if (w > 4 && h > 4) hit = true;
        }
        if (hit) overlaps.push(`「${A.text}」と「${B.text}」`);
      }
    }
    // 使っている色（CSS の値として出てくる色）
    const used = new Set();
    for (const e of sec.querySelectorAll('*')) {
      const cs = getComputedStyle(e);
      for (const prop of ['color', 'backgroundColor', 'borderTopColor', 'borderBottomColor', 'borderLeftColor', 'borderRightColor', 'fill', 'stroke']) {
        const v = cs[prop];
        if (!v || v === 'none' || /rgba\([^)]*,\s*0\)/.test(v) || v === 'transparent') continue;
        if (prop.startsWith('border') && parseFloat(cs[prop.replace('Color', 'Width')]) === 0) continue;
        const c = parse(v);
        if (c.length >= 3) used.add('#' + c.slice(0, 3).map((x) => Math.round(x).toString(16).padStart(2, '0')).join(''));
      }
    }
    const textCount = texts.length;
    return { small, outside, lowContrast, overlaps, used: [...used], textCount };
  }, shot.toString('base64'));
  const size = box ? `${Math.round(box.width)}×${Math.round(box.height)}` : 'なし';
  const offPalette = allowed ? r.used.filter((c) => !allowed.has(c)) : [];
  report.slides.push({ id: s.id, png: name, size, sizeOk: size === '1920×1080', ...r, offPalette, used: undefined });
}
await browser.close();

// ── 点数：項目ごとに、守れた枚の割合 ──
const n = report.slides.length || 1;
const share = (f) => Math.round((report.slides.filter(f).length / n) * 100);
report.score = {
  大きさ: share((s) => s.sizeOk),
  文字24px以上: share((s) => s.small.length === 0),
  スライドの中: share((s) => s.outside.length === 0),
  コントラスト: share((s) => s.lowContrast.length === 0),
  重なりなし: share((s) => s.overlaps.length === 0),
  システムの色: allowed ? share((s) => s.offPalette.length === 0) : null,
  書体: report.fonts.every((f) => f.loaded) ? 100 : 0,
};
const vals = Object.values(report.score).filter((v) => v !== null);
report.score.合計 = Math.round(vals.reduce((a, b) => a + b, 0) / vals.length);
writeFileSync(join(out, 'report.json'), JSON.stringify(report, null, 2) + '\n');

console.log(`PNG: ${slides.length}枚 → ${out}`);
console.log('点数（守れた枚の割合 %）: ' + Object.entries(report.score).map(([k, v]) => `${k} ${v ?? '—'}`).join('・'));
const lines = [];
for (const s of report.slides) {
  if (!s.sizeOk) lines.push(`${s.id}: 大きさが ${s.size}`);
  if (s.small.length) lines.push(`${s.id}: 24px 未満の文字 ${s.small.slice(0, 4).join(' ')}`);
  if (s.outside.length) lines.push(`${s.id}: スライドの外に出た文字 ${s.outside.slice(0, 4).map((t) => `「${t}」`).join(' ')}`);
  if (s.lowContrast.length) lines.push(`${s.id}: コントラスト不足 ${s.lowContrast.slice(0, 4).join(' ')}`);
  if (s.overlaps.length) lines.push(`${s.id}: 文字の重なり ${s.overlaps.slice(0, 3).join(' ')}`);
  if (s.offPalette.length) lines.push(`${s.id}: システムにない色 ${s.offPalette.slice(0, 6).join(' ')}`);
}
for (const f of report.fonts) if (!f.loaded) lines.push(`書体が読み込まれていない: ${f.family}`);
if (lines.length) {
  console.log('確かめること:');
  for (const m of lines) console.log(`- ${m}`);
}
if (strict) {
  const hard = report.slides.some((s) => !s.sizeOk || s.small.length || s.outside.length) || report.fonts.some((f) => !f.loaded);
  if (hard) {
    console.error('--strict: 必ず守る項目に外れがある');
    process.exit(1);
  }
}
