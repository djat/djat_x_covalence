# Collaborative ownership, without an owner

Covalence is a toolkit for collaborative ownership: valuation mechanisms that turn contribution into a living cap table. The algorithms were thought through before a contract ever shipped. Shapley values and Harsanyi dividends ask what each person uniquely added. Nash bargaining and VCG auctions ask what a fair split looks like when true rates will not, or cannot, be spoken. CCDP takes that further: KL surprise against a role baseline, then Bayesian adjustment from peer review and qualitative signal. Fully homomorphic encryption is how those mechanisms still run when the inputs themselves stay sealed.

The showcase asset is Covalence Prizes: PrizeManager, PrizeContract, and a StrategyRegistry that plugs allocation in as a mechanism rather than a one-off split. CoTable, the Mechanism Institute palette, and the eighteen use-case playbooks are that same question, composed.

This repository is the collaboration-layer workbench behind that thesis: a Shared Domain Graph, the Application Playbook crystals, and the **Covalence Ecosystem Portal**. Channel `djat-covalence-20260812`. Status **ASSEMBLED**. North star: collaborative ownership.

**Honesty.** This workbench encodes architecture and method. It does not claim Horizon Omega, AAIS, FINOS, Lit, Ember, Zama, or Mechanism Institute endorsement. It is not a live TEE, not the live CAIM API, not a deployed `ANALYSIS_ID`, not class A/B training, and not FHE-in-TEE. Covalence FHE prizes prove that a private payout was computed correctly; they do not prove that a conversation with an AI cannot go catastrophically wrong.

## Humans are the loop

The portal is a collaboration-layer briefing: GSAI, incident fabric, prizes, pathways. Humans stay in the loop. Cloudflare Pages serves it at the URL below (root redirects into the portal). The site is not indexed.

Live: [https://covalence-ecosystem-portal.pages.dev/](https://covalence-ecosystem-portal.pages.dev/)

Local:

```bash
.venv/bin/python tools/portal/build_portal_data.py
.venv/bin/python tools/portal/serve_portal.py
# http://127.0.0.1:8791/assets/covalence-ecosystem-portal/
```

JSON and generated JS come from `build_portal_data.py`. The HTML is the hand-edited surface. Pack and deploy (Functions stay beside `dist`, not inside it):

```bash
.venv/bin/python tools/portal/pack_cf_pages.py
cd tools/portal/cf-pages && CI=true npx wrangler pages deploy dist --project-name covalence-ecosystem-portal --commit-dirty=true
```

## What the portal ships

Nine top tabs. Hash aliases still work (`#history` → History, `#graph` → History → Map, `#prizes`, `#fabric`, and so on).

### Overview

Collaborative ownership, without an owner. Stats for SDG domains, collaborators, Mechanism Institute slugs, the eighteen playbooks, reference URLs, and indexed assets. The six website use cases (cap table, music and movies, open source, fund accounting, open datasets, DAOs) open into their crystals.

### GSAI

Guarantees for the collaboration layer. GSAI (Horizon Omega) asks for quantitative certificates that an AI satisfies a safety spec relative to a world model. This stack asks for quantitative certificates that humans and AIs collaborated under a pinned procedure, a privacy floor, and a governed update, and that those certificates survive the next change.

The Pathways categorical domain substrate is how the collaboration-layer world stays typed and evolvable: Shared Domain Graphs, pathway triples, and sealed bundles as cryptographic context, grown by hash-linked emergence rather than by merging trees. Same family of ambition; different object of proof. The tab carries an Orpheus-forwardable invitation for cooperative model training on Ember, provenanced with Pathways. The letter is not sent until Orpheus sends it.

### Fabric

Honor a private incident into the collaboration bundle it emerged from. Nobody sees raw logs. The tab sits next to GSAI because Horizon Omega already runs a public Canadian AI incident observatory (CAIM) and a seminar series that asks for quantitative safety certificates. GSAI currently treats the humans, labs, and tools around the model as social infrastructure. This fabric is the missing proof object for that layer.

Default subtab is **Why this is here**, then community, CAIM, GSAI, the honor loop, the local tabletop, and the pins. Ember ships `Ember.Analysis.IncidentHonor@v1` and the CALM flow as a sidecar (sealed `20260807` is not mutated). The hypergraph ships a CrossBundleAnchor sidecar (sealed `20260716` is not mutated). EXP-CALM-2: PASS on the tabletop package. CAIM is cited as context, not bound as a live API.

### Prizes

Contribution in. Sealed valuation. Allocation as a plug-in. Distribution out. Loop: Open → Seal inputs → Value → Plug strategy → Pay. Subtabs: flow, contracts, compose, inventory. Orpheus, primary technical credit. This tab encodes the product loop and the hash-linked contract inventory. It is not a live fhEVM deployment from this portal.

### Pathways

A cooperative human modeling tool for the world. People, together, name and govern the world they are actually operating in: typed domains, versioned procedures, and cryptographically anchored context. A Pathway is not a chat message, not a single model call, and not a goal. It is the recipe. A PathwayRun is one attested execution of that recipe.

The DSL (grammar, semantics, types, runtime, composition, canonical YAML surface), identity triples, autonomy bands, boundary classes, Application Playbooks, Pathways Trusted Peering, and how a TEE can run the one computation that needs two private corpora as nobody's agent. Sealed Emergence and FHE are complementary: the enclave proves what procedure compared which sealed trees; the chain proves which encrypted evaluation produced which payout. Neither primitive pretends to be the other. Fine-tune on sealed peer corpora inside a TEE is not implemented.

### Playbooks

Eighteen Ember-deployable crystals: six Covalence.info use cases, three user types each. The person who has to live with the split, not a generic admin. Each book is a narrative that is also a deterministic build spec. `Covalence.Mechanism.Compose@v1` must refuse listed anti-patterns. No Mechanism Institute library prose is copied; slugs are hash-linked through the Artlery mirror.

Generator: `.venv/bin/python tools/playbooks/generate_usecase_playbooks.py` reading [`applications/INDEX.yaml`](applications/INDEX.yaml). Parent: [`applications/_shared/COVALENCE_APPLICATION_SUBSTRATE@v1.md`](applications/_shared/COVALENCE_APPLICATION_SUBSTRATE@v1.md).

### CCDP

Collaborative Contribution Distribution Protocol: role baselines, KL surprise, Bayesian adjustment, allocation weights composable with CoTable tranches and prize strategies. Equal credit: Linc Gasking · David Thomson · Natalia Velez · Orpheus Lummis. Source of truth: [`collaboration/20260812-ccdp/application-playbooks/playbook-manifest.yaml`](collaboration/20260812-ccdp/application-playbooks/playbook-manifest.yaml).

### Mechanisms

Search and combinability against the Mechanism Institute palette. Compose a purpose recipe. Bind it to a playbook. Silent misapplication is a defect, not a feature.

### History

Deck, assets, stakeholders, Notion workspace archive (212 pages), code inventory, references, and the Shared Domain Graph map. Hash-linked sister bundles stay pins, not merges.

## Catalog, session, Aqua

The catalog is 151 Pathway templates across the eighteen crystals, CCDP, and this session. Census: [`collaboration/20260812-session/pathways-census.yaml`](collaboration/20260812-session/pathways-census.yaml).

The 2026-08-12 portal session is itself a parent recipe, `Covalence.Session.DevelopPortal@v1`, with child Pathways and PathwayRuns under [`collaboration/20260812-session/`](collaboration/20260812-session/). AquaTrees (Aqua Protocol v3.2, local did:key, not TSA-witnessed, not on-chain) sit next to templates and runs as `*.aqua.json`. Index: [`collaboration/20260812-session/aqua-trees-index.yaml`](collaboration/20260812-session/aqua-trees-index.yaml). Signing key stays in `keys/` and is gitignored.

**Authoritative Git (same history on both; push both when you publish):**

- **Organization (Covalence Network)** — [CovalenceNetwork/covalence-collaboration](https://github.com/CovalenceNetwork/covalence-collaboration) (`origin`, default upstream for this worktree).
- **Personal private mirror** — [djat/djat_x_covalence](https://github.com/djat/djat_x_covalence) (`personal`).

Re-census / re-aquafy:

```bash
.venv/bin/python tools/session/census_pathways.py
cd tools/aqua && npm install && node make_aqua_trees.js
```

## Local inventory and Notion

```bash
.venv/bin/python tools/inventory/inventory_sources.py
python3 tools/collaboration-bundle/sign_bundle.py verify collaboration/20260812-120000
```

Google blocks OAuth in Playwright-controlled browsers. Use real Chrome via CDP:

```bash
./tools/notion-crawl/start_chrome_for_notion.sh
.venv/bin/python tools/notion-crawl/crawl_notion_workspace.py --connect-cdp --save-session --crawl
```

Entry: [Covalence Notes-Wiki](https://app.notion.com/p/covalenceteam/Notes-Wiki-5ad57a7bec994487ace4961379e4acd1). Auth stays out of git.

## Sister bundles

Hash-linked only. No repo merge.

| Bundle | Relationship |
|--------|-------------|
| [djat_x_artlery](https://github.com/djat/djat_x_artlery) | Primary FHE CoTable prior art; Mechanism Institute mirror |
| [djat_x_ember](https://github.com/djat/djat_x_ember) | Sealed Emergence proof plane; incident-honor tabletop sidecar |
| [djat_x_ptp](https://github.com/djat/djat_x_ptp) | Cross-anchoring / remergence |
| [djat_x_novella](https://github.com/djat/djat_x_novella) | Media Bundle / Studio / Ella |
| [djat_x_open_earth](https://github.com/djat/djat_x_open_earth) | JDA→SPV institutional topology |
| [djat_x_offering](https://github.com/djat/djat_x_offering) | CoTable contribution registration |
| [pathways_x_aef](https://github.com/djat/pathways_x_aef) | Cooperative legal guidance (SEC paper pin); CCDP synergy in crosswalk |
| poc_shared_domain_hypergraph | Categorical SDG; incident fabric pins; sealed July bundle untouched |
