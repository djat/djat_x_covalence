# Mirror provenance and root model

This directory is the authoritative mirror of the Mechanism Institute library
within the djat Shared Domain Graph mesh. It is a mirror, not an ownership claim.

## Origination (root)

- Upstream origin: Mechanism Institute, https://mechanism.institute/library/
- The 128 mechanisms here are originated and owned by the Mechanism Institute and
  their respective authors. See MIRROR_ATTRIBUTION.md and each file's `source_url`.
- Capture date: 2026-07-17. Seven functions: Fundraising, Allocation, Value Capture,
  Rewards and Penalties, Exchange, Governance, and Data.

## Position in the mesh

- Authoritative mirror: this bundle, djat-covalence-20260812, at
  `assets/mechanism-institute-mirror`. Any comparison between Covalence and Artlery
  treats this copy as the current authoritative mirror within the mesh.
- Downstream snapshot: djat-artlery-20260717 holds an earlier captured copy. That
  bundle is sealed and carries a forward pointer at
  `sidecars/mechanism-institute-root-pointer.v1.yaml` naming this copy as the
  authoritative mirror.

## Ownership rule

Origination equals root. The Mechanism Institute owns the 128 upstream mechanisms.
This bundle holds the authoritative mirror and does not claim ownership of them.
Net-new mechanisms minted in a specific bundle are owned by that bundle and only
cross-registered here. For example, metric perpetuals are owned by Tesseract Village
and the consent-first flow funding mechanisms are owned by djat-flow-funding-20261005;
both are cross-registered, never owned, by this bundle. No upstream mechanism prose
is altered, and no net-new mechanism is injected into `mechanisms-index.yaml`.
