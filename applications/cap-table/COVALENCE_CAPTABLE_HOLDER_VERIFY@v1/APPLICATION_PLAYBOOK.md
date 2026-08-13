# COVALENCE_CAPTABLE_HOLDER_VERIFY@v1: Application Playbook

**Document type:** Application Playbook (unified-form; Notes crystal + DI richness)
**Book id:** `COVALENCE_CAPTABLE_HOLDER_VERIFY@v1`
**Parent:** [`COVALENCE_APPLICATION_SUBSTRATE@v1`](../../_shared/COVALENCE_APPLICATION_SUBSTRATE@v1.md)
**Use case:** Cap table management
**User type:** Employee / option holder
**Conformance target:** S
**Compose recipe:** `sealed-holder-dilution-query`
**Channel:** `djat-covalence-usecase-playbooks-20260812`

> Holder verifies diluted percent and vest without seeing anyone else's grants.

## §0 Front Matter

### §0.1 Identity

```yaml
book_id: COVALENCE_CAPTABLE_HOLDER_VERIFY@v1
parent_books: [COVALENCE_APPLICATION_SUBSTRATE@v1]
category: cap-table
user_type: 'Employee / option holder'
mechanism_slugs: ['selective-disclosure', 'verifiable-credential', 'hashed-data', 'role-based-access-control']
compose_recipe: sealed-holder-dilution-query
sdg_nodes: ['collaborative_ownership', 'fhe_valuation', 'waterfall_tranches']
```

### §0.2 Substrates (pick ONE)

1. **python-tfhe-local**: Python + Zama TFHE-rs local
2. **covalence-prizes-fhevm**: covalence-prizes fhEVM
3. **ember-psec1-vault**: Ember empty-egress + PSEC1 vault
4. **Experimental:** `html-inline-fhe-gateway`: html-inline-minimal talking to FHE gateway

Record the choice in `VARIATIONS.md`.

### §0.3 Mechanisms (required)

Bound slugs (Mechanism Institute, hash-linked Artlery mirror; no prose copied):
`selective-disclosure`, `verifiable-credential`, `hashed-data`, `role-based-access-control`

Recipe `sealed-holder-dilution-query`: Holder verifies dilution without seeing other grants.
Applicable: option-holder, employee-grant.
Anti-patterns (Compose MUST refuse): plaintext-cap-table-export.

Pointers: `[external_name:mechanism:institute/<slug>]`,
[`pathway:Covalence.Mechanism.Search@v1`],
[`pathway:Covalence.Mechanism.Compose@v1`],
[`pathway:Artlery.Ownership.DynamicMechanism@v1`].

## Part 1: Application Surface

### Chapter 1: Home

**Mode:** NARRATIVE. [`pathway:Covalence.Interface.Page.Home@v1`].
Orients Employee / option holder to recent runs and this book's suggested pathways.

### Chapter 2: Workbench

**Mode:** NARRATIVE. Surface: grant import, sealed query, what-if dilution slider, Mechanisms tab.
Mutations go through the domain pathways in Appendix D.

### Chapter 3: Mechanisms

**Mode:** NARRATIVE + NORMATIVE. [`pathway:Covalence.Interface.Page.Mechanisms@v1`].

Search is scoped to this book's `applicable_contexts`. Bound slugs are pinned.
One-click compose of `sealed-holder-dilution-query` previews CoTable/CCDP effect and records a
PathwayRun. Variation invited: swap a sibling slug and log it in `VARIATIONS.md`.

### Chapter 4: Run viewer, picker, settings

Shared interface pathways from the parent substrate.

## Part 2: Cross-Cutting

Session, CoTable/CCDP compose, privacy floor. Peering/ceremony when the stack
includes Ember dual-release or PTP.


## Part 3: Pathway Catalog

Inherited:

- [`pathway:Covalence.Identity.Register@v1`](../../_shared/pathways/Covalence.Identity.Register@v1.yaml)
- [`pathway:Covalence.Identity.Login@v1`](../../_shared/pathways/Covalence.Identity.Login@v1.yaml)
- [`pathway:Covalence.Identity.Logout@v1`](../../_shared/pathways/Covalence.Identity.Logout@v1.yaml)
- [`pathway:Covalence.Identity.DidBind@v1`](../../_shared/pathways/Covalence.Identity.DidBind@v1.yaml)
- [`pathway:Covalence.CoTable.Roster.Upsert@v1`](../../_shared/pathways/Covalence.CoTable.Roster.Upsert@v1.yaml)
- [`pathway:Covalence.CoTable.Tranche.Configure@v1`](../../_shared/pathways/Covalence.CoTable.Tranche.Configure@v1.yaml)
- [`pathway:Covalence.CoTable.Waterfall.Project@v1`](../../_shared/pathways/Covalence.CoTable.Waterfall.Project@v1.yaml)
- [`pathway:Covalence.CoTable.Holder.View@v1`](../../_shared/pathways/Covalence.CoTable.Holder.View@v1.yaml)
- [`pathway:Covalence.Interface.Page.Home@v1`](../../_shared/pathways/Covalence.Interface.Page.Home@v1.yaml)
- [`pathway:Covalence.Interface.Page.Workbench@v1`](../../_shared/pathways/Covalence.Interface.Page.Workbench@v1.yaml)
- [`pathway:Covalence.Interface.Page.Mechanisms@v1`](../../_shared/pathways/Covalence.Interface.Page.Mechanisms@v1.yaml)
- [`pathway:Covalence.Interface.Page.RunViewer@v1`](../../_shared/pathways/Covalence.Interface.Page.RunViewer@v1.yaml)
- [`pathway:Covalence.Interface.Page.Picker@v1`](../../_shared/pathways/Covalence.Interface.Page.Picker@v1.yaml)
- [`pathway:Covalence.Interface.Page.Settings@v1`](../../_shared/pathways/Covalence.Interface.Page.Settings@v1.yaml)
- [`pathway:Covalence.Mechanism.Search@v1`](../../_shared/pathways/Covalence.Mechanism.Search@v1.yaml)
- [`pathway:Covalence.Mechanism.Compose@v1`](../../_shared/pathways/Covalence.Mechanism.Compose@v1.yaml)
- [`pathway:Covalence.Mechanism.BindPlaybook@v1`](../../_shared/pathways/Covalence.Mechanism.BindPlaybook@v1.yaml)
- [`pathway:Covalence.Mechanism.Explain@v1`](../../_shared/pathways/Covalence.Mechanism.Explain@v1.yaml)
- [`pathway:Covalence.Test.Backend.Suite@v1`](../../_shared/pathways/Covalence.Test.Backend.Suite@v1.yaml)
- [`pathway:Covalence.Test.Frontend.Suite@v1`](../../_shared/pathways/Covalence.Test.Frontend.Suite@v1.yaml)
- [`pathway:Covalence.Test.Conformance.Suite@v1`](../../_shared/pathways/Covalence.Test.Conformance.Suite@v1.yaml)
- [`pathway:Covalence.Build.Orchestration.Root@v1`](../../_shared/pathways/Covalence.Build.Orchestration.Root@v1.yaml)

Book-specific:

- [`pathway:CapTable.Grant.Import@v1`](pathways/CapTable.Grant.Import@v1.yaml)
- [`pathway:CapTable.Holder.SealQuery@v1`](pathways/CapTable.Holder.SealQuery@v1.yaml)
- [`pathway:CapTable.FHE.Dilution@v1`](pathways/CapTable.FHE.Dilution@v1.yaml)
- [`pathway:CapTable.Privacy.AssertDerived@v1`](pathways/CapTable.Privacy.AssertDerived@v1.yaml)
- [`pathway:CapTable.WhatIf.Round@v1`](pathways/CapTable.WhatIf.Round@v1.yaml)

External compose (hash-linked):

- _(none)_

## Part 4: Substrate

Ember studio: Appendix I as `instructions`; `substrate_profile` when the chosen
stack includes an Ember pole. Non-Ember stacks are bindings in `build-manifest.yaml`.

Sibling-build members match Ember `SEALED_EMERGENCE@v1` §6 so two stacks of this
`book_id` can be sealed-submitted to EmergenceCompare.

## Part 5: Conformance & variation

| Fixture | Asserts |
|---|---|
| NT-1 | Login / session |
| NT-2 | Workbench loads domain object |
| NT-3 | Mechanisms search returns bound slugs |
| NT-4 | Compose recipe succeeds in applicable_contexts |
| NT-5 | Compose refuses anti_patterns |
| NT-6 | Primary domain pathway happy path |
| NT-7 | Primary domain pathway failure case |
| NT-8 | Waterfall or allocation digest is deterministic |
| NT-9 | Privacy floor: no private rates in export |
| NT-10 | Build orchestration writes conformance JSON |

## Appendix D: Book pathway YAML

Canonical files live in [`pathways/`](pathways/). Do not duplicate shared substrate YAML.

## Appendix E: Registry seed

Inherit parent Appendix E. Add `external_name` rows for each bound slug under
`mechanism:institute/<slug>`.

## Appendix F: Extra agents

Inherit parent agents. This book may bind `fhe_aggregate` and `privacy` when the
stack includes FHE or sealed queries.

## Appendix G: Fixtures

NT-1..NT-10 as table above. Canonical YAML in [`fixtures/`](fixtures/).
Mechanism search MUST hit every bound slug.

## Appendix I: Invocation

Copy into a single LLM session that already contains this playbook and the parent substrate:

1. Pick ONE stack from §0.2; write `VARIATIONS.md`.
2. Seed registry; load parent catalog + this Appendix D.
3. Implement surface (Home, Workbench, Mechanisms, Run viewer, Settings).
4. Wire mutations through the executor only.
5. Run `Covalence.Build.Orchestration.Root@v1`.
6. Emit Ember §6 sibling-bundle members.

## Appendix J: Lineage

Parent `COVALENCE_APPLICATION_SUBSTRATE@v1`. CCDP. Artlery DynamicMechanism.
Novella peers:
- _(none; optional)_

## Appendix K: Agentic team

Same as parent. Primary LLM with tool use; file_io and shell required.
