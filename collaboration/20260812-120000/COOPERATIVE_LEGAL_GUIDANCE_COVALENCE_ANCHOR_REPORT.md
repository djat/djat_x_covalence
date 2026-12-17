# Cooperative legal guidance (AEF) Covalence anchor report

**Bundle:** `collaboration/20260812-120000` · **Channel:** `djat-covalence-20260812`  
**Report type:** Public anchoring narrative for SDG encoding  
**Status:** Reference and structural synergy only; not legal, tax, or securities advice  

---

## 1. Intent

Anchor the **SEC-published cooperative ownership paper** (KPMG, Orrick, upside.coop) inside the Covalence Shared Domain Graph as a **hash-linked legal-context peer** to the economic toolkit already encoded here:

1. **`collaborative_ownership`**: CoTable stakeholder table and seven-tranche waterfall (Covalence-native).
2. **`ccdp_protocol`**: participation-weighted valuation (`Covalence.Valuation.CCDP@v1`).
3. **`cooperative_legal_guidance`** (new node): parent-plus-cooperative structure, seven setup steps, and patronage allocation themes from the pinned AEF instrument; not executed as law in this bundle.

Genesis channel **`djat-aef-20261101`** remains **authority** for PDF pin, LCP encoding, and coop-guidance crosswalk. Covalence does not copy AEF YAML or JSON; it hash-links via `sidecars/coop-guidance-aef.v1.yaml`.

---

## 2. Asset

| Field | Value |
| --- | --- |
| SEC submission | [Crypto Task Force written input, April 30, 2025](https://www.sec.gov/about/crypto-task-force/written-submission/ctf-written-input-cooperatives-ownership-model-digital-networks-orrick-kpmg-upside-coop-043025) |
| AEF PDF pin | `instruments/source/cooperatives-digital-networks-orrick-kpmg-upside-coop-2023.pdf` |
| sha256 | `aa2328bf9a40c926f986c94f0c33276f7dee770e6f5250cd309a5a9251938da2` |
| Encoded provisions | `instruments/encoded/cooperatives-digital-networks-guidance.v1.json` |

---

## 3. Covalence synergy (from AEF crosswalk)

The AEF crosswalk maps provision **`coop.subchapter_t`** (participation-weighted economics) to:

- **`Covalence.Valuation.CCDP@v1`** via pathway id in `coop-guidance-to-ecosystem.v1.yaml`  
- Posture: **synergy**, not legal equivalence  

CCDP answers the paper’s allowance for a scoring algorithm using variables other than currency. CoTable playbooks (`COVALENCE_CAPTABLE_ECOSYSTEM_JV@v1`, `COVALENCE_DAO_CONTRIBUTION_ISSUE@v1`, `COVALENCE_AV_STUDIO_WATERFALL@v1`) remain the application surface; they do not by themselves form a cooperative entity.

---

## 4. Registry ids

| Id | Kind | File |
| --- | --- | --- |
| `cooperative_legal_guidance` | Domain | `covalence-domain/registry/domains.yaml` |
| `he_coop_guidance_ccdp_anchor` | Hyperedge | `covalence-domain/registry/hyperedges.yaml` |
| `coop-guidance-aef.v1.yaml` | Sidecar | `sidecars/` |
| ANCHOR_LEDGER row | Cross-graph | `covalence-domain/ANCHOR_LEDGER.yaml` |
| `tm:coop-guidance-sec` | External anchor | `covalence-domain/registry/external-names.yaml` |

---

## 5. Boundary

- Covalence does **not** classify securities or choose entity type.  
- Distri public site (`pathways_x_distri`) cites the same SEC URL and mirrors co-design tables; see [COOPERATIVE_OWNERSHIP_PAPER_PATHWAYS_MESH.md](./COOPERATIVE_OWNERSHIP_PAPER_PATHWAYS_MESH.md) and [SEC_COOPERATIVE_OWNERSHIP_PAPER_LEVERAGE_IN_DISTRI.md](./SEC_COOPERATIVE_OWNERSHIP_PAPER_LEVERAGE_IN_DISTRI.md) (Pathways mirror on [djat_x_pathways](https://github.com/djat/djat_x_pathways/blob/main/collaboration/20261027-090000/reports/SEC_COOPERATIVE_OWNERSHIP_PAPER_LEVERAGE_IN_DISTRI.md)).  
- Tokenized patronage remains **open research** in AEF (`AEF.Research.PatronageUnitTokenization@v1`); Covalence playbooks that refuse mint-from-unattested-logs align with securities caution in co-design, not with a legal conclusion.

---

## 6. Related playbooks (sdg_nodes `collaborative_ownership` / `ccdp_protocol`)

Use-case playbooks that already bind cooperative economics without citing the SEC paper by name:

- `COVALENCE_DAO_CONTRIBUTION_ISSUE@v1`  
- `COVALENCE_CAPTABLE_ECOSYSTEM_JV@v1`  
- `COVALENCE_FUND_MUTUAL_CREDIT@v1`  
- `COVALENCE_AV_STUDIO_WATERFALL@v1`  

Prose that claims **legal** cooperative formation should cite AEF encoded guidance or counsel, not Covalence SDG nodes alone.