# Covalence Application Substrate

**Document type:** Application Playbook (unified-form; inherited parent for use-case crystals)
**Book id:** `COVALENCE_APPLICATION_SUBSTRATE@v1`
**Channel:** `djat-covalence-usecase-playbooks-20260812`
**Conformance target:** S (Level-F stretch via peering / FHE / Ember ceremony)
**Machine index:** [`../INDEX.yaml`](../INDEX.yaml)

> Shared identity, CoTable, Mechanisms search/compose, interface pages, tests, and
> build orchestration. Child books inherit Appendices A/B/C/H/L by pointer and
> override Parts 1–2 plus Appendix D domain pathways.

## §0 Front Matter

### §0.1 Identity & Lineage

```yaml
book_id: COVALENCE_APPLICATION_SUBSTRATE@v1
parent_books: []
peer_books:
  - PERSONAL_NOTES@v1
  - DECISION_INTELLIGENCE@v2
  - SEALED_EMERGENCE@v1
  - Covalence.Valuation.CCDP@v1
  - Artlery.Ownership.DynamicMechanism@v1
namespace: covalence
```

Inherited canon (not inlined): Pathways RIS 1.2.0, Architecture 1.2.0, Ember
`SEALED_EMERGENCE@v1` sibling-bundle contract (§6), Novella Media Bundle technique,
CCDP PDF hash `4bd48bd16fae2e0be264bc067b6c53e99e64b71a9aa7147561eb3d3472a56123`.

### §0.2 Conformance, substrates, mechanisms

Ember studio profiles are valid **bindings**, not the only stacks:
`python-fastapi-react-sqlite`, `typescript-fetch-rest`, `javascript-fetch-rest`,
`typescript-websocket`, `html-inline-minimal`. Child books add domain stacks
(fhEVM, Safe, Snapshot, `novella_hybrid`, `openreel_mit`, `mediabunny_client`).

CCDP inherited mechanism slugs: `peer-review`, `fair-ranking`, `schelling-game`.
Compose (do not copy) [`pathway:Artlery.Ownership.DynamicMechanism@v1`].

### §0.3 Pointer legend

`[pathway:…]`, `[agent:…]`, `[book:…]`, `[external_name:mechanism:institute/<slug>]`,
`[chapter:N]`, `[fixture:NT-N]`.

## Part 1: Application Surface

### Chapter 1: Home (`/`)

**Mode:** NARRATIVE. Mounts [`pathway:Covalence.Interface.Page.Home@v1`].

### Chapter 2: Workbench (`/workbench`)

**Mode:** NARRATIVE. Child books specialize the domain object.

### Chapter 3: Mechanisms (`/mechanisms`)

**Mode:** NARRATIVE + NORMATIVE.

The Mechanisms tab is first-class. Search the palette via
[`pathway:Covalence.Mechanism.Search@v1`] (slug, name, alias, MI function, Artlery
pillar, CoTable tranche, bound `book_id`). Combinability via
[`pathway:Covalence.Mechanism.Compose@v1`]: a named purpose recipe with
`applicable_contexts` and `anti_patterns`. Silent misapplication MUST be refused.
Evaluation composes [`pathway:Artlery.Ownership.DynamicMechanism@v1`].
Bindings recorded by [`pathway:Covalence.Mechanism.BindPlaybook@v1`].

**Variation invited:** swap a sibling mechanism (e.g. `blind-auction` ↔
`vickrey-auction`) and log it in `VARIATIONS.md`.

### Chapter 4: Run viewer, picker, settings

[`pathway:Covalence.Interface.Page.RunViewer@v1`],
[`pathway:Covalence.Interface.Page.Picker@v1`],
[`pathway:Covalence.Interface.Page.Settings@v1`].

## Part 2: Cross-Cutting

### Chapter 5: Identity & session

Register / login / logout / DID bind. All mutating UX goes through the executor.

### Chapter 6: CoTable & CCDP

Roster, tranche configure (A0), waterfall project, holder view (derived-only).
CCDP compose is hash-linked; do not copy paper prose.

### Chapter 7: Privacy floor & Ember bundle

Sibling-build members: `RESULT.md`, `VARIATIONS.md`, `BUILD_LOG.md`,
`build-manifest.yaml`, `genesis-attestation.json`,
`artifacts/conformance-test-results.json`, `artifacts/pathway-binding-map.json`,
`pathways/*.yaml`.

### Chapter 8: Tests as pathways

Backend, frontend, conformance, then
[`pathway:Covalence.Build.Orchestration.Root@v1`].

## Part 3: Pathway Catalog

Canonical YAML in [`pathways/`](pathways/):

- [`pathway:Covalence.Identity.Register@v1`](pathways/Covalence.Identity.Register@v1.yaml)
- [`pathway:Covalence.Identity.Login@v1`](pathways/Covalence.Identity.Login@v1.yaml)
- [`pathway:Covalence.Identity.Logout@v1`](pathways/Covalence.Identity.Logout@v1.yaml)
- [`pathway:Covalence.Identity.DidBind@v1`](pathways/Covalence.Identity.DidBind@v1.yaml)
- [`pathway:Covalence.CoTable.Roster.Upsert@v1`](pathways/Covalence.CoTable.Roster.Upsert@v1.yaml)
- [`pathway:Covalence.CoTable.Tranche.Configure@v1`](pathways/Covalence.CoTable.Tranche.Configure@v1.yaml)
- [`pathway:Covalence.CoTable.Waterfall.Project@v1`](pathways/Covalence.CoTable.Waterfall.Project@v1.yaml)
- [`pathway:Covalence.CoTable.Holder.View@v1`](pathways/Covalence.CoTable.Holder.View@v1.yaml)
- [`pathway:Covalence.Interface.Page.Home@v1`](pathways/Covalence.Interface.Page.Home@v1.yaml)
- [`pathway:Covalence.Interface.Page.Workbench@v1`](pathways/Covalence.Interface.Page.Workbench@v1.yaml)
- [`pathway:Covalence.Interface.Page.Mechanisms@v1`](pathways/Covalence.Interface.Page.Mechanisms@v1.yaml)
- [`pathway:Covalence.Interface.Page.RunViewer@v1`](pathways/Covalence.Interface.Page.RunViewer@v1.yaml)
- [`pathway:Covalence.Interface.Page.Picker@v1`](pathways/Covalence.Interface.Page.Picker@v1.yaml)
- [`pathway:Covalence.Interface.Page.Settings@v1`](pathways/Covalence.Interface.Page.Settings@v1.yaml)
- [`pathway:Covalence.Mechanism.Search@v1`](pathways/Covalence.Mechanism.Search@v1.yaml)
- [`pathway:Covalence.Mechanism.Compose@v1`](pathways/Covalence.Mechanism.Compose@v1.yaml)
- [`pathway:Covalence.Mechanism.BindPlaybook@v1`](pathways/Covalence.Mechanism.BindPlaybook@v1.yaml)
- [`pathway:Covalence.Mechanism.Explain@v1`](pathways/Covalence.Mechanism.Explain@v1.yaml)
- [`pathway:Covalence.Test.Backend.Suite@v1`](pathways/Covalence.Test.Backend.Suite@v1.yaml)
- [`pathway:Covalence.Test.Frontend.Suite@v1`](pathways/Covalence.Test.Frontend.Suite@v1.yaml)
- [`pathway:Covalence.Test.Conformance.Suite@v1`](pathways/Covalence.Test.Conformance.Suite@v1.yaml)
- [`pathway:Covalence.Build.Orchestration.Root@v1`](pathways/Covalence.Build.Orchestration.Root@v1.yaml)

## Part 4: Substrate

Pick ONE stack from the child book's §0.2. Record in `VARIATIONS.md`.
Ember studio: `POST /build/start` with Appendix I as `instructions`.

## Part 5: Conformance

MT-1..MT-6 always. NT fixtures in [`fixtures/`](fixtures/) and each child book.
Mechanism search MUST return this book's bound slugs. Compose MUST refuse listed anti_patterns.

## Appendix E: Registry seed

Kinds: `composite_domain`, `context_lens`, `abstract_capability`, `agent_role`,
`external_name` (`mechanism:institute/*`).

## Appendix F: Agent contracts

`persist`, `auth`, `session`, `application`, `pathway`, `test_runner`, `cotable`,
`ccdp_valuation`, `fhe_aggregate`, `privacy`, `attestation`, `mechanism_palette`.

## Appendix I: Invocation (shared nucleus)

1. Read §0; pick ONE substrate; write `VARIATIONS.md`.
2. Seed registry (Appendix E); load this catalog plus the child Appendix D.
3. Implement surface so mutations only go through the executor.
4. Run `Covalence.Build.Orchestration.Root@v1`.
5. Emit Ember §6 sibling-bundle members.

## Appendix J: Prior art

Covalence genesis `djat-covalence-20260812`, CCDP, Ember `SEALED_EMERGENCE@v1`,
Artlery DynamicMechanism, Novella instances 8 and 9 (hash-linked, no merge).
