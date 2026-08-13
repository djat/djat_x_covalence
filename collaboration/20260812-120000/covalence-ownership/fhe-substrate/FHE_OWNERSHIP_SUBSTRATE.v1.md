# Technique — Covalence.FheOwnershipSubstrate@v1

## Intent

Fully homomorphically encrypted ownership and prize allocation substrate:
private baseline rates, encrypted evaluations, and composable allocation
strategies without revealing individual submissions until parties consent.

## Prior art (attributed)

| Artifact | Role |
|---|---|
| `Covalence/covalence-prizes` | FHEVM Hardhat — PrizeManager, PrizeContract, LinearAllocationStrategy |
| `Covalence/covalence-prizes-fhevm-main.zip` | Packaged prior art |
| `Covalence/fheauction-main.zip` | Related FHE auction experiment |
| `Covalence/2024april_experiment-main.zip` | April 2024 off-chain FHE experiment |
| CoTable PDF | Stakeholder roster + waterfall + FHE valuation narrative |
| **Orpheus** | Prizes system development — primary technical credit |

## Normative constraints

1. Attribution ledger entries MUST credit all Covalence collaborators when used.
2. Encrypted inputs MUST NOT be decrypted without party consent or Sealed Accord scope.
3. This phase encodes substrate structure — live deployment is optional later.
4. No IP content from Notion or CoTable is encoded in hypergraph nodes in this bundle.
