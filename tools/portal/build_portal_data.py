#!/usr/bin/env python3
"""Generate data.json for the Covalence Ecosystem Portal from bundle registries and archives."""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import subprocess
import sys

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: .venv/bin/pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parents[2]
BUNDLE = ROOT / "collaboration/20260812-120000"
CCDP_BUNDLE = ROOT / "collaboration/20260812-ccdp"
USECASE_INDEX = ROOT / "applications/INDEX.yaml"
REG = BUNDLE / "covalence-domain/registry"
OUT = BUNDLE / "assets/covalence-ecosystem-portal"
def resolve_artlery() -> pathlib.Path:
    """Canonical cite is djat_x_artlery. This checkout may live under david_x_artlery."""
    mirror = pathlib.Path("assets/mechanism-institute-mirror/mechanisms-index.yaml")
    candidates = [
        pathlib.Path("/Users/djathomson/Projects/djat_x_artlery/collaboration/20260717-164500"),
        pathlib.Path("/Users/djathomson/Projects/david_x_artlery/collaboration/20260717-164500"),
    ]
    for candidate in candidates:
        if (candidate / mirror).exists():
            return candidate
    return candidates[0]


ARTLERY = resolve_artlery()


def load_yaml(path: pathlib.Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text()) or {}


def load_json(path: pathlib.Path) -> dict | list:
    if not path.exists():
        return {}
    return json.loads(path.read_text())


def parse_notion_index(path: pathlib.Path) -> list[dict]:
    if not path.exists():
        return []
    pages: list[dict] = []
    cur: dict = {}
    for line in path.read_text().splitlines():
        m = re.match(r'\s*-\s+page_id:\s+"(.+)"', line)
        if m:
            if cur:
                pages.append(cur)
            cur = {"page_id": m.group(1)}
            continue
        for key in ("title", "url", "content_sha256"):
            m2 = re.match(rf'\s+{key}:\s+"(.*)"', line)
            if m2 and cur:
                cur[key] = m2.group(1)
        m3 = re.match(r"\s+block_count:\s+(\d+)", line)
        if m3 and cur:
            cur["block_count"] = int(m3.group(1))
    if cur:
        pages.append(cur)
    return pages


WEBSITE_COPY = {
    "title": "Collaborative ownership, without an owner",
    "subtitle": (
        "Covalence is a toolkit for collaborative ownership: valuation mechanisms "
        "that turn contribution into a living cap table."
    ),
    "intro": [
        (
            "The algorithms were thought through before a contract ever shipped. "
            "Shapley values and Harsanyi dividends ask what each person uniquely added. "
            "Nash bargaining and VCG auctions ask what a fair split looks like when "
            "true rates will not, or cannot, be spoken. CCDP takes that further: "
            "KL surprise against a role baseline, then Bayesian adjustment from peer "
            "review and qualitative signal. Fully homomorphic encryption is how those "
            "mechanisms still run when the inputs themselves stay sealed."
        ),
        (
            "The showcase asset is Covalence Prizes: PrizeManager, PrizeContract, and a "
            "StrategyRegistry that plugs allocation in as a mechanism rather than a "
            "one-off split. It is the first Covalence surface that made the thesis "
            "executable. Contribution in, private or public valuation, distribution out. "
            "CoTable, the Mechanism Institute palette, and the eighteen use-case "
            "playbooks in this portal are that same question, composed."
        ),
    ],
    "tagline": "Capabilities of a new paradigm",
    "features": [
        {
            "title": "Valuation and distribution",
            "description": "Enabling projects to perform valuation and distribution.",
            "icon": "∫",
        },
        {
            "title": "Tailored to your context",
            "description": "Craft a methodology that fits your organization, with a range of options.",
            "icon": "◈",
        },
        {
            "title": "Opt-in privacy",
            "description": "Methodologies where everything is private, using fully homomorphic encryption.",
            "icon": "⛨",
        },
        {
            "title": "Open source",
            "description": "All code is open source: covalence-prizes, covalence.info, and Pathways encoding.",
            "icon": "↗",
        },
        {
            "title": "Dynamic",
            "description": "Leverage dynamic data for powerful methodologies: on-chain, off-chain via oracles, peer review.",
            "icon": "⟁",
        },
        {
            "title": "Mechanism palette",
            "description": "Compose allocation from the Mechanism Institute library, origin root for dynamic cap tables.",
            "icon": "⚙",
        },
    ],
    "use_cases": [
        {
            "title": "Cap table management",
            "description": "Trustworthy, flexible cap tables with classic and novel valuation models, with integrated tables for multi-stakeholder ecosystem partnerships.",
        },
        {
            "title": "Music and movies",
            "description": "Allocate value across production and distribution: distribution, merchandizing, marketing, and influence in one stakeholder table.",
        },
        {
            "title": "Open source",
            "description": "Fair allocation across interdependent modules; incentive models tied to delivery and support risk.",
        },
        {
            "title": "Fund accounting",
            "description": "Mutually reflective shared vested interests across an ecosystem, with a diversified fund index and mutual credit mechanisms.",
        },
        {
            "title": "Open datasets",
            "description": "Dynamic, adaptable valuation for data: price discovery and provenance with privacy.",
        },
        {
            "title": "DAOs",
            "description": "Toolkit for DAO stakeholder tables: governance and issuance with transparent governance-intersection risks.",
        },
    ],
    "steps": [
        {
            "title": "Methodology determination",
            "description": "Craft a methodology with the builder: seven-tranche waterfall, FHE valuation, prizes, and Mechanism Institute composables.",
        },
        {
            "title": "Group uses methodology",
            "description": "Track contributions and relevant data → valuation and distribution.",
        },
        {
            "title": "Benefit, iterate",
            "description": "Participants benefit; the group iterates to improve the methodology.",
        },
    ],
    "mechanism_origin": (
        "The Mechanism Institute library (128 mirrored mechanisms, seven functions, plus the local perpetuals entry) is the composable "
        "allocation palette rooted in Covalence. Artlery encodes this bridge via "
        "Artlery.Ownership.DynamicMechanism@v1: Covalence FHE CoTable + prizes as substrate, "
        "Mechanism Institute mirror as the mechanism palette for tranche weights and strategies."
    ),
    "url": "https://github.com/CovalenceNetwork",
}


def load_usecase_index() -> dict:
    data = load_yaml(USECASE_INDEX)
    for book in data.get("books") or []:
        rel = book.get("dir") or ""
        md = ROOT / rel / "APPLICATION_PLAYBOOK.md"
        if md.exists():
            book["markdown"] = md.read_text(encoding="utf-8")
    return data


# MI function → default CoTable tranches (Covalence overlay; not MI prose).
FUNCTION_TRANCHES = {
    "Data": ["prior_art"],
    "Governance": ["appreciation_gratitude"],
    "Exchange": ["activity"],
    "Value Capture": ["activity"],
    "Fundraising": ["order_based"],
    "Allocation": ["even_social", "resource_sharing"],
    "Rewards and Penalties": ["lottery", "appreciation_gratitude"],
}
SLUG_TRANCHES = {
    "waterfall": [
        "even_social",
        "activity",
        "order_based",
        "resource_sharing",
        "prior_art",
        "lottery",
        "appreciation_gratitude",
    ],
    "lottery": ["lottery"],
    "peer-review": ["appreciation_gratitude"],
    "vesting": ["order_based"],
    "royalty": ["activity"],
    "usage-based-revenue-share": ["activity"],
    "work-token": ["activity"],
    "hashed-data": ["prior_art"],
    "research-object": ["prior_art"],
    "impact-certificate": ["appreciation_gratitude"],
}


def load_mechanism_bridge() -> dict:
    """Hash-linked synthesis from Artlery: structural only, no MI prose."""
    rights = load_yaml(ARTLERY / "artlery-ownership/rights-mechanisms.yaml")
    index = load_yaml(ARTLERY / "assets/mechanism-institute-mirror/mechanisms-index.yaml")
    usecase = load_usecase_index()
    stakeholders = load_yaml(BUNDLE / "covalence-domain/STAKEHOLDER_TABLE.v1.yaml")
    mi_index = usecase.get("mechanism_institute") or {}
    refs_by_id = {r.get("id"): r for r in (mi_index.get("reference_implementations") or [])}
    mechanisms = list(index.get("mechanisms") or [])
    mirror_count = index.get("mechanism_count") or len(mechanisms)
    for entry in mi_index.get("local_entries") or []:
        slug = entry.get("slug")
        if not slug or any(m.get("slug") == slug for m in mechanisms):
            continue
        mechanisms.append(
            {
                "slug": slug,
                "name": entry.get("name"),
                "alias": entry.get("alias"),
                "categories": entry.get("categories") or [],
                "source_url": entry.get("source_url"),
                "provenance": entry.get("provenance") or "local",
                "summary": entry.get("summary"),
                "reference_implementation": entry.get("reference_implementation"),
            }
        )
    mechanisms.sort(key=lambda m: m.get("slug") or "")
    categories: dict[str, int] = {}
    for m in mechanisms:
        for c in m.get("categories") or []:
            categories[c] = categories.get(c, 0) + 1
    curated = rights.get("mechanisms") or {}
    cat_pillars = rights.get("category_to_pillars") or {}
    slug_to_books: dict[str, list[str]] = {}
    book_by_id = {b["book_id"]: b for b in usecase.get("books") or []}
    cat_by_id = {c["id"]: c for c in usecase.get("categories") or []}
    for book in usecase.get("books") or []:
        for slug in book.get("mechanism_slugs") or []:
            slug_to_books.setdefault(slug, []).append(book["book_id"])
    aliases = (usecase.get("mechanism_institute") or {}).get("slug_aliases") or {}
    reverse_alias = {v: k for k, v in aliases.items()}
    library = []
    for m in mechanisms:
        slug = m.get("slug")
        curated_row = curated.get(slug) or {}
        cats = m.get("categories") or []
        pillars = list(curated_row.get("pillars") or [])
        if not pillars:
            for c in cats:
                cfg = cat_pillars.get(c) or {}
                if cfg.get("primary") and cfg["primary"] not in pillars:
                    pillars.append(cfg["primary"])
                for p in cfg.get("secondary") or []:
                    if p not in pillars:
                        pillars.append(p)
        tranches = list(SLUG_TRANCHES.get(slug) or [])
        if not tranches:
            seen = set()
            for c in cats:
                for t in FUNCTION_TRANCHES.get(c) or []:
                    if t not in seen:
                        seen.add(t)
                        tranches.append(t)
        playbooks = list(slug_to_books.get(slug) or [])
        planned = reverse_alias.get(slug)
        if planned:
            playbooks.extend(slug_to_books.get(planned) or [])
        if slug in aliases:
            playbooks.extend(slug_to_books.get(aliases[slug]) or [])
        ref = refs_by_id.get(m.get("reference_implementation")) or {}
        row = {
            "slug": slug,
            "name": m.get("name"),
            "alias": m.get("alias") or planned,
            "categories": cats,
            "source_url": m.get("source_url"),
            "pillars": pillars,
            "rights": curated_row.get("rights"),
            "tranches": tranches,
            "playbooks": sorted(set(playbooks)),
        }
        if m.get("provenance"):
            row["provenance"] = m.get("provenance")
            row["summary"] = (m.get("summary") or "").strip()
            row["remote_ids"] = ref.get("remote_ids") or []
            row["remote_graph"] = ref.get("remote_graph")
            row["remote_channel"] = ref.get("remote_channel")
        library.append(row)
    recipes = []
    for r in usecase.get("compose_recipes") or []:
        book = book_by_id.get(r.get("binds_playbook") or "")
        cat = cat_by_id.get((book or {}).get("category") or "")
        recipes.append(
            {
                **r,
                "binds_category": (book or {}).get("category"),
                "binds_use_case": (cat or {}).get("use_case"),
                "user_type": (book or {}).get("user_type"),
            }
        )
    return {
        "bridge_version": rights.get("bridge_version"),
        "pathway": rights.get("pathway"),
        "source_bundle": "djat_x_artlery",
        "source_channel": "djat-artlery-20260717",
        "mechanism_institute": {
            **(rights.get("mechanism_institute") or {}),
            **mi_index,
        },
        "library_gaps": mi_index.get("library_gaps") or [],
        "reference_implementations": mi_index.get("reference_implementations") or [],
        "category_to_pillars": cat_pillars,
        "mirror_count": mirror_count,
        "mechanism_count": len(library),
        "categories": categories,
        "curated_mechanism_count": len(curated),
        "library": library,
        "compose_recipes": recipes,
        "playbook_categories": usecase.get("categories") or [],
        "cotable_tranches": stakeholders.get("tranches") or [],
        "covalence_lineage": (
            "Covalence is the origin substrate: CoTable waterfall, FHE prizes, stakeholder roster. "
            "Artlery composes the Mechanism Institute palette onto this foundation. Not a fork, "
            "a hash-linked extension."
        ),
    }


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def load_ccdp_bundle() -> dict:
    """Load sibling CCDP bundle: structural only."""
    reg = CCDP_BUNDLE / "ccdp-domain/registry"
    pb = load_yaml(CCDP_BUNDLE / "application-playbooks/playbook-manifest.yaml")
    return {
        "meta": {
            "channel": "djat-ccdp-20260812",
            "bundle_id": "djat-ccdp-genesis-20260812",
            "playbook_id": pb.get("playbook_id"),
            "display_name": pb.get("display_name"),
            "authors": pb.get("authors") or {
                "credit": "equal",
                "order": ["Linc Gasking", "David Thomson", "Natalia Velez", "Orpheus Lummis"],
            },
            "source_sha256": (pb.get("source_document") or {}).get("sha256"),
            "notion_page_id": pb.get("notion_page_id"),
        },
        "thesis": pb.get("thesis"),
        "chapters": pb.get("chapters") or [],
        "domains": (load_yaml(reg / "domains.yaml").get("domains") or []),
        "morphisms": (load_yaml(reg / "morphisms.yaml").get("morphisms") or []),
        "hyperedges": (load_yaml(reg / "hyperedges.yaml").get("hyperedges") or []),
        "pathways": (load_yaml(CCDP_BUNDLE / "ccdp-pathways/pathways-index.yaml").get("pathways") or []),
        "bundle_path": "collaboration/20260812-ccdp",
    }


def rasterize_deck() -> dict:
    """Rasterize Covalence_Deck.pdf to PNG slides for view-only portal viewer."""
    pdf = OUT / "media/Covalence_Deck.pdf"
    deck_dir = OUT / "media/deck"
    deck_dir.mkdir(parents=True, exist_ok=True)
    if not pdf.exists():
        return {"slide_count": 0, "slides": []}

    stamp = deck_dir / ".source_sha256"
    pdf_hash = sha256_file(pdf)
    existing = sorted(deck_dir.glob("slide-*.png"))
    if stamp.exists() and stamp.read_text().strip() == pdf_hash and existing:
        slides = [f"media/deck/{p.name}" for p in existing]
        return {"slide_count": len(slides), "slides": slides}

    for old in deck_dir.glob("slide-*.png"):
        old.unlink()

    prefix = deck_dir / "slide"
    subprocess.run(
        ["pdftoppm", "-png", "-r", "144", str(pdf), str(prefix)],
        check=True,
        capture_output=True,
    )
    generated = sorted(deck_dir.glob("slide-*.png"))
    # pdftoppm names slide-01.png, slide-02.png, ...
    slides = [f"media/deck/{p.name}" for p in generated]
    stamp.write_text(pdf_hash + "\n")
    return {"slide_count": len(slides), "slides": slides}


def asset_catalog(deck_meta: dict) -> list[dict]:
    items = [
        {
            "id": "deck",
            "title": "Covalence Deck",
            "kind": "slides",
            "path": "media/Covalence_Deck.pdf",
            "category": "presentation",
            "slide_count": deck_meta.get("slide_count", 0),
            "slides": deck_meta.get("slides") or [],
        },
        {
            "id": "usecase-playbooks",
            "title": "Use-case Application Playbooks (18)",
            "kind": "playbook",
            "path": "../../../applications/INDEX.yaml",
            "category": "playbooks",
        },
        {
            "id": "ccdp-pdf",
            "title": "CCDP: Source Document",
            "kind": "pdf",
            "path": "../../20260812-ccdp/reference/CCDP.pdf",
            "category": "valuation",
        },
        {
            "id": "cotable-pdf",
            "title": "CoTable: Stakeholder Ownership",
            "kind": "pdf",
            "path": "../reference/Covalence Ownership Stakeholder CoTable for the Covalence Project.pdf",
            "category": "ownership",
        },
        {
            "id": "resources-csv",
            "title": "Covalence Resources",
            "kind": "csv",
            "path": "../reference/Covalence Resources - Sheet1.csv",
            "category": "prior-art",
        },
        {
            "id": "jda-spv-diagram",
            "title": "JDA → SPV Flow Diagram",
            "kind": "image",
            "path": "../reference/covalence-ecosystem-jda-spv-flow.png",
            "category": "topology",
        },
        {
            "id": "notion-corpus",
            "title": "Notion Workspace Archive",
            "kind": "notion",
            "path": "../notion-archive/site-corpus/1.0.json",
            "category": "corpus",
        },
        {
            "id": "covalence-prizes",
            "title": "covalence-prizes (FHEVM)",
            "kind": "repo",
            "path": "../code-inventory/covalence-prizes.yaml",
            "url": "https://github.com/CovalenceNetwork/covalence-prizes",
            "category": "code",
        },
        {
            "id": "covalence-info",
            "title": "covalence.info website",
            "kind": "repo",
            "path": "../code-inventory/covalence-info.yaml",
            "url": "https://github.com/CovalenceNetwork/covalence.info",
            "category": "code",
        },
        {
            "id": "attribution-ledger",
            "title": "Attribution Ledger",
            "kind": "md",
            "path": "../../covalence-ownership/ATTRIBUTION_LEDGER.v1.md",
            "category": "ownership",
        },
        {
            "id": "fhe-substrate",
            "title": "FHE Ownership Substrate",
            "kind": "md",
            "path": "../../covalence-ownership/fhe-substrate/FHE_OWNERSHIP_SUBSTRATE.v1.md",
            "category": "privacy",
        },
        {
            "id": "stakeholder-table",
            "title": "Stakeholder Table v1",
            "kind": "yaml",
            "path": "../../covalence-domain/STAKEHOLDER_TABLE.v1.yaml",
            "category": "ownership",
        },
        {
            "id": "spine",
            "title": "Collaboration Spine",
            "kind": "md",
            "path": "../../collaboration-spine.md",
            "category": "bundle",
        },
        {
            "id": "manifest",
            "title": "Collaboration Manifest",
            "kind": "yaml",
            "path": "../../collaboration-manifest.yaml",
            "category": "bundle",
        },
        {
            "id": "anchor-ledger",
            "title": "Anchor Ledger",
            "kind": "yaml",
            "path": "../../covalence-domain/ANCHOR_LEDGER.yaml",
            "category": "anchors",
        },
        {
            "id": "source-inventory",
            "title": "Source Inventory",
            "kind": "json",
            "path": "../code-inventory/SOURCE_INVENTORY.json",
            "category": "provenance",
        },
    ]
    inv = load_json(BUNDLE / "assets/code-inventory/SOURCE_INVENTORY.json")
    if inv:
        items[0]["sha256_note"] = "Deck rasterized to media/deck/"
    return items


def main() -> None:
    deck_meta = rasterize_deck()
    domains = load_yaml(REG / "domains.yaml")
    morphisms = load_yaml(REG / "morphisms.yaml")
    hyperedges = load_yaml(REG / "hyperedges.yaml")
    composites = load_yaml(REG / "composite-domains.yaml")
    anchors_file = load_yaml(REG / "external-names.yaml")
    intersections = load_yaml(BUNDLE / "covalence-domain/cross-domain/intersections.yaml")
    stakeholders = load_yaml(BUNDLE / "covalence-domain/STAKEHOLDER_TABLE.v1.yaml")
    anchor_ledger = load_yaml(BUNDLE / "covalence-domain/ANCHOR_LEDGER.yaml")

    notion_pages = parse_notion_index(BUNDLE / "assets/notion-archive/NOTION_INDEX.yaml")
    corpus = load_json(BUNDLE / "assets/notion-archive/site-corpus/1.0.json")
    source_inv = load_json(BUNDLE / "assets/code-inventory/SOURCE_INVENTORY.json")

    payload = {
        "meta": {
            "title": "Covalence Ecosystem Portal",
            "channel": "djat-covalence-20260812",
            "bundle_id": "djat-covalence-genesis-20260812",
            "sdg_domain": "covalence",
            "category": domains.get("category", "Covalence"),
            "status": "ASSEMBLED",
            "north_star": "collaborative-ownership",
            "corpus_root_hash": (corpus.get("summary") or {}).get("corpus_root_hash"),
            "notion_page_count": len(notion_pages),
        },
        "website": WEBSITE_COPY,
        "mechanisms": load_mechanism_bridge(),
        "playbooks": load_usecase_index(),
        "references": load_yaml(BUNDLE / "covalence-domain/REFERENCE_CATALOG.v1.yaml"),
        "ccdp": load_ccdp_bundle(),
        "briefing": load_json(OUT / "briefing.json"),
        "pathways_briefing": load_json(OUT / "pathways-briefing.json"),
        "incident_fabric": load_json(OUT / "incident-fabric.json"),
        "prizes": load_json(OUT / "prizes-briefing.json"),
        "dupl": load_json(OUT / "dupl-briefing.json"),
        "categories": domains.get("categories") or {},
        "domains": domains.get("domains") or [],
        "morphisms": morphisms.get("morphisms") or [],
        "hyperedges": hyperedges.get("hyperedges") or [],
        "composites": composites.get("composite_domains") or [],
        "anchors": anchors_file.get("anchors") or [],
        "intersections": intersections.get("intersections") or [],
        "anchor_ledger": anchor_ledger.get("anchors") or [],
        "stakeholders": {
            "tranches": stakeholders.get("tranches") or [],
            "collaborators": stakeholders.get("collaborators") or [],
            "resources": stakeholders.get("resources") or [],
        },
        "assets": asset_catalog(deck_meta),
        "notion": {
            "entry_url": "https://app.notion.com/p/covalenceteam/Notes-Wiki-5ad57a7bec994487ace4961379e4acd1",
            "pages": notion_pages,
        },
        "code": {
            "prizes": load_yaml(BUNDLE / "assets/code-inventory/covalence-prizes.yaml"),
            "website": load_yaml(BUNDLE / "assets/code-inventory/covalence-info.yaml"),
            "inventory": source_inv,
        },
    }

    out = OUT / "data.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")

    js_body = json.dumps(payload, indent=2, ensure_ascii=False)
    js_path = OUT / "data.js"
    js_path.write_text(
        "/** Generated by tools/portal/build_portal_data.py: do not edit */\n"
        "(function (root) {\n"
        "  root.COVALENCE_PORTAL =\n"
        + "\n".join("  " + ln for ln in js_body.splitlines())
        + ";\n})(window);\n",
        encoding="utf-8",
    )
    print(
        f"wrote {out} and {js_path}: "
        f"{len(payload['domains'])} domains, "
        f"{len(payload['notion']['pages'])} notion pages, "
        f"{len(payload['assets'])} assets, "
        f"{len(payload['stakeholders']['collaborators'])} collaborators, "
        f"{len((payload.get('briefing') or {}).get('seminars') or [])} GSAI seminars, "
        f"{'pathways briefing' if payload.get('pathways_briefing') else 'no pathways briefing'}, "
        f"{'incident fabric' if payload.get('incident_fabric') else 'no incident fabric'}, "
        f"{'prizes' if payload.get('prizes') else 'no prizes'}"
    )


if __name__ == "__main__":
    main()
