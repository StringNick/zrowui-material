#!/usr/bin/env python3
"""Pins every package of zrowui in the manifests to one released version.

  tools/engine_version.py latest    writes it, then run `blood pkg lock`. `main` and the tag `latest` stay like this
  tools/engine_version.py v0.3.0    the same with a version, for the commit that gets the tag of a version
  tools/engine_version.py --check   fails when two manifests name different versions
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://github.com/StringNick/zrowui.git"
OWN = {"zrowui_material", "zrowui_material_gallery_views"}
DEP = re.compile(r'Dep \{ name: "(zrowui_\w+)"(?:, source: \.Git \{[^}]*\})?')
TAG = re.compile(r'tag: "([^"]+)"')


def manifests():
    return sorted([*ROOT.glob("pkg/*/package.blood"), *ROOT.glob("app/*/package.blood")])


def pinned(text: str, tag: str) -> str:
    def one(m: re.Match) -> str:
        name = m[1]
        if name in OWN:
            return m[0]
        path = "pkg/" + (name if name == "zrowui_ui" else name.removeprefix("zrowui_"))
        return f'Dep {{ name: "{name}", source: .Git {{ url: "{URL}", tag: "{tag}", path: "{path}" }}'
    return DEP.sub(one, text)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    if sys.argv[1] == "--check":
        tags = {t for p in manifests() for t in TAG.findall(p.read_text())}
        loose = [str(p.relative_to(ROOT)) for p in manifests() if pinned(p.read_text(), "x") != TAG.sub('tag: "x"', p.read_text())]
        print("zrowui", ", ".join(sorted(tags)) or "is not pinned", *(f"\nnot pinned: {p}" for p in loose))
        return 0 if len(tags) == 1 and not loose else 1
    for p in manifests():
        p.write_text(pinned(p.read_text(), sys.argv[1]))
    print("pinned to", sys.argv[1])
    return 0


sys.exit(main())
