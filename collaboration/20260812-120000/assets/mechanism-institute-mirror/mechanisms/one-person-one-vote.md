---
name: "One-Person One-Vote"
alias: "Democratic Voting"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/one-person-one-vote/"
captured_at: "2026-07-17"
---

# One-Person One-Vote // Democratic Voting

> Each participant has exactly the same voting power.

One-Person One-Vote (1p1v) governance implements a democratic system where each verified participant receives exactly one vote of equal weight on proposals. The mechanism requires robust identity verification to prevent Sybil attacks, typically using biometric data, social verification, or other proof-of-personhood solutions. This creates a governance layer separate from economic interests, where collective decisions reflect the preferences of individual participants rather than capital concentration. In contrast to token-weighted voting systems where influence scales with economic stake, this approach decouples governance power from financial investment, prioritizing human participation over capital contribution.

Proof of Humanity DAO pioneered the practical implementation of this concept in blockchain systems when it launched in 2021, founded by Santiago Siri and the Democracy Earth Foundation. The system combined video submission with social vouching to create a Sybil-resistant registry of unique humans. This innovation enabled a governance structure that uses verified human identities rather than token holdings as the basis for voting rights.

**Advantages**

- Resistance to Plutocracy: Prevents wealth concentration from dominating governance decisions, ensuring all participants have equal influence regardless of economic status.

**Limitations & Risks**

- Verification Overhead: Requires robust identity verification infrastructure and processes.
- Privacy Tradeoffs: Balancing voter privacy with identity verification creates technical challenges.
- Participation Barriers: Identity verification requirements may discourage casual participants.
- Incentive Misalignment: May discourage capital contribution.

**Design Considerations**

- Verification Methods: Define identity verification mechanisms that are Sybil-resistant yet accessible. Approaches include biometric authentication (e.g., facial recognition or fingerprint scanning), government-issued ID verification (linked to decentralized identity systems), or social vouching (web-of-trust models like Proof of Humanity).
- Verification Frequency: Determine the frequency of identity re-verification to maintain security without deterring ongoing participation. Options include one-time, periodic, or dynamic re-verification (triggered by inactivity or suspicious behavior).
- Privacy-Protection: Implement systems that safeguard voter privacy, using techniques such as zero-knowledge proofs (ZKPs).
- Vote Delegation: Decide whether to enable delegation. If allowed, ensure non-transitive delegation (to prevent power accumulation through multi-layered delegation chains) and time-bound delegation (requiring periodic re-authorization to prevent dormant influence).

## Resources

- [One man, one vote (Wikipedia)](https://en.wikipedia.org/wiki/One_man,_one_vote)

## Examples

### Sweat Economy

Link: https://sweateconomy.com/

Sweat Economy implemented its "one person, one vote" mechanism in April 2023 for a governance vote to allocate 100 million SWEAT tokens, allowing each eligible liquid token holder—excluding team members, investors, and founders—one equal vote regardless of their SWEAT holdings, conducted directly within the Sweat Wallet app on the NEAR Protocol. This broke from traditional token-weighted voting by ensuring fairness across its 15 million token holders, deciding between staking rewards or burning tokens to influence supply, with the process designed for accessibility and transparency.

### Optimism Citizens' House

Link: https://optimism.io/

Implemented as part of Optimism's bicameral governance system, the Citizens' House gives equal voting power to each verified human participant. Working alongside the token-weighted Token House, this structure balances democratic principles with economic incentives, creating a hybrid governance model that addresses the limitations of both pure one-person-one-vote and pure token-weighted systems.

### Proof of Humanity DAO

Link: https://proofofhumanity.id/

Voted on Human Improvement Proposals (HIP) on Snapshot, where every user registered in the Proof of Humanity registry had one vote which they could cast directly or delegate to another verified user. Delegations were not transitive, making this not strictly an example of liquid democracy but delegate democracy. In 2022, the DAO decided delegations should be quadratic.
