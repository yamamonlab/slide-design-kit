#!/usr/bin/env python3
"""tokens.json から tokens.css を作る。

使い方:
    python3 scripts/build-tokens-css.py design-systems/kozu
    python3 scripts/build-tokens-css.py --check design-systems/*

- 出力は同じフォルダの tokens.css（上書き）。
- --check は書かずに、今の tokens.css が tokens.json から作った結果と一致するかだけを確かめる。ずれたフォルダがあれば 1 で終わる。
- CSS 変数だけを書く。クラス（.title など）は書かない。デッキの deck.css のクラスとぶつけないため。
- 値の "{name}" は var(--name) に置き換える。
- 標準ライブラリだけで動く。
"""
import json
import re
import sys
from pathlib import Path


def css_value(value: str) -> str:
    return re.sub(r"\{([a-z0-9-]+)\}", r"var(--\1)", str(value))


def comment(text: str) -> str:
    return " /* " + str(text).replace("*/", "* /") + " */" if text else ""


def line(name: str, value: str, usage: str = "") -> str:
    return f"  --{name}: {css_value(value)};{comment(usage)}"


def build(data: dict) -> str:
    out = [f"/* {data.get('name', '')} — generated from tokens.json */"]
    theme = data["color"]["themes"][0]["id"]
    out.append(f':root, [data-theme="{theme}"] {{')
    out += [line(t["name"], t["value"], t.get("usage", "")) for t in data["color"]["tokens"]]
    out.append("}")
    out.append(":root {")
    for group in ("spacing", "radius", "stroke", "layout"):
        for t in data.get(group, {}).get("tokens", []):
            out.append(line(t["name"], t["value"], t.get("usage", "")))
    families = data.get("type", {}).get("families", {})
    for key, value in families.items():
        out.append(f"  --font-{key}: {value};")
    for group in data.get("type", {}).get("groups", []):
        group_family = group.get("family", "sans")
        for s in group["styles"]:
            # 段ごとの family（例：数字だけ mono）は、グループの family より優先する
            family = s.get("family", group_family)
            font = f"{s['fontWeight']} {s['fontSize']}/{s['lineHeight']} var(--font-{family})"
            out.append(line("text-" + s["name"], font, s.get("usage", "")))
    out.append("}")
    return "\n".join(out) + "\n"


def check(folders: list[Path]) -> int:
    drifted = []
    for folder in folders:
        data = json.loads((folder / "tokens.json").read_text(encoding="utf-8"))
        current = (folder / "tokens.css").read_text(encoding="utf-8")
        if current != build(data):
            drifted.append(folder)
    for folder in drifted:
        print(f"ずれ: {folder / 'tokens.css'}（python3 scripts/build-tokens-css.py {folder} で作り直す）")
    if not drifted:
        print(f"一致: {len(folders)} フォルダ")
    return 1 if drifted else 0


def main() -> None:
    args = sys.argv[1:]
    if args and args[0] == "--check":
        folders = [Path(a) for a in args[1:] if (Path(a) / "tokens.json").exists()]
        if not folders:
            sys.exit("使い方: python3 scripts/build-tokens-css.py --check <デザインシステムのフォルダ>...")
        sys.exit(check(folders))
    if len(args) != 1:
        sys.exit("使い方: python3 scripts/build-tokens-css.py <デザインシステムのフォルダ>")
    folder = Path(args[0])
    data = json.loads((folder / "tokens.json").read_text(encoding="utf-8"))
    (folder / "tokens.css").write_text(build(data), encoding="utf-8")
    print(f"wrote {folder / 'tokens.css'}")


if __name__ == "__main__":
    main()
