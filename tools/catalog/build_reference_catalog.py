#!/usr/bin/env python3
"""Build a catalog of outbound links from the Notion archive + Covalence Resources CSV."""
from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse, urlunparse

import yaml

ROOT = Path(__file__).resolve().parents[2]
BUNDLE = ROOT / "collaboration/20260812-120000"
NOTION = BUNDLE / "assets/notion-archive"
CSV_PATH = BUNDLE / "assets/reference/Covalence Resources - Sheet1.csv"
OUT_YAML = BUNDLE / "covalence-domain/REFERENCE_CATALOG.v1.yaml"
OUT_JSON = BUNDLE / "assets/covalence-ecosystem-portal/reference-catalog.json"

URL_RE = re.compile(r"https?://[^\s\)\]\>\"',]+", re.I)
HEX32 = re.compile(r"[0-9a-f]{32}", re.I)

KIND_ORDER = ["prototype", "project", "concept", "media", "workspace", "infra"]


def norm_url(u: str) -> str:
    u = u.strip().rstrip(".,);]").replace("&amp;", "&")
    p = urlparse(u)
    host = (p.netloc or "").lower()
    if host.startswith("www."):
        host = host[4:]
    if host == "en.m.wikipedia.org":
        host = "en.wikipedia.org"
    if host == "x.com":
        host = "twitter.com"
    path = p.path or ""
    if path == "/" or path.endswith("/"):
        path = path.rstrip("/")
    query = ""
    if "github.com" in host:
        parts = [x for x in path.strip("/").split("/") if x]
        if len(parts) >= 2:
            path = f"/{parts[0]}/{parts[1]}"
    elif host == "youtu.be":
        path = "/" + path.strip("/").split("/")[0][:11]
    elif host == "youtube.com":
        qs = dict(kv.split("=", 1) for kv in p.query.split("&") if "=" in kv)
        if qs.get("v"):
            path, query = "/watch", f"v={qs['v']}"
    if p.scheme.lower() not in ("http", "https"):
        return ""
    return urlunparse(("https", host, path, "", query, ""))


def host_of(u: str) -> str:
    h = urlparse(u).netloc.lower()
    return h[4:] if h.startswith("www.") else h


def page_id_from_href(href: str) -> str | None:
    compact = href.replace("-", "")
    matches = HEX32.findall(compact)
    return matches[-1].lower() if matches else None


def clean_title(t: str) -> str:
    return re.sub(r"^\(9\+\)\s*", "", t or "").strip()


def label_from_url(u: str) -> str:
    p = urlparse(u)
    host = host_of(u)
    path = unquote(p.path.strip("/"))
    if "github.com" in host:
        parts = [x for x in path.split("/") if x]
        if len(parts) >= 2:
            return f"{parts[0]}/{parts[1]}"
        return host
    if host in ("youtu.be", "youtube.com"):
        if host == "youtu.be":
            return f"YouTube {path[:11]}"
        q = {kv.split("=")[0]: kv.split("=")[1] for kv in (p.query.split("&") if p.query else []) if "=" in kv}
        return f"YouTube {q.get('v') or path.split('/')[-1] or 'video'}"
    if "wikipedia.org" in host:
        return path.split("/")[-1].replace("_", " ") or "Wikipedia"
    if "arxiv.org" in host:
        return f"arXiv {path.split('/')[-1]}"
    if host == "docs.google.com":
        kind = "Sheet" if "/spreadsheets/" in p.path else "Doc" if "/document/" in p.path else "Drive"
        return f"Google {kind}"
    if not path:
        return host
    last = path.split("/")[-1].replace("-", " ").replace("_", " ")
    if last.lower() in {"edit", "posts", "article", "watch", "playlist", "status"}:
        return host
    return last[:72] if last else host


def classify(url: str) -> tuple[str, str]:
    h = host_of(url)
    path = urlparse(url).path.lower()
    blob = f"{h} {path}"

    if "notion.so" in h or "notion.com" in h:
        return "workspace", "Notion workspace"
    if h in {"docs.google.com", "drive.google.com", "coda.io"} or "typeform.com" in h:
        return "project", "Working docs"
    if h in {"youtu.be", "youtube.com"}:
        return "media", "Talks & video"
    if path.endswith(".pdf") or h.endswith("arxiv.org") or "usenix.org" in h or "vub.ac.be" in h:
        return "concept", "Papers & essays"
    if "wikipedia.org" in h or "medium.com" in h or "fastcompany.com" in h or "a16zcrypto.com" in h:
        return "concept", "Papers & essays"
    if "github.com" in h:
        return "prototype", "Code prototypes"
    if any(x in h for x in ("zama.ai", "fhe.org", "fhenix", "minaprotocol", "risc0", "litprotocol", "zksync", "arbitrum.io", "aztec.network")):
        return "project", "Privacy & FHE substrate"
    if any(x in h for x in ("covalence.info", "covalence.space", "covalencenetwork", "horizonevents.info")):
        return "project", "Covalence products"
    if any(x in h for x in ("koii.network", "idriss.xyz", "jokerace.xyz", "reflexer.finance", "reserve.org", "villages.io", "thedapplist.com", "beem.xyz", "stablecredit.io", "mutualcredit.services", "valence.zone")):
        return "project", "Peer protocols & products"
    if "pulley.com" in h or "carta.com" in h:
        return "project", "Cap table tools"
    if "irs.gov" in h or "sftaxcounsel.com" in h:
        return "concept", "Legal & tax"
    if h in {"twitter.com", "x.com"}:
        return "media", "Social posts"
    if "ethereum.foundation" in h or "utbciii.com" in h or "ai4institutions.com" in h:
        return "project", "Grants & events"
    if "rust-lang.org" in h or "chat.openai.com" in h:
        return "infra", "Tooling"
    if "informal.systems" in h:
        return "concept", "Papers & essays"
    if "spark.litprotocol.com" in h:
        return "concept", "Papers & essays"
    if h in {"lu.ma", "calendly.com"} or "utbciii.com" in h:
        return "project", "Grants & events"
    if "clerky.com" in h:
        return "concept", "Legal & tax"
    if h in {"djat.eco", "pathways.studio"}:
        return "project", "Sister bundles"
    if h in {"cip.org", "snapshot.box", "snapshot.org"}:
        return "project", "Peer protocols & products"
    if h in {"ironfish.network", "aztec.network"}:
        return "project", "Privacy & FHE substrate"
    if h in {"whimsical.com", "app.pitch.com"}:
        return "project", "Working docs"
    if "doi.org" in h or "researchgate.net" in h or "springer.com" in h or "law.mit.edu" in h:
        return "concept", "Papers & essays"
    if h in {"bsky.app"}:
        return "media", "Social posts"
    return "concept", "Other references"


def classify_page(title: str) -> str:
    t = title.lower()
    if any(k in t for k in ("prototype", "poc", "fhevm", "claims prototype", "film3")):
        return "prototype"
    if any(k in t for k in ("covalence prizes", "covalence lens", "soroban", "covalence.info", "grant", "opendatahack", "mutual credit")):
        return "project"
    if any(k in t for k in ("sync", "1:1", "standby", "archive", "crm", "weekly")):
        return "workspace"
    return "concept"


def parse_csv() -> list[dict]:
    rows = []
    pending_origin = ""
    for i, line in enumerate(CSV_PATH.read_text(encoding="utf-8").splitlines()):
        if i < 2:
            continue
        urls = URL_RE.findall(line)
        # origin is last non-url field
        fields = [p.strip().strip('"') for p in line.split(",")]
        non_url = [p for p in fields if p and not p.lower().startswith("http") and "http" not in p.lower()]
        origin = non_url[-1] if non_url else ""
        if urls:
            for u in urls:
                rows.append({"url": u, "origin": origin or pending_origin})
            pending_origin = ""
        elif origin:
            pending_origin = origin
    return rows


def load_index() -> dict[str, dict]:
    idx = yaml.safe_load((NOTION / "NOTION_INDEX.yaml").read_text())
    out = {}
    for p in idx["pages"]:
        pid = p["page_id"].replace("-", "").lower()
        out[pid] = {**p, "title_clean": clean_title(p.get("title") or "")}
    return out


def main() -> None:
    pages_meta = load_index()
    csv_rows = parse_csv()

    notion_mentions: list[dict] = []
    internal: list[dict] = []

    for blocks_path in sorted((NOTION / "pages").glob("*/blocks.json")):
        page_id = blocks_path.parent.name.replace("-", "").lower()
        meta = pages_meta.get(page_id) or {}
        title = meta.get("title_clean") or meta.get("title") or page_id
        data = json.loads(blocks_path.read_text())
        seen = set()
        hrefs = list(data.get("link_hrefs") or [])
        for b in data.get("blocks") or []:
            text = b.get("text") or ""
            hrefs.extend(URL_RE.findall(text))
        for href in hrefs:
            if not isinstance(href, str):
                continue
            if href.startswith("/p/") or "notion.so" in href or "notion.com" in href:
                tgt = page_id_from_href(href)
                if tgt:
                    internal.append({"from_id": page_id, "from_title": title, "to_id": tgt})
                continue
            if not href.startswith("http"):
                continue
            nu = norm_url(href)
            if not nu or nu in seen:
                continue
            seen.add(nu)
            notion_mentions.append(
                {"url": href, "norm": nu, "page_id": page_id, "page_title": title}
            )

    agg: dict[str, dict] = {}

    def add(url: str, source: str, *, origin: str = "", page_id: str = "", page_title: str = "") -> None:
        nu = norm_url(url)
        if not nu:
            return
        rec = agg.setdefault(
            nu,
            {
                "url": nu,
                "host": host_of(nu),
                "sources": set(),
                "origins": set(),
                "pages": [],
                "page_ids": set(),
            },
        )
        rec["sources"].add(source)
        if origin:
            rec["origins"].add(origin.strip())
        if page_id and page_id not in rec["page_ids"]:
            rec["page_ids"].add(page_id)
            rec["pages"].append({"id": page_id, "title": page_title})

    for r in csv_rows:
        add(r["url"], "resources_csv", origin=r["origin"])
    for h in notion_mentions:
        add(h["url"], "notion", page_id=h["page_id"], page_title=h["page_title"])

    items = []
    for nu, rec in agg.items():
        kind, cluster = classify(nu)
        items.append(
            {
                "url": nu,
                "label": label_from_url(nu),
                "host": rec["host"],
                "kind": kind,
                "cluster": cluster,
                "sources": sorted(rec["sources"]),
                "origins": sorted(rec["origins"]),
                "cited_on": rec["pages"],
                "citation_count": len(rec["pages"]),
            }
        )
    items.sort(key=lambda x: (-x["citation_count"], x["cluster"], x["label"].lower()))

    inbound: Counter[str] = Counter()
    for e in internal:
        inbound[e["to_id"]] += 1
    NAV_CHROME = {
        "notes, wiki",
        "standby",
        "crm",
        "blog",
        "org admin",
        "new page",
        "@december 13, 2024",
        "mediastakehodlr - arbitrum stylus sprint application",
        "archive",
        "public",
    }
    hubs = []
    for pid, n in inbound.most_common(80):
        meta = pages_meta.get(pid)
        if not meta:
            continue
        title = meta["title_clean"]
        if title.lower() in NAV_CHROME or n >= 100:
            continue
        hubs.append(
            {
                "page_id": pid,
                "title": title,
                "kind": classify_page(title),
                "inbound": n,
                "notion_url": meta.get("url"),
            }
        )
        if len(hubs) >= 20:
            break

    notion_nodes = []
    for pid, meta in pages_meta.items():
        title = meta["title_clean"]
        kind = classify_page(title)
        if kind == "workspace":
            continue
        notion_nodes.append(
            {
                "page_id": pid,
                "title": title,
                "kind": kind,
                "inbound": inbound.get(pid, 0),
                "block_count": meta.get("block_count"),
                "notion_url": meta.get("url"),
            }
        )
    notion_nodes.sort(key=lambda x: (-x["inbound"], x["title"].lower()))

    catalog = {
        "catalog_version": "1.0",
        "generated_from": [
            "assets/notion-archive (212 pages, link_hrefs + block text)",
            "assets/reference/Covalence Resources - Sheet1.csv",
        ],
        "merge_policy": "hash_linked_cross_reference_only",
        "counts": {
            "csv_rows": len(csv_rows),
            "notion_external_mentions": len(notion_mentions),
            "unique_external": len(items),
            "notion_internal_links": len(internal),
            "notion_pages": len(pages_meta),
            "overlap": len(
                [
                    i
                    for i in items
                    if "resources_csv" in i["sources"] and "notion" in i["sources"]
                ]
            ),
            "kinds": dict(Counter(i["kind"] for i in items)),
            "clusters": dict(Counter(i["cluster"] for i in items)),
        },
        "csv_origins": dict(Counter(r["origin"] or "(unattributed)" for r in csv_rows)),
        "items": items,
        "notion_hubs": hubs,
        "notion_named_nodes": notion_nodes,
    }

    OUT_YAML.parent.mkdir(parents=True, exist_ok=True)
    OUT_YAML.write_text(yaml.safe_dump(catalog, sort_keys=False, allow_unicode=True, width=120))
    OUT_JSON.write_text(json.dumps(catalog, indent=2))
    print(f"wrote {OUT_YAML}")
    print(f"wrote {OUT_JSON}")
    print("unique_external", len(items), "kinds", catalog["counts"]["kinds"])
    print("clusters", catalog["counts"]["clusters"])
    print("internal", len(internal), "hubs", len(hubs))
    print("csv origins", catalog["csv_origins"])


if __name__ == "__main__":
    main()
