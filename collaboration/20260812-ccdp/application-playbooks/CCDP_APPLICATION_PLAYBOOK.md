# Application Playbook: Collaborative Contribution Distribution Protocol (CCDP)

**Registered pathway:** `Covalence.Valuation.CCDP@v1`  
**Channel:** `djat-ccdp-20260812`  
**Machine index:** [`playbook-manifest.yaml`](playbook-manifest.yaml)  
**Canonical source:** [`reference/CCDP.pdf`](../reference/CCDP.pdf)

## Authors (equal credit, in order)

1. **Linc Gasking**
2. **David Thomson**
3. **Natalia Velez**
4. **Orpheus Lummis**

---

## NARRATIVE

Collaborative projects: film, music, software, research: depend on many
independent contributors whose inputs are hard to compare fairly. Traditional
profit splits often fail to reflect the true value of each participant's work.

The CCDP adapts **transfer pricing** (how multinationals allocate profits among
units) to creative collaboration: credit each role based on function, risk, and
assets employed. It adds **information theory** (KL divergence / surprise against
role baselines) for quantifiable contribution, and **Bayesian updating** for
qualitative factors: peer review, audience response, expert judgment.

The model starts from **industry benchmarks** and iterates toward
project-specific baselines as data accumulates. Covalence uses CCDP as one
valuation methodology composable with the CoTable waterfall, FHE private
aggregation, and Mechanism Institute allocation palettes.

## NORMATIVE

1. **Baselines MUST** be expressed as probability distributions over contribution
   levels per role, initialized from industry benchmarks or expert opinion.
2. **Quantitative scores MUST** measure divergence of actual contribution from
   baseline (KL surprise); higher divergence MAY indicate novel or exceptional input.
3. **Qualitative factors MUST** update quantitative scores via a documented
   Bayesian adjustment: peer review, expert opinion, audience signals.
4. **Implementation MUST** compose baseline → KL → Bayesian → allocation weights
   before applying CoTable tranche or prize strategy selection.
5. **Benchmark transition MUST** be iterative: industry defaults refine toward
   project-specific distributions as evidence accrues.
6. **Attribution MUST** credit Linc Gasking, David Thomson, Natalia Velez, and Orpheus Lummis
   equally when CCDP is referenced or composed into downstream methodologies.
7. **Structural encoding MUST NOT** copy full paper prose into SDG node fields;
   reference `reference/CCDP.pdf` for canonical text.

## EXAMPLE (pipeline sketch)

1. Define roles `R` and baseline distributions `B(r)` for a film production.
2. Observe contributor distributions `P_a(c)`; compute KL surprise vs baseline.
3. Collect qualitative signals (festival selection, peer scores); Bayesian-adjust.
4. Map adjusted scores to CoTable tranche weights or prize allocation strategy.
5. Iterate baselines after project close using realized outcomes.

## Genesis integration

| Covalence node | Relation |
|----------------|----------|
| `collaborative_ownership` | CCDP allocates among CoTable stakeholders |
| `fhe_valuation` | Encrypted inputs MAY feed baseline rates before KL step |
| `allocation_strategies` | CCDP scores select StrategyRegistry plugins |

## Sister references

- **Notion:** page `88e141464be94c0f82d7514f50590eda`
- **Open Earth Ch.3:** collaborative valuation via Sealed Emergence (different mechanism)
- **Artlery:** `Artlery.Ownership.DynamicMechanism@v1` composes MI palette on Covalence substrate

## Deferred

Live Python reference implementation (appendix) remains in source PDF only;
Pathways encoding stops at architecture-and-method boundary.
