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
  この節の本文はハッシュしていない（手で直してよい）。
- 「目的ごとの構成の型」（<!-- base-types … --> から <!-- /base-types --> まで）
  kiban/types.md と scripts/readme-base.json から作り、「やらないこと」の節のすぐ後ろに置く。手で直さない。

- --check は書かずに、作り直した結果と今の README が一致するかだけを確かめる。ずれたら 1 で終わる。
  区切りの重複、置き場所の違い、types.md の知らない項目、設定にないフォルダも ずれ として数える。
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
TYPES_BLOCK = re.compile(r"\n*<!-- base-types[^\n]*-->\n.*?<!-- /base-types -->\n*", re.S)
DONT = re.compile(r"^## やらないこと\n.*?(?=^## |\Z)", re.S | re.M)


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


def bullets(types_md: str, name: str, dropped: dict) -> list:
    """KEEP の項目だけを残す。KEEP にも dropped にもない項目があれば止める（黙って落とさない）。"""
    keep = []
    for line in section(types_md, name).splitlines():
        if not line.strip():
            continue
        m = re.match(r"- \*\*(.+?)\*\*：", line)
        if not m:
            sys.exit(f"kiban/types.md の「{name}」に「- **項目**：」の形でない行がある：{line[:40]}")
        label = re.sub(r"（[^）]*）$", "", m.group(1))
        if label in KEEP:
            keep.append(line)
        elif label not in dropped:
            sys.exit(f"kiban/types.md の「{name}」に知らない項目「{m.group(1)}」がある。"
                     "KEEP に足すか、readme-base.json の dropped に写さない理由を書く")
    return keep


def type_block(types_md: str, name: str, conf: dict, dropped: dict) -> list:
    purpose, lead = purposes(types_md)[name]
    lines = [f"### {name}", "", f"- **目的**：{purpose}（主役：{lead}）"]
    if name in conf["own"]:
        lines.append(f"- **この見た目での並び**：{conf['own'][name]}。下の共通の型より、こちらを先に使う。")
    note = conf["weak"].get(name) or conf["notes"].get(name)
    if note:
        lines.append(f"- **この見た目では**：{note}。下の共通の型より、こちらを先に使う。")
    keep = bullets(types_md, name, dropped)
    star = "\n".join([lead] + [k for k in keep if k.startswith("- **主役**")])
    if conf["figures"] and any(w in star for w in ("人物", "線画")):
        lines.append(f"- **絵**：{conf['figures']}。下の「主役」の人物・線画より、こちらを先に使う。")
    return lines + keep + [""]


def build_types(system: str) -> str:
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    conf, dropped = config["systems"][system], config["dropped"]
    types_md = (KIBAN / "types.md").read_text(encoding="utf-8")
    digest = hashlib.sha256(types_md.encode("utf-8")).hexdigest()[:12]
    order = list(conf["own"]) + [t for t in TYPES if t not in conf["own"] and t not in conf["weak"]] + list(conf["weak"])
    lines = [
        f"<!-- base-types kiban/types.md={digest}：scripts/build-readme-base.py が作る。ここを手で直さない -->",
        "## 目的ごとの構成の型",
        "",
        "スライド共通の土台の「デッキの型」を写したもの。資料は目的から作る。最初に「何のための資料か」を決めて型を1つ選び、その型の構成と主役で組む。この見た目に合わせた並びや注意がある型は、そちらを先に使う。この見た目が向かない型も、この見た目で作るよう頼まれたら、その型の構成で組む。",
        "",
        "迷ったら：数字を判断させる → 分析・報告。仕組みを分からせる → 解説・勉強会。動いてもらう → 進行・司会。決めてもらう → 提案。短く印象に残す → 登壇LT。",
        "",
    ]
    for name in order:
        lines += type_block(types_md, name, conf, dropped)
    return "\n".join(lines).rstrip("\n") + "\n<!-- /base-types -->"


def render(folder: Path, readme: str) -> str:
    if len(RULES.findall(readme)) != 1:
        sys.exit(f"{folder}/README.md に <!-- base-rules kiban=… --> の区切りが1つだけあるはずが、{len(RULES.findall(readme))} 個")
    out = RULES.sub(lambda m: m.group(0).replace(m.group(1), rules_hash(), 1), readme, count=1)
    out = TYPES_BLOCK.sub("\n\n", out)
    dont = DONT.search(out)
    if not dont or dont.start() < RULES.search(out).end():
        sys.exit(f"{folder}/README.md に「どの見た目でも守る決まり」より後ろの「## やらないこと」がない")
    body = out[:dont.end()].rstrip("\n")
    rest = out[dont.end():].lstrip("\n")
    return body + "\n\n" + build_types(folder.name) + ("\n\n" + rest if rest else "\n")


def problems(folder: Path) -> list:
    readme = (folder / "README.md").read_text(encoding="utf-8")
    found = []
    marks = RULES.findall(readme)
    if len(marks) != 1:
        return [f"「どの見た目でも守る決まり」の区切りが {len(marks)} 個（1つだけにする）"]
    body = RULES.search(readme).group(0)
    if "## どの見た目でも守る決まり" not in body or len(re.findall(r"^- ", body, re.M)) < 5:
        found.append("「どの見た目でも守る決まり」の見出しか本文（決まりの行）がない")
    if marks[0] != rules_hash():
        found.append(f"土台の「変えない決まり」が変わった（記録 {marks[0]} → 今 {rules_hash()}）。読み替えて書き直し、このスクリプトで記録を新しくする")
    blocks = len(re.findall(r"<!-- base-types", readme))
    if blocks != 1:
        found.append(f"「目的ごとの構成の型」の区切りが {blocks} 個（1つだけにする）")
    current = readme.replace(f"kiban={marks[0]}", f"kiban={rules_hash()}", 1)
    if render(folder, readme) != current:
        found.append("「目的ごとの構成の型」が kiban/types.md から作った結果と違うか、置き場所（「やらないこと」の直後）が違う")
    return found


def check_config(systems: dict, dropped: dict) -> None:
    """型の一覧が types.md と同じか、1つの型が own・notes・weak の2か所に入っていないかを確かめる。"""
    table = section((KIBAN / "types.md").read_text(encoding="utf-8"), "早見表")
    found = re.findall(r"^\| \*\*(.+?)\*\* \|", table, re.M)
    if sorted(found) != sorted(TYPES):
        sys.exit(f"kiban/types.md の早見表の型 {found} が、スクリプトの TYPES {TYPES} と違う。TYPES と設定を直す")
    labels = set(re.findall(r"^- \*\*(.+?)(?:（[^）]*）)?\*\*：", (KIBAN / "types.md").read_text(encoding="utf-8"), re.M))
    stale = [d for d in dropped if d not in labels]
    if stale:
        sys.exit(f"readme-base.json の dropped に、kiban/types.md にない項目がある：{stale}")
    for name, conf in systems.items():
        if not (ROOT / "design-systems" / name / "README.md").exists():
            sys.exit(f"readme-base.json の {name} に当たる design-systems/{name}/README.md がない")
        if "figures" not in conf:
            sys.exit(f"readme-base.json の {name} に figures がない（人物・場面の線画の形がなければ注意を、あれば null を書く）")
        keys = list(conf["own"]) + list(conf["notes"]) + list(conf["weak"])
        if len(keys) != len(set(keys)) or not set(keys) <= set(TYPES):
            sys.exit(f"readme-base.json の {name}：1つの型は own・notes・weak のどれか1つに、TYPES の名前で書く")


def folders_from(args: list, systems: dict) -> list:
    folders = []
    for a in args:
        f = Path(a)
        if not f.is_dir():
            sys.exit(f"{f} はフォルダではない（打ち間違いでは？）")
        if f.name == "kiban":
            continue
        if f.name not in systems:
            sys.exit(f"{f} は scripts/readme-base.json の systems にない。見た目を足したら設定にも足す")
        if not (f / "README.md").exists():
            sys.exit(f"{f}/README.md がない")
        folders.append(f)
    return folders


def main() -> None:
    args = sys.argv[1:]
    check = "--check" in args
    if any(a.startswith("-") and a != "--check" for a in args):
        sys.exit("使い方: python3 scripts/build-readme-base.py [--check] <デザインシステムのフォルダ>...")
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    systems = config["systems"]
    check_config(systems, config["dropped"])
    folders = folders_from([a for a in args if a != "--check"], systems)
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
