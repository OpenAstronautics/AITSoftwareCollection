#!/usr/bin/env python3
"""Bilingual README, brand-asset, and public-hygiene checker for OpenAstronautics AIT repositories.

Exit code 1 when any check fails. Use --json for machine output.
Read only: never writes to checked repositories.
"""
from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path

BRAND_REQUIRED = {
    "AITSoftwareCollection": False,
    "ait-pulse": True,
    "ait-toolbox": True,
    "ait-ui": False,
    "ait-sdk": False,
}
EN_SECTIONS = ["status", "license"]
ZH_SECTIONS = ["当前状态", "许可证"]
FORBIDDEN_HOST_TOKENS = ("C:\\Users", "C:\\Dev", "C:/Users/", "C:/Dev/", "AppData")


def ico_frames(path: Path) -> int:
    with path.open("rb") as handle:
        header = handle.read(6)
    if len(header) != 6:
        return 0
    reserved, kind, count = struct.unpack("<HHH", header)
    if reserved != 0 or kind != 1:
        return 0
    return count


def brand_dir(root: Path) -> Path:
    if (root / "assets" / "brand").is_dir():
        return root / "assets" / "brand"
    return root / "app" / "assets" / "brand"


def check_repo(root: Path) -> dict:
    name = root.name
    result = {"repo": name, "path": str(root), "checks": [], "ok": True}

    def add(check: str, ok: bool, detail: str = "") -> None:
        result["checks"].append({"check": check, "ok": bool(ok), "detail": detail})
        if not ok:
            result["ok"] = False

    en = root / "README.md"
    zh = root / "README.zh-CN.md"
    add("README.md exists", en.is_file())
    add("README.zh-CN.md exists", zh.is_file())
    add("LICENSE exists", (root / "LICENSE").is_file())
    add("NOTICE exists", (root / "NOTICE").is_file())
    if en.is_file() and zh.is_file():
        en_text = en.read_text(encoding="utf-8", errors="replace")
        zh_text = zh.read_text(encoding="utf-8", errors="replace")
        add("English links to Chinese", "README.zh-CN.md" in en_text)
        add("Chinese links to English", ('href="README.md"' in zh_text) or ("](README.md)" in zh_text))
        en_lower = en_text.lower()
        missing_en = [s for s in EN_SECTIONS if s not in en_lower]
        add("English required sections", not missing_en, ",".join(missing_en))
        missing_zh = [s for s in ZH_SECTIONS if s not in zh_text]
        add("Chinese required sections", not missing_zh, ",".join(missing_zh))
        en_h2 = en_text.count("\n## ")
        zh_h2 = zh_text.count("\n## ")
        add("section parity (+-2)", abs(en_h2 - zh_h2) <= 2, f"en={en_h2} zh={zh_h2}")
        leaks = [t for t in FORBIDDEN_HOST_TOKENS if t in en_text or t in zh_text]
        add("no host-absolute paths in READMEs", not leaks, ",".join(leaks))

    if BRAND_REQUIRED.get(name):
        bdir = brand_dir(root)
        svgs = sorted(bdir.glob("*.svg")) if bdir.is_dir() else []
        add("brand SVG present", bool(svgs), str(len(svgs)))
        icos = sorted(bdir.glob("*.ico")) if bdir.is_dir() else []
        frames = max((ico_frames(p) for p in icos), default=0)
        add("brand ICO has >= 6 frames", frames >= 6, f"frames={frames}")
        pngs = sorted((bdir / "png").glob("*.png")) if (bdir / "png").is_dir() else []
        add("brand PNG sizes present", len(pngs) >= 9, str(len(pngs)))

    return result


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="*", type=Path, help="repository roots (default: collection root)")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args()

    default_root = Path(__file__).resolve().parents[1]
    roots = [r.resolve() for r in args.roots] if args.roots else [default_root]
    results = [check_repo(r) for r in roots if r.is_dir()]
    failed = [r for r in results if not r["ok"]]

    if args.json:
        print(json.dumps({"results": results, "failed": [r["repo"] for r in failed]}, indent=2))
    else:
        for r in results:
            mark = "PASS" if r["ok"] else "FAIL"
            print(f"[{mark}] {r['repo']}")
            for c in r["checks"]:
                if not c["ok"]:
                    print(f"        - {c['check']} {c['detail']}")
        print(f"\n{len(results) - len(failed)}/{len(results)} repositories pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
