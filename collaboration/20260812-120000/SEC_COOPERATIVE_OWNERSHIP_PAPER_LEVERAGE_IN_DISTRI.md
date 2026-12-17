# SEC Cooperative Ownership Paper: Leverage in Distri

**Covalence edition:** Published in `djat_x_covalence` / `collaboration/20260812-120000` for SDG mesh discovery. **Pathways mirror:** [djat_x_pathways](https://github.com/djat/djat_x_pathways/blob/main/collaboration/20261027-090000/reports/SEC_COOPERATIVE_OWNERSHIP_PAPER_LEVERAGE_IN_DISTRI.md). **Authoring workspace:** `pathways_x_distri`. Mesh index: [COOPERATIVE_OWNERSHIP_PAPER_PATHWAYS_MESH.md](./COOPERATIVE_OWNERSHIP_PAPER_PATHWAYS_MESH.md). Covalence anchor: [COOPERATIVE_LEGAL_GUIDANCE_COVALENCE_ANCHOR_REPORT.md](./COOPERATIVE_LEGAL_GUIDANCE_COVALENCE_ANCHOR_REPORT.md) · [sidecars/coop-guidance-aef.v1.yaml](./sidecars/coop-guidance-aef.v1.yaml).

**Prepared for:** Distri stewards, AEF Cooperation participants, and partner diligence  
**Date:** 2026-12-17  
**Report type:** Executive inventory and leverage map (unsigned draft)  
**Scope:** How the SEC-hosted KPMG/Orrick/upside.coop cooperative ownership written submission is used across `pathways_x_distri`, sibling `pathways_x_aef`, and the public distri.media site  
**Audience:** Readers who know Distri and AEF; newcomers can follow links below  
**Status:** Descriptive only. Not legal, tax, or securities advice.

## 1. Executive summary

The asset at issue is **Cooperatives: An Ownership Model for Digital Networks** (KPMG, Orrick, upside.coop, January 17, 2023), published by the U.S. Securities and Exchange Commission Crypto Task Force as a **written submission** on April 30, 2025:

[SEC Crypto Task Force written submission](https://www.sec.gov/about/crypto-task-force/written-submission/ctf-written-input-cooperatives-ownership-model-digital-networks-orrick-kpmg-upside-coop-043025)

That paper offers a **structural blueprint**, not a statute or SEC policy: keep productive assets in a **parent company**, form a **user-owned cooperative**, place the cooperative on the **parent cap table**, and operate **patronage** (surplus sharing by recorded participation) under governing documents and counsel.

**Distri** (`pathways_x_distri`) uses the paper as **co-design architecture and public narrative**. It does **not** implement cooperative law, admit members, or issue patronage units. The operational bridge from the paper’s “scoring algorithm using variables other than currency” to software is **PathwayRun evidence**, **CCDP** valuation, and the **Collaborative Contribution Valuation Workspace (CCVW)**, with a designed handoff to **IRL.Coop**’s contribution ledger. Those layers live partly in the sibling AEF genesis bundle (`pathways_x_aef`, channel `djat-aef-20261101`), which **pins** the PDF and **encodes** provisions for tooling.

**Neo Studio** (`neo/` in this repo) contains **no** direct references to the paper. Product code ships editorial runs and attestation; cooperative leverage is at the **distribution, website, and collaboration** layers.

## 2. What the asset is

| Field | Value |
| --- | --- |
| Authors | KPMG, Orrick, upside.coop |
| Paper date | January 17, 2023 |
| SEC publication | April 30, 2025 (written input to the Crypto Task Force) |
| Canonical SEC URL | [submission page](https://www.sec.gov/about/crypto-task-force/written-submission/ctf-written-input-cooperatives-ownership-model-digital-networks-orrick-kpmg-upside-coop-043025) |
| SEC direct PDF | `https://www.sec.gov/files/ctf-written-input-cooperatives-ownership-model-digital-networks-orrick-kpmg-upside-coop-043025.pdf` |
| Pinned copy (AEF) | `pathways_x_aef/collaboration/20261101-aef-genesis/instruments/source/cooperatives-digital-networks-orrick-kpmg-upside-coop-2023.pdf` |
| sha256 (bundle audit) | `aa2328bf9a40c926f986c94f0c33276f7dee770e6f5250cd309a5a9251938da2` |
| LCP encoding | `instruments/encoded/cooperatives-digital-networks-guidance.v1.json` |
| Crosswalk | `instruments/crosswalks/coop-guidance-to-ecosystem.v1.yaml` |
| Co-design narrative | `pathways_x_aef/.../executive-summaries/ECOSYSTEM_COOPERATIVE_CODESIGN.md` |
| LCP report | `pathways_x_aef/.../LEGAL_CONTEXT_PROTOCOL_REPORT.md` |

**Written submission boundary (repeated on the public site and in AEF):** SEC publication of third-party input is **not** SEC guidance, a rule, or a no-action position. Entity formation, securities analysis, and tax remain **counsel** questions.

`pathways_x_distri` does **not** vendor the PDF or encoded JSON locally. It cites the SEC HTML page on distri.media and mirrors co-design tables via `site/src/data/cooperative.ts` (file header: content from AEF genesis, channel `djat-aef-20261101`).

## 3. Paper model distilled

### 3.1 Core idea

1. Parent holds productive assets (one or more companies in a potluck fabric).
2. Users/members form a cooperative with bylaws defining membership, voting, patronage allocation units or pools, and distribution mechanics.
3. Cooperative joins the parent cap table (often starting with minority equity that can grow).
4. Profits flow to the cooperative by equity, then to members by **patronage** under cooperative tax rules (Subchapter T in the U.S. context described in the paper).
5. Membership is **non-transferable**; the paper discusses member-restricted tokens in precedents but does **not** say patronage units must be tokens.

### 3.2 Seven steps mapped to Distri today

Distri surfaces status in `site/src/data/cooperative.ts` (`SEVEN_STEPS`) and on `/cooperative`.

| # | Paper step | Distri posture (public status) |
| --- | --- | --- |
| 1 | Consolidate productive assets in a parent | **Open.** Multi-entity potluck; Novella anchor tenant; Distri integrates named releases without merging every repo. |
| 2 | Form cooperative with governing documents | **Open.** Precursor is **AEF Cooperation**; graduate target working name **Neo NAO Cooperative**. |
| 3 | Invite users to join | **Open.** Founding projects propose via steward consent; corporate membership page describes tiers in formation. |
| 4 | Decide what happens to earlier tokens | **Not applicable.** Distri has issued **no tokens**; site refusals reject tradable patronage patterns. |
| 5 | Join parent's cap table | **Open.** Graduate narrative: cooperative on parent's cap table with growing stake (`cooperative.astro`, `membership.astro`). |
| 6 | Share governance and economics | **Open, with counsel.** Multi-chamber design and patronage split are illustrative only. |
| 7 | Exit | **Open.** Not yet encoded as operational policy in Distri repo. |

### 3.3 Patronage units and tokenization

From AEF co-design (section 4 of `ECOSYSTEM_COOPERATIVE_CODESIGN.md`), aligned with Distri site copy:

- Governing documents should define patronage allocation units or pools.
- Payouts **can** include cash, cryptocurrency, qualified written notices of allocation (QWNAs), or other property, subject to reporting and counsel.
- Participation may be measured by a **scoring algorithm** using non-currency variables.
- The paper does **not** state that patronage units should be tokens; tokenization is **open research** (AEF hypothesis H5, pathway `AEF.Research.PatronageUnitTokenization@v1`).

Distri’s `REFUSALS` list (Mechanism design on `/cooperative`) encodes securities caution:

- Transferable patronage token  
- Revenue-share token used as patronage  
- Token voting as the only chamber  
- Minting from unattested work logs  
- Public patronage register  

## 4. Leverage by system layer

```mermaid
flowchart TB
  secPaper[SEC_written_submission_KPMG_Orrick_upside]
  aefPin[AEF_PDF_pin_LCP_encoding_crosswalk]
  distriSite[distri_media_site_cooperative_ts]
  cooperatePhase[AEF_Cooperation_precursor]
  measureStack[PathwayRun_CCVW_CCDP]
  irlHandoff[IRL_Coop_ledger_designed]
  offeringPattern[Distri_Offering_RecordPatronage]
  neoProduct[neo_Studio_product]

  secPaper --> aefPin
  aefPin --> cooperatePhase
  aefPin --> distriSite
  cooperatePhase --> measureStack
  measureStack --> distriSite
  measureStack --> irlHandoff
  measureStack --> offeringPattern
  distriSite --> cooperatePhase
  neoProduct --> measureStack
```

### 4.1 Public website (`pathways_x_distri/site`)

**Primary citation of the SEC paper**

- `site/src/pages/cooperative.astro`: attributes the seven-step model to KPMG, Orrick, and upside.coop; links the SEC submission; states written submission is not SEC guidance.
- `site/src/data/ecosystemLinks.ts`: under **AEF Cooperation** frame, links SEC paper and upside.coop.

**Mirrored co-design content (from AEF, not legal implementation)**

- `site/src/data/cooperative.ts`: member classes, `SEVEN_STEPS`, `REFUSALS`, `MECHANISMS`, `PATRONAGE_SPLIT`, CCDP steps, CCVW lifecycle, valuation convergence pointers to AEF channel.
- `site/src/pages/cooperative.astro`: graduate entity on parent cap table; IRL.Coop and ZAO partnerships; mechanism palette; seven-step status table.
- `site/src/pages/index.astro`: cooperative ownership teaser; no-token line; links to `/cooperative`.
- `site/src/pages/membership.astro`: patronage on PathwayRuns; illustrative split; cooperative vs SPV choice (paper-shaped cooperative description).
- `site/src/data/faq.ts`: cooperative forming; explicit refusal of tokens and public patronage register.
- `site/src/pages/distribution.astro`, `site/src/lib/site.ts`, `site/src/data/mediaContinuity.ts`: cooperative distribution, reporting substrate, PathwayRun-linked patronage hooks (forming).

**Public URLs**

- https://distri.media/cooperative  
- https://distri.media/membership  
- https://distri.media/ecosystem  

### 4.2 Cooperation phase and organization narrative

Distri marketing aligns with AEF **Co-design** section 1:

- **Now:** AEF Cooperation (ship together, draft agreements, sealed PathwayRuns).
- **Next:** Member entity (cooperative or SPV) and Pathways/ IRL seam activation.
- **Graduate:** Neo NAO Cooperative on parent cap table; patronage under charter.

Multi-stakeholder **member classes** on the site match the table in `ECOSYSTEM_COOPERATIVE_CODESIGN.md` section 5 (project members, editors/creators, builders, agent operators, funders; agents never members).

**Potluck / parent step:** `COLLABORATIVE_FABRIC_AND_POTLUCK_NEO.md` in AEF records that the paper’s parent-company step is **one open mapping**, not mandatory consolidation under a single Novella parent. Distri’s integrator role fits that heterarchy.

### 4.3 Measurement and economics

Where the paper’s participation scoring lands in Distri’s story:

| Paper concept | Distri / ecosystem implementation |
| --- | --- |
| Scoring algorithm (non-currency) | **CCDP** (`Covalence.Valuation.CCDP@v1`), four steps on `/cooperative`; hash-linked from `djat_x_covalence` via `coop-guidance-aef.v1.yaml` and [COOPERATIVE_LEGAL_GUIDANCE_COVALENCE_ANCHOR_REPORT.md](file:///Users/djathomson/Projects/djat_x_covalence/collaboration/20260812-120000/COOPERATIVE_LEGAL_GUIDANCE_COVALENCE_ANCHOR_REPORT.md) |
| Periodic allocation | **CCVW** (`AEF_COOPERATION_CONTRIBUTION_VALUATION@v1` in `pathways_x_aef`); epoch rounds, CoTable tranches, sealed `PathwayRun` export |
| Mechanism palette | Mechanism Institute tags on site; composed recipe `aef-novella-neo-patronage-coop` registered in AEF only |
| Demand signal from product | PathwayRuns from Neo composite PRD (channel `djat-novella-neo-composite-distribution-20261028`); `site/src/data/distribution.ts` cites MUST_SHIP stack, not the SEC paper directly |

**IRL.Coop handoff:** Site documents that sealed CCVW rounds produce `PathwayRun` receipts intended as evidence input to IRL’s contribution ledger (code present, **zero rows** in pilot; Safe distributions **not built**).

**Sidecar:** `collaboration/sidecars/djat-aef-valuation-respect-convergence.v1.yaml` points Distri readers to AEF executives on Respect Game, mutual review, and CCDP bridge docs (adjacent to patronage measurement, not the PDF encoding).

### 4.4 Pathways encodings in `pathways_x_distri`

| Artifact | Role relative to SEC paper |
| --- | --- |
| `collaboration/20261213-distri-offering-pattern/pathways/Distri.Offering.RecordPatronage@v1.yaml` | Hash-links run refs for cooperative rounds; does not implement CCDP or coop law |
| `collaboration/20261213-distri-offering-pattern/terms/Term.Distri.ParticipantTier.v1.yaml` | Community tier: attribution and patronage hooks (product packaging, not patronage payout) |
| `collaboration/20261213-distri-offering-pattern/OFFERING_SPEC.md` | `RecordSpecCorpusRun` per-invariant patronage attribution |
| `collaboration/executive-summaries/DISTRI_DELIVERY_PACKAGES_EXECUTIVE.md` | Patronage payout **research** unless separate cooperative instruments adopt |

### 4.5 Sibling AEF bundle (authoritative instrument layer)

Distri **depends** on `pathways_x_aef` for full leverage of the paper beyond public narrative:

**Instruments and LCP**

- PDF pin and `cooperatives-digital-networks-guidance.v1.json`  
- `PLAYBOOK_AEF_COOPERATIVE_LEGAL_GUIDANCE.md` (discover via LCP, anchor hash, right-to-follow provisions)  
- `coop-guidance-to-ecosystem.v1.yaml` maps provisions to Flow Funding, Covalence CCDP, Artlery formation, Sovereignty, Novella hypothesis slot, Tesseract analogy  

**Research-only pathways (six areas from co-design section 8)**

- `AEF.Research.PatronageUnitTokenization@v1`  
- `AEF.Research.ParticipationMeasurement@v1`  
- `AEF.Research.MembershipConditions@v1`  
- `AEF.Research.ParentCoopCapTable@v1`  
- `AEF.Research.AgentAwareGovernance@v1`  
- `AEF.Research.DistributionTaxAndJurisdiction@v1`  
- Plus `AEF.Research.ComposeCoopMechanismSet@v1` and `AEF.Cooperative.SeedFoundingProject@v1` (intent only, cannot admit members)  
- `AEF.Agreement.AnchorCooperativeGuidance@v1` registers PDF and encoding with right-to-follow  

**Portal discipline**

- Co-design tab and `portal-guide/codesign.yaml` require every artifact to map to research areas; portal build fails if unmapped (AEF bundle policy).

**Governance drafts**

- `AEF_SOVEREIGN_COLLABORATIVE_METHODOLOGY.draft.v1.md` cites LCP-published cooperative guidance encoding in scope for method collaboration.

### 4.6 Executive economics doc in Distri tree

`collaboration/20261028-neo-rust-shift/executive-summaries/GEN_AI_VIDEO_MARKET_AND_NEO_COOP_VALUE.md`:

- Cites SEC paper as **co-design anchor** (references section).
- Step 4 of an illustrative roadmap: legal cooperative holder and patronage units **with counsel (Orrick/KPMG pattern in co-design doc)**.
- Cooperative revenue thesis: patronage on countable PathwayRuns, trust premium, technique revenue-share, routing receipts.

**Broken cross-links in this repo:** the file links to `ECOSYSTEM_COOPERATIVE_CODESIGN.md` via `./ECOSYSTEM_COOPERATIVE_CODESIGN.md` and `../executive-summaries/ECOSYSTEM_COOPERATIVE_CODESIGN.md`. Neither path exists under `pathways_x_distri`; the canonical file lives only in `pathways_x_aef/collaboration/20261101-aef-genesis/executive-summaries/ECOSYSTEM_COOPERATIVE_CODESIGN.md`.

### 4.7 Product codebase (`neo/`)

Grep shows **no** references to Orrick, KPMG, upside.coop, or the SEC submission in `neo/`. Leverage is intentional separation: Studio ships product; cooperative ownership is explained on distri.media and in collaboration bundles.

## 5. Boundaries and falsifiers

**Counsel boundary (from AEF co-design section 10 and Distri site):**

- Forming an entity, issuing any token, tax treatment, and state of incorporation are **always** for qualified counsel and members.

**Open hypotheses**

- **H5:** Member-restricted patronage tokenization without securities treatment **fails** if counsel or SEC guidance says otherwise.  
- **H6:** Crediting projects and people from the same PathwayRun **fails** if double-counted or if counsel requires separate entities per class.

**Operational falsifiers relevant to Distri**

- Graduate cooperative framing **fails** if the anchor product plan closes without a cooperative slot.  
- IRL interface **fails** if group governance cannot bridge Pathways visibility rules.

**Not live today**

- Legal cooperative entity for Distri members  
- Patronage payouts or patronage allocation units in production  
- IRL contribution ledger rows and Safe distributions  
- SEC paper provisions executed as code in `pathways_x_distri` (reference and narrative only locally)

## 6. Gap analysis and optional follow-ups

| Gap | Notes | Optional follow-up |
| --- | --- | --- |
| No local PDF pin in `pathways_x_distri` | Engineers rely on SEC URL or sibling AEF bundle | Add `collaboration/sidecars/djat-aef-coop-guidance.v1.yaml` pointing at AEF instrument + sha256 |
| GEN_AI doc broken relative links to codesign | See section 4.6 | Fix links to sibling path or cross-published pointer |
| Site cites SEC HTML only | AEF holds byte-identical PDF | Optional second link on `/cooperative` to AEF pinned path or SEC PDF URL |
| Neo silent on paper | Expected separation | Document only (this report) |
| Direct SEC PDF URL in GEN_AI vs HTML on site | Both valid; same file per AEF audit | Harmonize citation style in future edit |

This report does **not** implement follow-ups unless stewards request them.

## 7. Consistency check (Distri site vs AEF co-design)

Verified 2026-12-17 against `ECOSYSTEM_COOPERATIVE_CODESIGN.md` in `pathways_x_aef`:

| Artifact | Match |
| --- | --- |
| `MEMBER_CLASSES` / patronage column | **Match** section 5 table |
| `REFUSALS` (five patterns) | **Match** section 7 refused list |
| `SEVEN_STEPS` labels and step 4 N/A | **Match** section 3 mapping |
| SEC written submission disclaimer | **Match** sections 2 and 10 |
| `MECHANISMS` chip list | **Match** composed recipe mechanisms in section 7 |

Distri renames the graduate entity **Neo NAO Cooperative** in site copy; AEF co-design uses **Neo Cooperative** / **Neo NAO Cooperative** interchangeably in places. Working name alignment is narrative only, not a legal entity name.

## 8. Appendix: reference inventory

### 8.1 `pathways_x_distri` (direct SEC / Orrick / KPMG / upside citation)

| Path | Role | One-line description |
| --- | --- | --- |
| `site/src/pages/cooperative.astro` | cite | Seven-step model attributed to authors; SEC link; disclaimer |
| `site/src/data/ecosystemLinks.ts` | cite | SEC paper and upside.coop under AEF frame |
| `collaboration/.../GEN_AI_VIDEO_MARKET_AND_NEO_COOP_VALUE.md` | cite | Co-design anchor URL; Orrick/KPMG pattern for legal holder step |

### 8.2 `pathways_x_distri` (co-design mirror, no direct SEC author line)

| Path | Role | One-line description |
| --- | --- | --- |
| `site/src/data/cooperative.ts` | mirror | Tables and steps from AEF genesis channel |
| `site/src/pages/cooperative.astro` | mirror | Full cooperative UX including seven-step status |
| `site/src/pages/index.astro` | mirror | Cooperative ownership section |
| `site/src/pages/membership.astro` | mirror | Patronage model, parent cap table language |
| `site/src/data/faq.ts` | mirror | No tokens; cooperative forming |
| `site/src/pages/distribution.astro` | narrative | Cooperative distribution framing |
| `site/src/data/mediaContinuity.ts` | narrative | PathwayRun receipts for cooperative patronage (forming) |
| `site/src/data/irlCoop.ts` | narrative | Patronage evidence handoff to IRL |
| `site/src/data/partners.ts` | boundary | Respect not tradable patronage |
| `collaboration/20261213-distri-offering-pattern/**` | implement (product) | Patronage **hooks** for offerings, not coop formation |
| `collaboration/executive-summaries/DISTRI_DELIVERY_PACKAGES_EXECUTIVE.md` | narrative | Cooperative operator model; patronage payout research |
| `collaboration/sidecars/djat-aef-valuation-respect-convergence.v1.yaml` | pointer | AEF valuation and Respect convergence docs |

### 8.3 `pathways_x_aef` (instrument and encoding layer used by Distri)

| Path | Role | One-line description |
| --- | --- | --- |
| `instruments/source/cooperatives-digital-networks-orrick-kpmg-upside-coop-2023.pdf` | pin | Byte-identical source; sha256 in manifest |
| `instruments/encoded/cooperatives-digital-networks-guidance.v1.json` | encode | Provision ids for tooling and LCP |
| `instruments/crosswalks/coop-guidance-to-ecosystem.v1.yaml` | encode | Spirit-of-law mapping to sibling modules |
| `executive-summaries/ECOSYSTEM_COOPERATIVE_CODESIGN.md` | mirror | Canonical seven steps, six research areas, toolkit |
| `LEGAL_CONTEXT_PROTOCOL_REPORT.md` | mirror | LCP level 1 cooperative guidance |
| `playbooks/PLAYBOOK_AEF_COOPERATIVE_LEGAL_GUIDANCE.md` | mirror | How bundle uses encoding |
| `aef-pathways/pathways/AEF.Research.*.yaml` | encode | Six research recipes + mechanism compose |
| `aef-pathways/pathways/AEF.Cooperative.SeedFoundingProject.v1.yaml` | encode | Steward intent without admission |
| `aef-pathways/pathways/AEF.Agreement.AnchorCooperativeGuidance.v1.yaml` | encode | Register PDF and JSON |
| `applications/AEF_COOPERATION_CONTRIBUTION_VALUATION@v1/**` | implement | CCVW local app; epoch and CoTable |
| `collaboration-manifest.yaml` | cite | Lists cooperative instrument in bundle identity |

## 9. Further reading

- AEF co-design (canonical narrative): `pathways_x_aef/collaboration/20261101-aef-genesis/executive-summaries/ECOSYSTEM_COOPERATIVE_CODESIGN.md`  
- AEF portal (gated): pathways.domains, Co-design tab  
- upside.coop: https://upside.coop  
- Distri cooperative page: `/cooperative` on distri.media  

---

*Channel context: Distri implementation repo `pathways_x_distri`; cooperative instrument authority `pathways_x_aef` · `djat-aef-20261101`.*