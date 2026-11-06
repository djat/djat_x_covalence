---
name: "Optimistic Governance"
alias: "Resistance Voting"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/optimistic-governance/"
captured_at: "2026-07-17"
---

# Optimistic Governance // Resistance Voting

> Proposals automatically pass unless sufficient opposition is raised within a predetermined period, inverting traditional voting dynamics by focusing on objections rather than support.

Optimistic Governance sets a default "pass" state for all proposals, requiring active opposition to prevent implementation. When a proposal is submitted, it enters an objection period during which participants can vote against it. If the total opposition remains below a predefined threshold by the end of this period, the proposal is adopted. This approach shifts the burden of action from supporters to opponents, potentially reducing voter apathy for routine decisions while maintaining safeguards against controversial changes through the objection mechanism.

The concept originates from sociocracy, developed by Gerard Endenburg in the Netherlands during the 1970s, in which proposals are accepted when there is no "reasoned objection," meaning no one presents a substantial reason why it should not proceed. This methodology developed as a more efficient alternative to consensus decision-making, which can be slow and cumbersome. Voting platforms Snapshot and Tally first made optimistic governance available for onchain governance. Uma incorporates this principle into its “optimistic oracle” system, where data outputs are considered valid unless challenged. Optimistic rollups are another extension of this concept, where state transitions are presumed valid unless proven fraudulent within a challenging period.

**Advantages**

- Reduced Voter Fatigue: Eliminates the need for constant affirmative voting on routine matters, preserving voter attention for controversial decisions.
- Faster Execution: Proposals can execute automatically after the objection period, compared to traditional quorum-based systems that may require multiple voting rounds.

**Limitations & Risks**

- Risk of Unnoticed Proposals: Participants might miss important proposals during the objection period, leading to unchallenged implementations.

**Design Considerations**

- Objection Period: Set the challenge window to balance speed and oversight. Short periods (24–48h) enable quick execution but risk missed objections, while longer periods (7–14 days) improve scrutiny but slow decisions.
- Opposition Threshold: Define the opposition level needed to block proposals. Fixed thresholds (e.g., 10% of supply) ensure predictability, while dynamic thresholds adjust based on participation.
- Stake Requirements: Use bonding to deter spam and bad-faith objections. Proposal creators stake tokens, slashed upon challenge, while objectors must stake to prevent excessive disputes, with slashing for invalid objections.

## Resources

- [The Difference Between Whole-Group Consensus and Dynamic Governance (Sociocracy for All)](https://www.sociocracyforall.org/the-difference-between-whole-group-consensus-and-dynamic-governance-sociocracy/)

## Examples

### Tally Optimistic Governance

Link: https://www.tally.xyz/

As a governance tool, Tally allows DAOs to implement a tailored optimistic governance by combining its Optimistic Governor, Veto Governor, and Timelock smart contracts. Based on proposal categories, DAOs can customize opposition thresholds and challenge periods. For instance, a DAO might set a higher opposition threshold (e.g., 10%) for treasury decisions while maintaining a lower threshold (e.g., 1%) for social decisions. The system integrates with onchain execution, automatically processing proposals that survive the challenge period without sufficient opposition.

### Optimism Security Model

Link: https://www.optimism.io/

Employs an optimistic rollup architecture where all state transitions are assumed to be valid unless challenged within a 7-day dispute period. Fraud proofs allow validators to challenge invalid state transitions, ensuring security while enabling scalability by moving computation offchain.

### Snapshot Optimistic Quorum

Link: https://snapshot.org/#/

As a governance tool, Snapshot introduced an optimistic quorum as a voting strategy where proposals pass automatically if they receive minimal opposition (typically less than 1% of voting power) within the voting period.

### UMA Optimistic Oracle

Link: https://uma.xyz/

Applies the optimistic model to data validation. Rather than requiring immediate verification of every data submission, UMA’s system assumes data is correct unless challenged. When a proposer submits a price or other data point, it is automatically accepted after a predefined challenge period (often 2 hours) unless a dispute is raised. If challenged, the dispute escalates to UMA’s Data Verification Mechanism (DVM), where token holders vote to determine the correct value.
