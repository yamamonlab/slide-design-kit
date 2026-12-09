#!/usr/bin/env python3
"""公開してはいけない中身が入っていないかを確かめる（Python 3 の標準ライブラリだけで動く）。

使い方: python3 scripts/check-private.py [フォルダかファイル ...]（省略時はリポジトリ全体）

見るもの（どれか1つでも見つかれば止まる）:
- メールアドレス、電話番号
- Claude の非公開アーティファクトへのリンク（claude.ai/artifact/…）と、アーティファクトの中だけで読める画像（/_blob/…）
- 非公開リポジトリの中の道（community-labs、yamamon-lab-vault など）と、手元の絶対パス（/Users/…、C:\\Users\\…）
- LICENSE のファイルは、著作者の表示があるので見ない。
- `.private-words.txt`（コミットしない）に1行1語で書いた語。実名・社名・実際の催しの名前など、
  公開の一覧に書くこと自体が漏れになる語はここに書く。

見つけたものは、架空の例に置き換えるか、「（非公開）」と書いて消す。
"""
import os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {'.git', 'node_modules'}
TEXT = {'.md', '.json', '.css', '.html', '.js', '.ts', '.txt', '.py', '.yml', '.yaml', '.svg'}
PATTERNS = [
    ('メールアドレス', re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')),
    ('電話番号', re.compile(r'(?<![\d.,])0\d{1,4}-\d{1,4}-\d{3,4}(?!\d)')),
    ('非公開アーティファクトへのリンク', re.compile(r'claude\.ai/artifact/[A-Za-z0-9]+')),
    ('アーティファクトの中だけの画像', re.compile(r'/_blob/[0-9a-f]{8,}')),
    ('非公開リポジトリの道', re.compile(r'community-labs|yamamon-lab-vault|ZG_PROJECT|COMMUNITY_LABS_ROOT')),
    ('手元の絶対パス', re.compile(r'/Users/[A-Za-z0-9_.-]+/|[A-Z]:\\Users\\')),
]
ALLOW = [re.compile(p) for p in (r'noreply@anthropic\.com', r'@dsCard', r'@media', r'@import', r'@font-face', r'@keyframes', r'@supports')]
SELF = Path(__file__).resolve()

def words():
    p = ROOT / '.private-words.txt'
    if not p.exists():
        return []
    return [w.strip() for w in p.read_text(encoding='utf-8').splitlines() if w.strip() and not w.startswith('#')]

def files(args):
    targets = [Path(a) for a in args] or [ROOT]
    for t in targets:
        if t.is_file():
            yield t
            continue
        for dp, dn, fn in os.walk(t):
            dn[:] = [d for d in dn if d not in SKIP_DIRS]
            for f in fn:
                p = Path(dp) / f
                if p.suffix.lower() in TEXT and not p.name.startswith('LICENSE') and p.name != '.private-words.txt' and p.resolve() != SELF:
                    yield p

def main():
    private = words()
    bad = 0
    for p in files(sys.argv[1:]):
        try:
            lines = p.read_text(encoding='utf-8').splitlines()
        except UnicodeDecodeError:
            continue
        for i, line in enumerate(lines, 1):
            for name, rx in PATTERNS:
                for m in rx.finditer(line):
                    if any(a.search(m.group(0)) or a.search(line[max(0, m.start() - 1):m.end() + 12]) for a in ALLOW):
                        continue
                    print(f'{p.relative_to(ROOT) if p.is_relative_to(ROOT) else p}:{i}: {name}: {m.group(0)[:60]}')
                    bad += 1
            for w in private:
                if w in line:
                    print(f'{p.relative_to(ROOT) if p.is_relative_to(ROOT) else p}:{i}: 非公開の語（.private-words.txt の {private.index(w) + 1} 行目）')
                    bad += 1
    if bad:
        print(f'\n{bad} か所。架空の例に置き換えるか、消してから公開してください。')
        sys.exit(1)
    print('非公開の中身は見つかりませんでした。')

if __name__ == '__main__':
    main()
