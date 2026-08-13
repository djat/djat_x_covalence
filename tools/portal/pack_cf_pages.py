#!/usr/bin/env python3
"""Pack the ecosystem portal plus password gate for Cloudflare Pages."""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUNDLE = ROOT / "collaboration/20260812-120000"
APPS = ROOT / "applications"
SRC = Path(__file__).resolve().parent / "cf-pages"
DIST = SRC / "dist"
LOGO = BUNDLE / "assets/covalence-ecosystem-portal/media/logo.png"


def copytree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".DS_Store", "auth"))


def main() -> None:
    if not BUNDLE.is_dir():
        sys.exit(f"missing bundle {BUNDLE}")
    if DIST.exists():
        shutil.rmtree(DIST)

    copytree(BUNDLE, DIST)
    copytree(APPS, DIST / "applications")

    shutil.copy2(SRC / "index.html", DIST / "index.html")
    lock = DIST / "lock"
    lock.mkdir(exist_ok=True)
    shutil.copy2(LOGO, lock / "logo.png")

    # Functions stay at cf-pages/functions (sibling of dist). Putting them
    # inside dist makes Pages treat /__gate as a static path and return 405 on POST.
    (DIST / "_routes.json").write_text(
        '{\n  "version": 1,\n  "include": ["/*"],\n  "exclude": []\n}\n',
        encoding="utf-8",
    )

    files = sum(1 for p in DIST.rglob("*") if p.is_file())
    print(f"packed {DIST} ({files} files)")


if __name__ == "__main__":
    main()
