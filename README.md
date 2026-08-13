# djat_x_covalence

Covalence Shared Domain Graph — extracted from the Pathways collaboration mesh.

**Channel:** `djat-covalence-20260812`  
**Bundle:** `collaboration/20260812-120000/`  
**Status:** ASSEMBLED

## Canonical source tree

All Covalence assets hash-inventoried from:

```
/Users/djathomson/Projects/Covalence/
├── covalence.info/          # Public Astro website (115 source files inventoried)
├── covalence-prizes/        # FHEVM prize contracts
├── Covalence Ownership Stakeholder CoTable for the Covalence Project.pdf
├── covalence-prizes-fhevm-main.zip
├── fheauction-main.zip
├── 2024april_experiment-main.zip
└── covalence_logo.xcf
```

## Quick start

```bash
# Regenerate source inventory (includes website + prizes)
.venv/bin/python tools/inventory/inventory_sources.py

# Build & serve ecosystem portal
.venv/bin/python tools/portal/build_portal_data.py
.venv/bin/python tools/portal/serve_portal.py
# → http://127.0.0.1:8791/assets/covalence-ecosystem-portal/

# Verify bundle hashes (when sealed)
python3 tools/collaboration-bundle/sign_bundle.py verify collaboration/20260812-120000
```

## Sister bundles

| Bundle | Relationship |
|--------|-------------|
| [djat_x_artlery](https://github.com/djat/djat_x_artlery) | Primary FHE CoTable prior art scaffold |
| [djat_x_open_earth](https://github.com/djat/djat_x_open_earth) | JDA→SPV institutional topology |
| [djat_x_offering](https://github.com/djat/djat_x_offering) | CoTable contribution registration |
| [djat_x_ptp](https://github.com/djat/djat_x_ptp) | Cross-anchoring / remergence |
| [djat_x_ember](https://github.com/djat/djat_x_ember) | Sealed Emergence proof plane |
| [djat_x_novella](https://github.com/djat/djat_x_novella) | Media Bundle / Studio / Ella (hash-linked; no merge) |

## Use-case Application Playbooks

Eighteen Ember-deployable crystals (six website use cases × three user types):
[`applications/INDEX.yaml`](applications/INDEX.yaml). Parent substrate:
[`applications/_shared/COVALENCE_APPLICATION_SUBSTRATE@v1.md`](applications/_shared/COVALENCE_APPLICATION_SUBSTRATE@v1.md).
Sidecar: [`collaboration/20260812-usecase-playbooks/`](collaboration/20260812-usecase-playbooks/).
Regenerate crystals: `.venv/bin/python tools/playbooks/generate_usecase_playbooks.py`

## Notion archive

Google blocks OAuth in Playwright-controlled browsers. Use **real Chrome** via CDP:

```bash
# 1. Open Chrome with a dedicated profile (log in to Notion / Google here)
./tools/notion-crawl/start_chrome_for_notion.sh

# 2. After Notes-Wiki loads, save session and crawl
.venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --connect-cdp --save-session --crawl

# 3. Re-crawl later without opening Chrome
.venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --crawl
```

Entry point: [Covalence Notes-Wiki](https://app.notion.com/p/covalenceteam/Notes-Wiki-5ad57a7bec994487ace4961379e4acd1)

**Archive status:** 212 pages indexed (2026-08-12). See `collaboration/20260812-120000/assets/notion-archive/NOTION_INDEX.yaml`.

## 2026-08-12 session encoding

Tonight's portal session is a parent Pathway plus child recipes under [`collaboration/20260812-session/`](collaboration/20260812-session/). Runs are `pathway-run/1.0` JSON. AquaTrees (local did:key, not TSA-witnessed) sit next to each template and run as `*.aqua.json`. Census of the catalog: 151 templates. Private GitHub snapshot: `CovalenceNetwork/covalence-collaboration`.
