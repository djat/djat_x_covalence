# Collaboration Spine: CCDP Application Playbook

**Channel:** `djat-ccdp-20260812` · **Bundle:** `djat-ccdp-genesis-20260812`  
**Status:** ASSEMBLED · **North star:** fair contribution assessment

## Authors (equal credit, in order)

1. **Linc Gasking**
2. **David Thomson**
3. **Natalia Velez**
4. **Orpheus Lummis**

## Thesis

The Collaborative Contribution Distribution Protocol (CCDP) is Covalence's
quantitative–qualitative valuation methodology for collaborative projects.
It adapts transfer-pricing principles to creative and technical collaborations:
establish role baselines, measure divergence from expected contribution (KL
surprise), and refine with Bayesian qualitative evidence. The protocol bridges
the CoTable stakeholder waterfall and allocation strategies: complementing FHE
private aggregation where individual inputs must stay sealed.

This bundle encodes the **structure** of CCDP as a Pathways Application
Playbook and mini-SDG. It does **not** embed extracted paper prose or formulas
into hypergraph nodes. The canonical document is `reference/CCDP.pdf`
(SHA-256 registered in `collaboration-manifest.yaml`).

## Structural moves

1. **Sibling bundle**: hash-linked to genesis `collaboration/20260812-120000`,
   not merged into it.
2. **Playbook + manifest**: Open Earth chapter pattern with Artlery pathway
   registration.
3. **CCDP SDG**: pipeline nodes: baseline → KL surprise → Bayesian adjustment
   → implementation.
4. **Genesis anchor**: `ccdp_protocol` node in Covalence SDG with morphisms to
   `collaborative_ownership`, `fhe_valuation`, and `allocation_strategies`.

## Boundaries

- Not legal or tax advice; transfer-pricing analogy is methodological only.
- Python architecture (appendix) is referenced, not vendored as live code.
- Open Earth Ch.3 (Sealed Emergence valuation) is a conceptual neighbor, not
  a substitute for CCDP's KL+Bayesian model.

## Sister bundles

| Bundle | Relation |
|--------|----------|
| `djat-covalence-20260812` | Origin substrate: CoTable, FHE prizes, roster |
| `djat-artlery-20260717` | Dynamic mechanism palette on Covalence FHE substrate |
| `djat-open-earth-20260727` | Institutional co-innovation valuation chapter |
