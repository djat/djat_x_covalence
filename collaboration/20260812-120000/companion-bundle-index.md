# Companion bundle index — Covalence SDG

**Channel:** `djat-covalence-20260812`  
**Status:** ASSEMBLED  
**Bundle root:** `collaboration/20260812-120000`

## Read order

| # | Artifact | Purpose |
|---|----------|---------|
| 1 | [collaboration-spine.md](collaboration-spine.md) | Thesis and three-plane model |
| 2 | [collaboration-manifest.yaml](collaboration-manifest.yaml) | Machine index |
| 3 | [STAKEHOLDER_TABLE.v1.yaml](covalence-domain/STAKEHOLDER_TABLE.v1.yaml) | CoTable roster + resources |
| 4 | [ATTRIBUTION_LEDGER.v1.md](covalence-ownership/ATTRIBUTION_LEDGER.v1.md) | Full collaborator attribution |
| 5 | [SOURCE_INVENTORY.yaml](assets/code-inventory/SOURCE_INVENTORY.yaml) | Standalone Covalence tree hashes |
| 6 | [covalence-info.yaml](assets/code-inventory/covalence-info.yaml) | **Website source inventory** |
| 7 | [covalence-prizes.yaml](assets/code-inventory/covalence-prizes.yaml) | Prizes contract inventory |
| 8 | [ANCHOR_LEDGER.yaml](covalence-domain/ANCHOR_LEDGER.yaml) | Cross-graph hash links |
| 9 | [Covalence Ecosystem Portal](assets/covalence-ecosystem-portal/index.html) | **Interactive SDG portal** - hypergraph, deck, assets, stakeholders, Notion viewer, GSAI briefing |
| 10 | [portal data.json](assets/covalence-ecosystem-portal/data.json) | Generated registry mirror |
| 11 | [GSAI briefing](assets/covalence-ecosystem-portal/briefing.json) | Orpheus / Horizon Omega / collaboration-layer briefing (portal tab **GSAI**) |
| 12 | [Pathways briefing](assets/covalence-ecosystem-portal/pathways-briefing.json) | Playbook construction, PTP, TEE sovereign subprocessor, Sealed Emergence × Prizes FHE (portal tab **Pathways**) |

## Sidecar pointers

| Sidecar | Target |
|---------|--------|
| [covalence-standalone-source.v1.yaml](sidecars/covalence-standalone-source.v1.yaml) | `/Users/djathomson/Projects/Covalence` |
| [covalence-info-website.v1.yaml](sidecars/covalence-info-website.v1.yaml) | covalence.info website |
| [artlery-covalence-bridge.v1.yaml](sidecars/artlery-covalence-bridge.v1.yaml) | djat_x_artlery sibling apply-site (reciprocal: Artlery `covalence-sister-bridge.md` + `covalence-asset-crosswalk.yaml`) |
| [open-earth-topology.v1.yaml](sidecars/open-earth-topology.v1.yaml) | JDA→SPV diagram |
| [ccdp-playbook.v1.yaml](sidecars/ccdp-playbook.v1.yaml) | CCDP sibling bundle (`collaboration/20260812-ccdp`) — Gasking, Thomson, Velez |
| [coop-guidance-aef.v1.yaml](sidecars/coop-guidance-aef.v1.yaml) | AEF genesis cooperative legal guidance (KPMG/Orrick/upside.coop SEC paper pin); CCDP synergy in crosswalk |
| [tesseract-metric-perpetual.v1.yaml](sidecars/tesseract-metric-perpetual.v1.yaml) | Tesseract Cooperative metric perpetuals: first reference for the MI perpetuals (perps) gap |
| [flow-funding-mechanisms.v1.yaml](sidecars/flow-funding-mechanisms.v1.yaml) | Flow Funding consent-first mechanisms: first reference for seven owned extensions (hash-link to `djat-flow-funding-20261005`) |
| [taurus-ecosmart-whisper-valley.v1.yaml](sidecars/taurus-ecosmart-whisper-valley.v1.yaml) | Taurus Whisper Valley / EcoSmart deck (April 2018), primary source for the community asset finance mechanisms; site snapshot in `covalence-domain/REFERENCE_SNAPSHOTS.v1.yaml` |
| [cemt-reference.v1.yaml](sidecars/cemt-reference.v1.yaml) | Community Equity Mutual Treasury concept paper: lineage for asset registration, insurance pool, cross-asset priority (originator to confirm) |

## Sister bundle — CCDP

| Artifact | Path |
|----------|------|
| CCDP Application Playbook | [`../20260812-ccdp/`](../20260812-ccdp/) |
| Authors (equal credit) | Linc Gasking · David Thomson · Natalia Velez · Orpheus Lummis |
| Portal tab | **CCDP** in ecosystem portal |

## Sister bundle — AEF cooperative legal guidance

| Artifact | Path |
|----------|------|
| Mesh index | [COOPERATIVE_OWNERSHIP_PAPER_PATHWAYS_MESH.md](COOPERATIVE_OWNERSHIP_PAPER_PATHWAYS_MESH.md) |
| Distri leverage report | [SEC_COOPERATIVE_OWNERSHIP_PAPER_LEVERAGE_IN_DISTRI.md](SEC_COOPERATIVE_OWNERSHIP_PAPER_LEVERAGE_IN_DISTRI.md) |
| Anchor report | [COOPERATIVE_LEGAL_GUIDANCE_COVALENCE_ANCHOR_REPORT.md](COOPERATIVE_LEGAL_GUIDANCE_COVALENCE_ANCHOR_REPORT.md) |
| Peer bundle | `pathways_x_aef` / `collaboration/20261101-aef-genesis` (channel `djat-aef-20261101`) |
| SEC submission | [Crypto Task Force written input (2025-04-30)](https://www.sec.gov/about/crypto-task-force/written-submission/ctf-written-input-cooperatives-ownership-model-digital-networks-orrick-kpmg-upside-coop-043025) |
| Covalence synergy | `coop.subchapter_t` → `Covalence.Valuation.CCDP@v1` in AEF `coop-guidance-to-ecosystem.v1.yaml` |

## Source code repos (hash-linked, not copied)

| Repo | Local path | Inventory |
|------|-----------|-----------|
| covalence-prizes | `/Users/djathomson/Projects/Covalence/covalence-prizes` | [covalence-prizes.yaml](assets/code-inventory/covalence-prizes.yaml) |
| covalence.info | `/Users/djathomson/Projects/Covalence/covalence.info` | [covalence-info.yaml](assets/code-inventory/covalence-info.yaml) |

## Reference assets (in bundle)

- `assets/reference/Covalence Ownership Stakeholder CoTable for the Covalence Project.pdf`
- `assets/reference/Covalence Resources - Sheet1.csv`
- `assets/reference/covalence-ecosystem-jda-spv-flow.png`

## Pending

- Bundle seal (Ed25519) after review

## Notion archive (completed 2026-08-12)

- **212 pages** crawled from `covalenceteam` workspace, **0 errors**
- Index: [NOTION_INDEX.yaml](assets/notion-archive/NOTION_INDEX.yaml)
- Corpus: [site-corpus/1.0.json](assets/notion-archive/site-corpus/1.0.json)
- Corpus root hash: `cfe8c3e8ec5c446e823169aebda2df992ec1a68f78079ace3df6071b9a1dc584`
- Block text in `pages/*/blocks.json` — **not encoded in SDG nodes**
