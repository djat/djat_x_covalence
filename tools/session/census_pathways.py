#!/usr/bin/env python3
"""Census Pathway YAML templates in this workbench. Deterministic, no network."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "collaboration/20260812-session/pathways-census.yaml"
SKIP = {".venv", "node_modules", "dist", "cf-pages", "__pycache__", ".git"}
ID_RE = re.compile(
    r"^(?:# pathway:\s*)?([A-Za-z0-9]+(?:\.[A-Za-z0-9]+)+(?:@v\d+)?)\s*$"
)


def skip_dir(p: Path) -> bool:
    return any(part in SKIP or part.startswith(".") for part in p.parts)


def template_id(path: Path) -> str:
    stem = path.stem
    if stem.endswith("@v1") or re.search(r"@v\d+$", stem):
        return stem.replace(".v1", "@v1") if stem.endswith(".v1") else stem
    text = path.read_text(encoding="utf-8", errors="replace")
    domain = subdomain = action = version = None
    for line in text.splitlines():
        if line.startswith("domain:"):
            domain = line.split(":", 1)[1].strip()
        elif line.startswith("subdomain:"):
            subdomain = line.split(":", 1)[1].strip()
        elif line.startswith("action:"):
            action = line.split(":", 1)[1].strip()
        elif line.startswith("version:"):
            version = line.split(":", 1)[1].strip().strip('"')
        m = ID_RE.match(line)
        if m and " " not in m.group(1):
            return m.group(1)
    if domain and subdomain and action:
        ver = version or "1"
        if ver.startswith("1."):
            ver = "1"
        return f"{domain}.{subdomain}.{action}@v{ver}"
    return stem


def main() -> None:
    rows: list[tuple[str, str, str]] = []
    for path in sorted(ROOT.rglob("*.yaml")):
        if skip_dir(path.relative_to(ROOT)):
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith("tools/portal/cf-pages/"):
            continue
        if "/pathways/" not in rel:
            continue
        if rel.endswith("pathways-index.yaml"):
            continue
        if rel.endswith(".aqua.json"):
            continue
        pkg = rel.split("/pathways/")[0]
        rows.append((template_id(path), pkg, rel))

    lines = [
        "package: pathways-census",
        "channel: djat-covalence-20260812-session",
        "generated_by: tools/session/census_pathways.py",
        f"count: {len(rows)}",
        "pathways:",
    ]
    for tid, pkg, rel in rows:
        lines.append(f"  - id: {tid}")
        lines.append(f"    package: {pkg}")
        lines.append(f"    path: {rel}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"census: {len(rows)} templates -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
