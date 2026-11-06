---
name: "Slashing"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/slashing/"
captured_at: "2026-07-17"
---

# Slashing

> Penalizes participants by deducting a portion of their staked assets when they violate established rules or fail to perform required duties.

Slashing is a deterrent to malicious or negligent behavior by imposing financial penalties on participants for misbehavior or non-compliance. The mechanism requires participants to post collateral in exchange for the opportunity to earn rewards through protocol participation, with smart contracts automatically reducing or confiscating this collateral when violations are detected. Penalties typically scale with the severity of the breach and the potential damage to the system, ranging from minor stake reductions to complete stake forfeiture. The deducted assets may be burned, redistributed to honest participants, or sent to a common treasury. The mechanism often includes delays before complete penalty execution, allowing for appeal processes or technical issue resolution while maintaining deterrence.

This mechanism resembles economic penalty systems used in traditional financial markets, where market makers and clearinghouses must post collateral that can be seized for rule violations. In conventional exchanges, this takes the form of margin requirements and default funds that are forfeited upon breach of trading rules. The mechanism gained prominence with advanced Proof of Stake (PoS) blockchain networks like Tezos (2018) and Cosmos (2019), reaching mainstream adoption with Ethereum's PoS transition (2022). In PoS blockchains, actions such as double-signing, proposing conflicting blocks, or prolonged inactivity can trigger slashing penalties, ensuring participants bear a cost for behavior that could jeopardize network security or reliability. The mechanism has evolved beyond validator penalties to address trust problems in onchain systems, such as event attendance (Kickback) and Sybil resistance (Gitcoin).

**Advantages**

- Immediate Consequences: Unlike reputation systems or time-delayed penalties, slashing provides instant economic punishment that directly impacts malicious actors.
- Proportional Deterrence: The stake-based nature ensures that larger validators face correspondingly larger penalties, creating balanced incentives across different participant sizes.
- Self-Executing: Compared to manual penalty systems or governance-based punishments, slashing executes automatically through smart contracts without active intervention.

**Limitations & Risks**

- Barrier to Entry: Requiring staked assets excludes participants without sufficient capital from engaging in the system.
- Wrongful Slashing: Honest participants may be penalized for network issues, bugs, or misconfigurations.
- Recovery Challenges: Unlike temporary penalties or reputation damage, slashed assets are permanently lost, making it difficult for honest validators to recover from technical failures.

**Design Considerations**

- Slashing Conditions: Clearly define violations and differentiate between intentional misconduct and honest errors.
- Penalty Severity: Balance deterrence with fairness. Consider proportional stake reductions (scaling penalties by stake size), penalty multipliers (increasing sanctions for repeat offenses), and staking cooldowns (forcing slashed participants to wait before rejoining).
- Dispute Resolution: Provide appeals to mitigate wrongful slashing.
- Collateral Options: Diversify penalties beyond financial loss. Consider reputation-based slashing (loss of governance rights instead of assets), NFT-based collateral (revocable non-transferable credentials), and protection markets (coverage pools refunding slashed participants in verifiable honest errors).

## Resources

- [The cryptoeconomics of slashing (Sreeram Kannan & Soubhik Deb)](https://a16zcrypto.com/posts/article/the-cryptoeconomics-of-slashing/)
- [Understanding Slashing in Ethereum Staking: Its Importance & Consequences (Consensys)](https://consensys.io/blog/understanding-slashing-in-ethereum-staking-its-importance-and-consequences)
- [Slashing (Binance Academy)](https://academy.binance.com/en/glossary/slashing)

## Examples

### Gitcoin Slashing Engine

Link: https://www.gitcoin.co/

A proof-of-concept mechanism designed to enhance sybil resistance within Gitcoin’s ecosystem by penalizing fraudulent accounts attempting to exploit identity-based systems like Gitcoin Passport. Participants can stake Gitcoin’s native token (GTC) to become guardians, gaining the ability to flag accounts they suspect to be sybils. The system requires a quorum of guardians or a predefined staking threshold—set dynamically by Gitcoin’s DAO—to confirm a claim before slashing occurs, ensuring collective validation and reducing the risk of false positives. If a flagged account is confirmed as a sybil, it is penalized by losing access to associated resources, while malicious or inaccurate guardians can themselves be slashed through a community vote mechanism.

### KickBack

Link: https://kickback.events/

Uses slashing to enforce attendance in RSVP-based events. Participants stake tokens when registering, which are forfeited if they fail to attend and distributed among those who showed up. This ensures commitment and reduces free-riding behavior, aligning incentives in decentralized event coordination.

### Ethereum 2.0

Link: https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/#slashing

Implements a three-tiered slashing mechanism with escalating penalties based on violations and network conditions. Violations like double signing or surround voting trigger an immediate base penalty of 1/32 of the validator’s effective balance (~1 ETH), followed by a 36-day removal period with ongoing missed attestation penalties of ~8,000 GWei every 6.4 minutes. The correlation penalty, applied on day 18 of the removal period, scales with the number of validators slashed within the same window, ensuring coordinated attacks or widespread failures result in severe penalties, up to the loss of the entire stake if one-third or more validators are slashed within 36 days. In addition to slashing, Ethereum 2.0 employs an inactivity leak mechanism to penalize validators who fail to participate during critical periods, progressively reducing their balance to incentivize re-engagement or removal, thereby ensuring network health and recovery.
