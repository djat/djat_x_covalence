# Collaboration spine — Covalence SDG

## Thesis

Covalence deserves its own Shared Domain Graph namespace in the Pathways mesh —
not as a footnote inside Artlery or Open Earth, but as a first-class domain
anchoring collaborative ownership, FHE privacy, prize mechanisms, and public corpus.

The canonical standalone source tree lives at `/Users/djathomson/Projects/Covalence`:

| Repo / artifact | Role |
|---|---|
| **covalence.info** | Public Astro website — hash-inventoried (115 source files) |
| **covalence-prizes** | FHEVM prize contracts — dual hash-linked with artlery vendored copy |
| **CoTable PDF** | Stakeholder roster + seven-tranche waterfall |
| **Resources CSV** | Prior-art URL index by collaborator |
| **Experiment zips** | fheauction, april experiment, prizes-fhevm packages |

## Three planes

1. **Covalence SDG (this bundle):** vocabulary — ownership, privacy, prizes, corpus nodes
2. **Artlery CDG:** operational scaffold — dynamic cap table built on Covalence prior art
3. **Open Earth / Ember:** institutional topology + sealed emergence proof plane

## Cross-anchoring & remergence (PTP)

Hash-linked anchors in `covalence-domain/ANCHOR_LEDGER.yaml` enable downstream
remergence via `Pattern.Peering.AnchorRemerge`:

- **Artlery → Covalence:** when FHE substrate or appreciation corpus updates
- **Offering → Covalence:** CoTable contribution registrations flow back to roster
- **Notion crawl → Covalence:** periodic corpus refresh updates `notion_knowledge_base` index
- **Website updates → Covalence:** re-run `inventory_sources.py` on covalence.info HEAD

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
