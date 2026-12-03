#!/usr/bin/env python3
"""スライド共通の土台（kiban）の決まりを、各見た目の README に写す。

使い方:
    python3 scripts/build-readme-base.py design-systems/kozu
    python3 scripts/build-readme-base.py --check design-systems/*

README の中の2つの区切りを扱う。
- 「どの見た目でも守る決まり」（<!-- base-rules kiban=… --> から <!-- /base-rules --> まで）
  土台の「変えない決まり」を、その見た目の値に読み替えて手で書いた節。読み替えは機械にできないので、
  中身は作らず、どの版の土台から書いたか（土台の節の sha256 の先頭12字）だけを記録する。
  土台の節が変わると --check が知らせる。書き直したら、このスクリプトで記録を新しくする。
- 「目的ごとの構成の型」（<!-- base-types … --> から <!-- /base-types --> まで）
  kiban/types.md と scripts/readme-base.json から作る。手で直さない。

- --check は書かずに、作り直した結果と今の README が一致するかだけを確かめる。ずれたら 1 で終わる。
- 標準ライブラリだけで動く。
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIBAN = ROOT / "design-systems" / "kiban"
CONFIG = ROOT / "scripts" / "readme-base.json"
TYPES = ["分析・報告", "解説・勉強会", "進行・司会", "提案", "登壇LT"]
KEEP = ("構成", "主役", "使わない", "注意", "QR")
RULES = re.compile(r"<!-- base-rules kiban=([0-9a-f]{12}) -->\n.*?<!-- /base-rules -->", re.S)
TYPES_BLOCK = re.compile(r"<!-- base-types[^\n]*-->\n.*?<!-- /base-types -->", re.S)


def section(text: str, heading: str) -> str:
    """'## heading' から次の '## ' か '---' の直前まで（見出しを含まない）。"""
    m = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |^---|\Z)", text, re.S | re.M)
    if not m:
        sys.exit(f"kiban に節がない: {heading}")
    return m.group(1).strip("\n")


def rules_hash() -> str:
    text = (KIBAN / "README.md").read_text(encoding="utf-8")
    return hashlib.sha256(section(text, "変えない決まり").encode("utf-8")).hexdigest()[:12]


def purposes(types_md: str) -> dict:
    out = {}
    for row in section(types_md, "早見表").splitlines():
        cells = [c.strip() for c in row.strip("|").split("|")]
        if len(cells) >= 3 and cells[0].strip("*") in TYPES:
            out[cells[0].strip("*")] = (cells[1], cells[2])
    return out


def bullets(types_md: str, name: str) -> list:
    keep = []
    for line in section(types_md, name).splitlines():
        m = re.match(r"- \*\*(.+?)\*\*：", line)
        if m and m.group(1) in KEEP:
            keep.append(line)
    return keep


def type_block(types_md: str, name: str, conf: dict) -> list:
    if name in conf["weak"]:
        return [f"### {name}", "", f"この見た目は向かない。{conf['weak'][name]}を使う。", ""]
    purpose, lead = purposes(types_md)[name]
    head = [f"### {name}", "", f"- **目的**：{purpose}（主役：{lead}）"]
    if name in conf["own"]:
        head.append(f"- **この見た目での並び**：{conf['own'][name]}。下の共通の型より、こちらを先に使う。")
    return head + bullets(types_md, name) + [""]


def build_types(system: str) -> str:
    conf = json.loads(CONFIG.read_text(encoding="utf-8"))["systems"][system]
    types_md = (KIBAN / "types.md").read_text(encoding="utf-8")
    digest = hashlib.sha256(types_md.encode("utf-8")).hexdigest()[:12]
    order = list(conf["own"]) + [t for t in TYPES if t not in conf["own"] and t not in conf["weak"]] + list(conf["weak"])
    lines = [
        f"<!-- base-types kiban/types.md={digest}：scripts/build-readme-base.py が作る。ここを手で直さない -->",
        "## 目的ごとの構成の型",
        "",
        "スライド共通の土台の「デッキの型」を写したもの。資料は目的から作る。最初に「何のための資料か」を決めて型を1つ選び、その型の構成と主役で組む。この見た目に合わせた並びがある型は、そちらを先に使う。",
        "",
        "迷ったら：数字を判断させる → 分析・報告。仕組みを分からせる → 解説・勉強会。動いてもらう → 進行・司会。決めてもらう → 提案。短く印象に残す → 登壇LT。",
        "",
    ]
    for name in order:
        lines += type_block(types_md, name, conf)
    return "\n".join(lines).rstrip("\n") + "\n<!-- /base-types -->"


def render(folder: Path, readme: str) -> str:
    if not RULES.search(readme):
        sys.exit(f"{folder}/README.md に <!-- base-rules kiban=… --> の区切りがない")
    out = RULES.sub(lambda m: m.group(0).replace(m.group(1), rules_hash(), 1), readme, count=1)
    block = build_types(folder.name)
    if TYPES_BLOCK.search(out):
        return TYPES_BLOCK.sub(lambda m: block, out, count=1)
    end = RULES.search(out).end()
    return out[:end] + "\n\n" + block + out[end:]


def problems(folder: Path) -> list:
    readme = (folder / "README.md").read_text(encoding="utf-8")
    found = []
    m = RULES.search(readme)
    if not m:
        return ["「どの見た目でも守る決まり」の区切りがない"]
    if m.group(1) != rules_hash():
        found.append(f"土台の「変えない決まり」が変わった（記録 {m.group(1)} → 今 {rules_hash()}）。読み替えて書き直し、このスクリプトで記録を新しくする")
    if render(folder, readme).split("<!-- /base-rules -->", 1)[1] != readme.split("<!-- /base-rules -->", 1)[1]:
        found.append("「目的ごとの構成の型」が kiban/types.md から作った結果と違う")
    return found


def main() -> None:
    args = sys.argv[1:]
    check = bool(args) and args[0] == "--check"
    systems = json.loads(CONFIG.read_text(encoding="utf-8"))["systems"]
    folders = [Path(a) for a in (args[1:] if check else args) if Path(a).name in systems]
    if not folders:
        sys.exit("使い方: python3 scripts/build-readme-base.py [--check] <デザインシステムのフォルダ>...")
    if check:
        bad = [(f, p) for f in folders for p in problems(f)]
        for f, p in bad:
            print(f"ずれ: {f / 'README.md'}：{p}")
        print(f"一致: {len(folders)} フォルダ" if not bad else f"ずれ: {len(bad)} 件")
        sys.exit(1 if bad else 0)
    for f in folders:
        path = f / "README.md"
        path.write_text(render(f, path.read_text(encoding="utf-8")), encoding="utf-8")
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
