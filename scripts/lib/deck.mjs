// デッキのフォルダ（正本：普通の HTML）を読む・書き替えるための共通の道具。
// 正本の形と Claude の Slides 形式との違いは design-systems/kiban/html.md の「正本と Claude の Slides 形式」。
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

// x-icon（Claude の Slides だけで出るアイコン）の代わりの線の SVG。24×24、線の太さ 2、currentColor
export const ICONS = {
  Clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  Users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><circle cx="17" cy="9" r="2.8"/><path d="M17 14c2.7 0 4.5 2 4.5 5"/>',
  Star: '<path d="M12 3l2.8 5.8 6.2.9-4.5 4.4 1.1 6.2L12 17.4 6.4 20.3l1.1-6.2L3 9.7l6.2-.9z"/>',
  Search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
  CheckCircle: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16.5 9.5"/>',
  Check: '<path d="M4.5 12.5l5 5L19.5 7"/>',
};

export function iconSvg(name, attrs = '') {
  const body = ICONS[name];
  if (!body) return null;
  return `<svg${attrs} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;
}

// <x-icon name="X" …></x-icon> を SVG に置き換える。知らない名前は残す
export function iconize(t) {
  return t.replace(/<x-icon\b([^>]*)><\/x-icon>/g, (m, attrs) => {
    const name = (attrs.match(/name="([^"]+)"/) || [])[1];
    const rest = attrs.replace(/\s*name="[^"]*"/, '');
    return iconSvg(name, rest) || m;
  });
}

// Slides 形式の "project/…" を、デッキのフォルダからの相対にする
export const unproject = (t) => t.replace(/(["'(])project\//g, '$1');

// 正本の相対パス（写真など）を、Slides 形式の "project/…" にする。外の URL・data:・#・../ と / で始まるものは変えない
export const toProject = (t) =>
  t.replace(/\b(src|href)="(?![a-z][a-z0-9+.-]*:|#|\/|\.\.\/|project\/)([^"]+)"/gi, '$1="project/$2"')
   .replace(/url\((["']?)(?![a-z][a-z0-9+.-]*:|#|\/|\.\.\/|project\/)([^)"']+)\1\)/gi, 'url($1project/$2$1)');

// Claude の Slides 形式だけが使う deck.json の項目
export const CLAUDE_ONLY_KEYS = ['v', 'createdOnFiles', 'lists', 'format'];

export function readDeck(src) {
  const deckPath = join(src, 'deck.json');
  const deck = existsSync(deckPath) ? JSON.parse(readFileSync(deckPath, 'utf8')) : {};
  const cssPath = ['deck.css', 'project/deck.css'].map((p) => join(src, p)).find(existsSync);
  if (!cssPath) throw new Error(`deck.css が見つからない: ${src}`);
  const css = readFileSync(cssPath, 'utf8');
  let order = Array.isArray(deck.order) ? deck.order : null;
  if (!order) order = readdirSync(join(src, 'slides')).filter((f) => f.endsWith('.html')).sort().map((f) => f.replace(/\.html$/, ''));
  const slides = order.map((id) => ({ id, html: readFileSync(join(src, 'slides', `${id}.html`), 'utf8') }));
  return { deck, css, slides };
}
