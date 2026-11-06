---
name: "Work Token"
alias: "Stake-for-Access"
categories:
  - "Value Capture"
source_url: "https://mechanism.institute/library/work-token/"
captured_at: "2026-07-17"
---

# Work Token // Stake-for-Access

> Requires participants to stake tokens as collateral to perform work within a system, with rewards and work opportunities distributed based on relative stake amounts.

Work tokens require service providers to have "skin in the game" through staked tokens before being allowed to perform work. The staked tokens serve as collateral that can be slashed if providers act maliciously or deliver poor service, while honest work is rewarded through fees and token emissions. This creates strong economic incentives for high-quality service provision and helps prevent Sybil attacks by requiring upfront capital commitment.

This concept bears resemblance to web2 licensing and franchise systems, where businesses must meet certain capital and operational requirements to participate in the system. Within web3, work tokens emerged as a response to the challenges faced by early utility tokens, which struggled to establish direct and lasting links between token demand and network activity. Augur pioneered this mechanism in 2015 by requiring providers to stake their REP tokens to participate in outcome reporting and dispute resolution for prediction markets. Since then, work tokens like Filecoin and Livepeer have become widespread within Descentralized Physical Infrastructure (DePin).

**Advantages**

- Incentive alignment: Aligns token value with network utility, creating a sustainable feedback loop between participation and economic incentives.
- Sybil Resistance: Requires participants to have a financial stake, reducing the likelihood of attack by making it cost-prohibitive.
- Quality Assurance: Encourages high-quality work through economic penalties for misbehavior or underperformance.

**Limitations & Risks**

- Entry Barrier: High staking requirements and volatile prices may exclude smaller participants from participating.
- Centralization: Wealthy participants may accumulate disproportionate network influence through large stakes.
- Liquidity Trade-off: Participants must lock up tokens, potentially reducing liquidity and secondary market activity.

**Design Considerations**

- Stake Parameters: Define minimum stake requirements that ensure security while allowing broad participation. Consider dynamic adjustments based on network size or demand, where requirements fluctuate with available storage capacity.
- Reward Distribution: Implement performance-based rewards, using metrics like uptime, accuracy, or efficiency to allocate payouts. Use tiered multipliers or reputation scoring to favor consistent, high-quality contributions while penalizing unreliable participants.
- Slashing Conditions: Establish clear misconduct penalties, with different severity levels (e.g., partial slashing for minor faults, full slashing for malicious actions). Introduce gradual slashing to allow time for dispute resolution before irreversible penalties.
- Delegation: Consider allowing stake delegation to service providers, where passive token holders can delegate their stake in exchange for a share of earnings. Implement slashing delegation—where delegators share in provider penalties—to prevent misaligned incentives.
- Provider Caps: The set of active providers may be unbounded, statically bounded, or dynamically bounded based on network conditions such that sufficient supply is available while maintaining profitability for providers.

## Resources

- [New Models for Utility Tokens (Kyle Samani)](https://multicoin.capital/2018/02/13/new-models-utility-tokens/)

## Examples

### Filecoin

Link: https://filecoin.io/

Requires storage providers to stake FIL tokens as collateral to participate and earn rewards. Using Proof-of-Spacetime (PoSt), providers must submit zk-SNARK proofs during 30-minute WindowPoSt deadlines to verify storage availability and integrity, with penalties like slashing imposed for failures. FIL collateral requirements scale with storage volume and include mechanisms such as initial pledge collateral, block rewards as collateral, and deal-specific collateral to align incentives. Block rewards are distributed through WinningPoSt, where providers with more storage power are likelier to earn FIL.

### Augur

Link: https://hackernoon.com/a-deep-dive-into-augur-and-what-v2-holds-for-its-users-qr7y327t

First onchain prediction market launched on Ethereum in 2018, pioneering the use of REP tokens for market creation and resolution. Allowed users to create categorical markets with up to seven options or scalar markets for numerical outcomes, using a reporting system where REP token holders are incentivized to verify real-world outcomes.

### Livepeer

Link: https://www.livepeer.org/

Video computing network where token holders can stake their LPT to participate in the network as orchestrators or delegators. Orchestrators are node operators who perform video transcoding work. They stake LPT as collateral to signal their commitment to the network. Delegators are token holders who don't want to run nodes and delegate their LPT to orchestrators, sharing in the rewards. The network distributes newly minted LPT as rewards to participants based on their stake and work performed. Misbehaving orchestrators can have their stake slashed, providing an economic incentive for good behavior.

### Truebit

Link: https://truebit.io/

Computational oracle that uses work tokens to coordinate offchain computation verification. Solvers stake tokens to submit solutions to computational tasks, while verifiers can challenge incorrect solutions. The protocol implements a two-layer verification system: a consensus layer where anyone can object to faulty solutions, and an onchain incentive mechanism ensuring fair compensation for correct computations.
