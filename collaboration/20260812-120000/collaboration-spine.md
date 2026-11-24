# Collaboration spine — Covalence SDG

## Thesis

Covalence deserves its own Shared Domain Graph namespace in the Pathways mesh —
not as a footnote inside Artlery or Open Earth, but as a first-class domain
anchoring collaborative ownership, FHE privacy, prize mechanisms, and public corpus.

The canonical standalone source tree lives at `/Users/djathomson/Projects/Covalence`:

| Repo / artifact | Role |
|---|---|
| **covalence.info** | Public Astro website — hash-inventoried (115 source files) |
| **covalence-prizes** | FHEVM prize contracts — inventory here; Artlery `Covalence/` is a historical vendored snapshot |
| **CoTable PDF** | Stakeholder roster + seven-tranche waterfall |
| **Resources CSV** | Prior-art URL index by collaborator |
| **Experiment zips** | fheauction, april experiment, prizes-fhevm packages |

## Three planes

1. **Covalence SDG (this bundle):** vocabulary — ownership, privacy, prizes, corpus nodes (canonical index)
2. **Artlery CDG:** sibling-domain apply-site — dynamic cap table, DynamicMechanism, MI mirror; re-integrates this SDG by hash-link (`covalence_sdg_bridge`)
3. **Open Earth / Ember:** institutional topology + sealed emergence proof plane

## Cross-anchoring & remergence (PTP)

Hash-linked anchors in `covalence-domain/ANCHOR_LEDGER.yaml` enable downstream
remergence via `Pattern.Peering.AnchorRemerge`:

- **Artlery ↔ Covalence:** sibling reintegration (Artlery `covalence_sdg_bridge` + this bundle's `artlery-covalence-bridge`); FHE substrate / appreciation updates flow by hash-link, not copy
- **Offering → Covalence:** CoTable contribution registrations flow back to roster
- **Notion crawl → Covalence:** periodic corpus refresh updates `notion_knowledge_base` index
- **Website updates → Covalence:** re-run `inventory_sources.py` on covalence.info HEAD
- **Tesseract Village → Covalence:** metric perpetuals are the first reference for the local library entry `perpetual`. The public Mechanism Institute mirror stays 128 slugs.
- **Flow Funding → Covalence:** seven consent-first funding mechanisms are owned in `djat-flow-funding-20261005` and cross-registered here via `sidecars/flow-funding-mechanisms.v1.yaml` (`first_reference_implementation`). They appear as `local_entries` in `applications/INDEX.yaml`; the 128-mirror index is not extended.
- **Mechanism Institute → Covalence:** this bundle holds the authoritative offline mirror of the 128-mechanism library at `assets/mechanism-institute-mirror` (origin mechanism.institute, attributed not owned). The Artlery `djat-artlery-20260717` copy is a downstream snapshot. See `assets/mechanism-institute-mirror/MIRROR_PROVENANCE.md`.

## Notion archive (completed)

Full-workspace crawl from [Notes-Wiki](https://app.notion.com/p/covalenceteam/Notes-Wiki-5ad57a7bec994487ace4961379e4acd1)
via real Chrome CDP — **212 pages**, 0 errors, 2s inter-page delay.

- Index: `assets/notion-archive/NOTION_INDEX.yaml`
- Corpus hash: `cfe8c3e8ec5c446e823169aebda2df992ec1a68f78079ace3df6071b9a1dc584`
- Re-crawl: `.venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --crawl`

## Boundaries

- No endorsement implied for Martin Wainstein diagram or any external steward
- No private compensation data in STAKEHOLDER_TABLE
- No Notion block text in hypergraph registry YAML
