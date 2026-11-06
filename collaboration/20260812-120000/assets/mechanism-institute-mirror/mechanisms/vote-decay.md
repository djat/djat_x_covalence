---
name: "Vote Decay"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/vote-decay/"
captured_at: "2026-07-17"
---

# Vote Decay

> Reduces voting power over time or based on participation metrics to ensure influence reflects recent engagement and active contribution.

Vote decay implements a time-based dilution of governance power that gradually reduces a participant's influence unless they actively engage with the system. The mechanism applies a mathematical decay function—typically exponential, linear, or half-life based—to voting power after an initial grace period. Without specific governance actions like voting, proposing, or delegating, a participant's effective voting weight diminishes according to the configured decay rate. The decay can be temporarily halted or reset entirely when participants perform qualifying governance activities, creating an ongoing incentive for active participation. This creates a self-regulating governance ecosystem where influence reflects recent engagement rather than just token holdings or historical contributions, ensuring that decision-making power remains with actively engaged stakeholders.

EOSIO pioneered blockchain implementation of vote decay in 2018 with their delegated proof-of-stake system where voting power halves annually unless votes are recast. That same year, Colony implemented its reputation system, where contribution-based influence decayed by approximately half every 3.5 months without active participation.

**Advantages**

- Dynamic Representation: Ensures governance power reflects current rather than historical participation and contribution.
- Reduced Stagnation: Prevents accumulation of permanent voting power by requiring ongoing engagement to maintain influence.
- Predictable Dilution: Creates foreseeable changes in voting power distribution, allowing participants to plan their engagement.

**Limitations & Risks**

- Participation Burden: Regular engagement requirements may be demanding for participants, potentially leading to governance fatigue.
- Power Concentration: Highly active minorities could gain disproportionate influence if others fail to maintain participation.
- Computational Intensity: Can be more resource-intensive to track and calculate compared to simpler inflationary mechanisms that reward active participants with tokens.

**Design Considerations**

- Decay Formula: Choose between linear decay for a steady decline, exponential decay for a sharper initial drop that stabilizes over time, or half-life decay where power is reduced by a set percentage at fixed intervals. Consider dynamic decay, which accelerates or slows based on governance participation trends.
- Participation Metrics: Define qualifying actions such as voting, proposal creation, delegation, or active forum engagement to reset or slow decay. Implement tiered decay resets, where different levels of participation restore different percentages of voting power.
- Delegation System: Establish whether delegated voting power decays independently from the original holder or whether decay propagates through delegation chains. Consider implementing minimum engagement delegation, where inactive delegates automatically return voting power to their delegators.

## Examples

### Colony Reputation System

Link: https://colony.io/

Proposes a system for decentralized governance where reputation is quantified based on work performed and contributions made, but unlike tokens, it cannot be transferred and must be continually earned through active participation. Reputation decays over time at a rate where it halves every approximately 3.5 months (every 600,000 blocks).

### EOSIO

Link: https://medium.com/@auroraeos/understanding-eos-vote-decay-e50c58b56658

Utilized a vote decay system where voting power halves annually unless votes are recast weekly. The system uses a base time of January 1st, 2000, and implements increasing weights for future votes to manage computational efficiency.

### Lazy Summer Protocol

Link: https://summer.fi/

Voting power decays linearly by 10% annually after a 60-day grace period. Delegation is permitted up to two levels deep, with the delegated voting power inheriting the lowest decay factor in the delegation chain. Users can reset their decay factor to full by engaging in governance activities such as proposing new governance measures, voting on existing proposals, delegating voting power, cancelling proposals, or executing governance decisions.
