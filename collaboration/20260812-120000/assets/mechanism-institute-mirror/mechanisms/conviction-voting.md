---
name: "Conviction Voting"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/conviction-voting/"
captured_at: "2026-07-17"
---

# Conviction Voting

> Calculates voting power as a function of tokens committed and time locked, allowing proposals to pass once they accumulate sufficient conviction from stakeholders.

Conviction voting creates a continuous preference signaling system where voting power accumulates over time rather than being measured at a single point. Participants lock their tokens behind proposals they support, with the voting power (conviction) building according to a mathematical function. This mechanism creates a signal that strengthens the longer tokens remain committed to a proposal. The system allows stakeholders to reallocate their tokens at any time, but doing so resets the conviction building process for their new allocation. Proposals pass automatically when they accumulate sufficient total conviction to cross a predefined threshold, which can be adaptive based on factors such as proposal size, resource allocation, or system-wide parameters.

This mechanism emerged as a response to the limitations of time-boxed token governance, aiming to prioritize the strength and persistence of community preferences over time instead of mere token ownership. The theoretical foundation was established in 2018 by Michael Zargham in his paper on governance as “sensor fusion”, where humans are the social sensors, continuously broadcasting and updating preferences fused into an aggregated signal. Commons Stack implemented the first MVP in 2019 in collaboration with Block Science, and in 2020, 1Hive brought the mechanism into production with their Gardens framework, which they used to govern their treasury.

**Advantages**

- Natural Prioritization: Proposals that genuinely resonate with the community naturally accumulate conviction faster, creating an organic filtering mechanism for competing initiatives.
- Collusion Resistance: Vote buying becomes prohibitively expensive as attackers must continuously maintain influence rather than simply purchasing votes once.
- Parallel Decisions: Multiple proposals can be considered simultaneously without forcing artificial consensus, allowing for more organic resource allocation.

**Limitations & Risks**

- Gaming: Strategic actors might time their stake withdrawals to manipulate conviction thresholds at critical moments, especially in smaller systems.
- Conviction Inertia: Strong early support for proposals might create excessive momentum that's difficult to reverse even if new information suggests the proposal should be reconsidered.
- Resource Lock-up: Participants must keep tokens staked to maintain conviction, which could reduce liquidity and participation in other protocol activities.

**Design Considerations**

- Conviction Function: Define how conviction builds over time by selecting an appropriate accumulation curve. A linear function provides predictable scaling, while a sigmoid function slows early conviction growth but accelerates as support persists, preventing manipulation through short-term token locking. Consider decay mechanisms to allow conviction to gradually erode if stakeholders disengage.
- Threshold Curves: Establish how proposal thresholds adapt based on their funding size or impact. A quadratic threshold ensures smaller proposals pass with less conviction while larger proposals require disproportionately higher support, preventing resource monopolization. Implementing dynamic threshold adjustments based on available treasury funds can prevent overcommitment.

## Resources

- [A Brief History of Conviction Voting (Michael Zargham)](https://medium.com/block-science/a-brief-history-of-conviction-voting-ad4ca4eb4aee)
- [Sensor Networks and Social Choice (Michael Zargham)](https://github.com/BlockScience/conviction/blob/master/social-sensorfusion.pdf)
- [Conviction Voting: A Novel Continuous Decision Making Alternative to Governance (Jeff Emmett)](https://blog.giveth.io/conviction-voting-a-novel-continuous-decision-making-alternative-to-governance-aa746cfb9475)
- [Trust minimized, off-chain conviction voting (Joel Thorstensson)](https://blog.ceramic.network/trust-minimized-off-chain-conviction-voting/)
- [Conviction Voting (P2PF Wiki)](https://wiki.p2pfoundation.net/Conviction_Voting)

## Examples

### 1Hive Garden

Link: https://gardens.1hive.org/#/home

Offers several key parameters to manage proposal support and fund allocation: “convictionGrowthHours” controls how quickly support for a proposal charges up over time, with a lower number allowing faster buildup of conviction. The “spendingLimit” parameter restricts proposals to requesting no more than a certain percentage of the total funds available, limiting the maximum financial impact any single proposal can have. The “minThreshold” ensures that all proposals meet a minimum conviction threshold, preventing spam and ensuring proposals have significant backing. Lastly, the “minEffectiveStake” defines the minimum percentage of total token supply that must be active in voting to validate the conviction calculations, ensuring a broad base of support.

### Polkadot

Link: https://polkadot.com/

In its new OpenGov framework, implements conviction voting where users can vote "Aye," "Nay," "Split," or "Abstain" on referenda, with voting power calculated by multiplying token amount by a conviction multiplier. The multiplier increases based on how long users lock their tokens, with one lock period being 28 days and the multiplier doubling up to six times for longer lock periods. Locked tokens remain available for staking but cannot be transferred. This mechanism prevents vote buying and gives smaller token holders the opportunity to increase their voting influence through longer lock-up commitments, with referenda typically running for 28 days unless fast-tracked by the Technical Committee.
