#!/usr/bin/env python3
"""Hash inventory for Covalence source trees — standalone, artlery vendored, website."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

STANDALONE_ROOT = Path("/Users/djathomson/Projects/Covalence")
ARTLERY_COVALENCE = Path("/Users/djathomson/Projects/djat_x_artlery/Covalence")
BUNDLE_ASSETS = Path(__file__).resolve().parents[2] / "collaboration/20260812-120000/assets"

SKIP_DIRS = {
    ".git",
    "node_modules",
    "cache",
    "artifacts",
    "types",
    ".astro",
    "dist",
    ".DS_Store",
}

PRIZES_CONTRACTS = [
    "contracts/PrizeManager.sol",
    "contracts/PrizeContract.sol",
    "contracts/PrizeContractFHE.sol",
    "contracts/StrategyRegistry.sol",
    "contracts/strategies/LinearAllocationStrategy.sol",
    "contracts/strategies/LinearAllocationStrategyFHE.sol",
    "contracts/interfaces/IAllocationStrategyFHE.sol",
]

WEBSITE_SOURCE_GLOBS = [
    "src/**/*",
    "public/**/*",
    "package.json",
    "astro.config.mjs",
    "netlify.toml",
    "vercel.json",
    "tailwind.config.cjs",
    "README.md",
    "LICENSE.md",
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def git_info(repo: Path) -> dict:
    if not (repo / ".git").exists() and not (repo / ".git").is_file():
        # May be nested inside a parent repo (e.g. artlery vendored copy)
        r = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=False,
        )
        if r.returncode != 0:
            return {}
        toplevel = Path(r.stdout.strip())
        if toplevel == repo:
            pass  # own repo without .git dir visible — continue below
        elif not (toplevel / ".git").exists():
            return {"parent_repo": str(toplevel), "note": "nested in parent repo, no standalone .git"}
    def run(*args: str) -> str:
        r = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            check=False,
        )
        return r.stdout.strip()
    return {
        "head": run("rev-parse", "HEAD"),
        "branch": run("rev-parse", "--abbrev-ref", "HEAD"),
        "remote_origin": run("remote", "get-url", "origin") or None,
        "last_commit": run("log", "-1", "--oneline"),
    }


def walk_repo(root: Path, rel_prefix: str = "") -> list[dict]:
    entries: list[dict] = []
    if not root.exists():
        return entries
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.name == ".DS_Store":
            continue
        entries.append(
            {
                "rel_path": str(Path(rel_prefix) / rel) if rel_prefix else str(rel),
                "content_sha256": sha256_file(path),
                "size_bytes": path.stat().st_size,
            }
        )
    return entries


def hash_contracts(prizes_root: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for rel in PRIZES_CONTRACTS:
        p = prizes_root / rel
        if p.exists():
            out[rel] = sha256_file(p)
    return out


def inventory_website(website_root: Path) -> dict:
    pages: list[dict] = []
    for pattern in WEBSITE_SOURCE_GLOBS:
        for path in sorted(website_root.glob(pattern)):
            if not path.is_file():
                continue
            if any(part in SKIP_DIRS for part in path.relative_to(website_root).parts):
                continue
            rel = str(path.relative_to(website_root))
            pages.append(
                {
                    "rel_path": rel,
                    "content_sha256": sha256_file(path),
                    "size_bytes": path.stat().st_size,
                }
            )
    # dedupe by rel_path
    seen: set[str] = set()
    unique: list[dict] = []
    for e in pages:
        if e["rel_path"] not in seen:
            seen.add(e["rel_path"])
            unique.append(e)
    unique.sort(key=lambda x: x["rel_path"])
    routes = [
        "/",
        "/about",
        "/services",
        "/contact",
        "/careers",
        "/privacy",
        "/terms",
    ]
    return {
        "repo": str(website_root),
        "git": git_info(website_root),
        "remote_url": "https://github.com/CovalenceNetwork/covalence.info",
        "deploy_targets": ["vercel", "netlify"],
        "framework": "astro@4",
        "source_files": unique,
        "source_file_count": len(unique),
        "public_routes": routes,
        "corpus_root_hash": sha256_bytes(
            "\n".join(f"{e['rel_path']}\t{e['content_sha256']}" for e in unique).encode()
        ),
    }


def main() -> int:
    standalone_prizes = STANDALONE_ROOT / "covalence-prizes"
    artlery_prizes = ARTLERY_COVALENCE / "covalence-prizes"
    standalone_website = STANDALONE_ROOT / "covalence.info"
    artlery_website = ARTLERY_COVALENCE / "covalence.info"

    standalone_contracts = hash_contracts(standalone_prizes)
    artlery_contracts = hash_contracts(artlery_prizes)
    contract_divergence = {
        rel: {
            "standalone": standalone_contracts.get(rel),
            "artlery_vendored": artlery_contracts.get(rel),
            "diverged": standalone_contracts.get(rel) != artlery_contracts.get(rel),
        }
        for rel in set(standalone_contracts) | set(artlery_contracts)
    }

    reference_files = [
        STANDALONE_ROOT / "Covalence Ownership Stakeholder CoTable for the Covalence Project.pdf",
        Path("/Users/djathomson/Downloads/Covalence CoTable for the Covalence Project (1).pdf"),
        Path("/Users/djathomson/Downloads/Covalence Resources - Sheet1.csv"),
        STANDALONE_ROOT / "covalence-prizes-fhevm-main.zip",
        STANDALONE_ROOT / "fheauction-main.zip",
        STANDALONE_ROOT / "2024april_experiment-main.zip",
        STANDALONE_ROOT / "covalence_logo.xcf",
    ]

    references: list[dict] = []
    for p in reference_files:
        if p.exists():
            references.append(
                {
                    "path": str(p),
                    "basename": p.name,
                    "content_sha256": sha256_file(p),
                    "size_bytes": p.stat().st_size,
                }
            )

    inventory = {
        "schema": "covalence-source-inventory/1.0",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "standalone_root": str(STANDALONE_ROOT),
        "reference_artifacts": references,
        "covalence_prizes": {
            "standalone": {
                "path": str(standalone_prizes),
                "git": git_info(standalone_prizes),
                "remote_url": "https://github.com/CovalenceNetwork/covalence-prizes",
                "contracts": standalone_contracts,
                "canonical_preference": True,
            },
            "artlery_vendored": {
                "path": str(artlery_prizes),
                "git": git_info(artlery_prizes),
                "parent_repo": "djat_x_artlery",
                "note": "Vendored copy; no standalone .git. Contract hashes are authority.",
                "contracts": artlery_contracts,
            },
            "contract_divergence": contract_divergence,
            "any_diverged": any(v["diverged"] for v in contract_divergence.values()),
        },
        "covalence_info": {
            "standalone": inventory_website(standalone_website),
            "artlery_vendored": inventory_website(artlery_website) if artlery_website.exists() else None,
        },
        "standalone_top_level": [
            {
                "name": p.name,
                "kind": "dir" if p.is_dir() else "file",
                "content_sha256": sha256_file(p) if p.is_file() else None,
            }
            for p in sorted(STANDALONE_ROOT.iterdir())
            if p.name != ".DS_Store"
        ],
    }

    out_dir = BUNDLE_ASSETS / "code-inventory"
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "SOURCE_INVENTORY.json"
    json_path.write_text(json.dumps(inventory, indent=2) + "\n")

    # YAML summary for human consumption
    yaml_lines = [
        "schema: covalence-source-inventory/1.0",
        f"generated_at: \"{inventory['generated_at']}\"",
        "",
        "standalone_root: /Users/djathomson/Projects/Covalence",
        "",
        "reference_artifacts:",
    ]
    for r in references:
        yaml_lines.append(f"  - basename: \"{r['basename']}\"")
        yaml_lines.append(f"    content_sha256: \"{r['content_sha256']}\"")
        yaml_lines.append(f"    source_path: \"{r['path']}\"")
    yaml_lines.extend(
        [
            "",
            "covalence_prizes:",
            "  standalone:",
            f"    head: \"{inventory['covalence_prizes']['standalone']['git'].get('head', '')}\"",
            f"    remote: \"{inventory['covalence_prizes']['standalone']['remote_url']}\"",
            "  artlery_vendored:",
            f"    head: \"{inventory['covalence_prizes']['artlery_vendored']['git'].get('head', '')}\"",
            f"  any_contract_divergence: {str(inventory['covalence_prizes']['any_diverged']).lower()}",
            "",
            "covalence_info:",
            "  standalone:",
            f"    head: \"{inventory['covalence_info']['standalone']['git'].get('head', '')}\"",
            f"    remote: \"{inventory['covalence_info']['standalone']['remote_url']}\"",
            f"    source_file_count: {inventory['covalence_info']['standalone']['source_file_count']}",
            f"    corpus_root_hash: \"{inventory['covalence_info']['standalone']['corpus_root_hash']}\"",
            "  framework: astro@4",
            "  deploy_targets: [vercel, netlify]",
        ]
    )
    yaml_path = out_dir / "SOURCE_INVENTORY.yaml"
    yaml_path.write_text("\n".join(yaml_lines) + "\n")

    # Dedicated website inventory
    website_yaml = [
        "schema: covalence-website-inventory/1.0",
        f"generated_at: \"{inventory['generated_at']}\"",
        "repo: CovalenceNetwork/covalence.info",
        f"local_path: \"{standalone_website}\"",
        f"git_head: \"{inventory['covalence_info']['standalone']['git'].get('head', '')}\"",
        f"corpus_root_hash: \"{inventory['covalence_info']['standalone']['corpus_root_hash']}\"",
        "framework: astro@4",
        "deploy_targets: [vercel, netlify]",
        "public_routes:",
    ]
    for route in inventory["covalence_info"]["standalone"]["public_routes"]:
        website_yaml.append(f"  - \"{route}\"")
    website_yaml.append("source_files:")
    for sf in inventory["covalence_info"]["standalone"]["source_files"]:
        website_yaml.append(f"  - rel_path: \"{sf['rel_path']}\"")
        website_yaml.append(f"    content_sha256: \"{sf['content_sha256']}\"")
    (out_dir / "covalence-info.yaml").write_text("\n".join(website_yaml) + "\n")

    # Prizes inventory
    prizes_yaml = [
        "schema: covalence-prizes-inventory/1.0",
        f"generated_at: \"{inventory['generated_at']}\"",
        "repos:",
        "  standalone:",
        f"    path: \"{standalone_prizes}\"",
        f"    git_head: \"{inventory['covalence_prizes']['standalone']['git'].get('head', '')}\"",
        "    remote: https://github.com/CovalenceNetwork/covalence-prizes",
        "    canonical: true",
        "  artlery_vendored:",
        f"    path: \"{artlery_prizes}\"",
        f"    git_head: \"{inventory['covalence_prizes']['artlery_vendored']['git'].get('head', '')}\"",
        f"any_diverged: {str(inventory['covalence_prizes']['any_diverged']).lower()}",
        "contracts:",
    ]
    for rel, div in contract_divergence.items():
        prizes_yaml.append(f"  - path: \"{rel}\"")
        prizes_yaml.append(f"    standalone_sha256: \"{div['standalone'] or ''}\"")
        prizes_yaml.append(f"    artlery_sha256: \"{div['artlery_vendored'] or ''}\"")
        prizes_yaml.append(f"    diverged: {str(div['diverged']).lower()}")
    (out_dir / "covalence-prizes.yaml").write_text("\n".join(prizes_yaml) + "\n")

    print(f"Wrote {json_path}")
    print(f"Wrote {yaml_path}")
    print(f"Contracts diverged: {inventory['covalence_prizes']['any_diverged']}")
    print(f"Website source files: {inventory['covalence_info']['standalone']['source_file_count']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
