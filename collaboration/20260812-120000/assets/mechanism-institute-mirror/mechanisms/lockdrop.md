---
name: "Lockdrop"
categories:
  - "Allocation"
source_url: "https://mechanism.institute/library/lockdrop/"
captured_at: "2026-07-17"
---

# Lockdrop

> Participants lock external assets in a smart contract for a specified period to receive new tokens proportionally to their commitment.

In a lockdrop, participants deposit tokens such as ETH or USDC into a smart contract for a predetermined duration, typically from days to months. The allocation of new tokens is determined by two primary factors: the amount locked and the lock-up duration, with longer commitments generally resulting in higher rewards. At the end of the lock period, participants receive their original tokens back and their allocation of the new project's tokens. Some variations include "signaling" without locking.

Lockdrops emerged as an evolution of airdrops, explicitly addressing the problem of passive or opportunistic token recipients who immediately sell their tokens by requiring participants to demonstrate commitment through locked capital. Commonwealth Labs pioneered this mechanism in 2018, and the first implementation took place on their Edgeware network. Since then, lockdrops have evolved, with projects like Astroport and Mars Protocol implementing variations that add liquidity bootstrapping auctions to enhance price discovery and prevent token dumping.

**Advantages**

- Enhanced Commitment: Creates a more engaged user base by requiring active participation and skin-in-the-game through token locking.
- Fair Distribution: Enables wide token distribution in a Sybil-resistant manner, potentially achieving better decentralization metrics.

**Limitations & Risks**

- Lack of Price Discovery: Participants commit capital before the new token launches or trades, making it difficult to assess the value of their commitment versus potential returns.
- Capital Inefficiency: Participants cannot participate in other activities with their locked assets, potentially missing market opportunities.
- Plutocracy: The need to lock substantial assets for extended periods creates an accessibility barrier for smaller participants, potentially leading to concentrated token distribution among larger holders.

**Design Considerations**

- Lock Duration Tiers: Structure lock-up options to balance participation and incentive alignment. Options include fixed-term tiers (e.g., 1-month, 6-month, 12-month locks with increasing multipliers), rolling unlocks, where participants can extend locks to earn additional rewards, and time-weighted multipliers, increasing rewards non-linearly for longer commitments.
- Distribution Formula: Ensure fair reward allocation while preventing manipulation. Consider linear weighting, where token rewards scale proportionally with lock size and duration, exponential incentives, where longer commitments earn disproportionately higher rewards, and diminishing returns curves, capping rewards to reduce the advantage of large commitments.

## Resources

- [What is a Lockdrop? (Commonwealth Labs)](https://medium.com/commonwealth-labs/whats-in-a-lockdrop-194218a180ca)
- [What is a Lockdrop? (Gate Learn)](https://www.gate.io/learn/articles/what-is-a-lockdrop/455)

## Examples

### Edgeware Lockdrop

Link: https://docs.edgeware.wiki/edgeware-stack/lockdrop

Commonwealth Labs pioneered the lockdrop mechanism with Edgeware in 2019, distributing 90% of EDG tokens through a unique two-option system. Participants could either lock their ETH for 3, 6, or 12 months ("Lock") or signal their intent to participate without actually locking funds ("Signal"). The protocol allocated 4.5% of tokens to Commonwealth Labs for development, while the remaining tokens were distributed through the lockdrop.

### Astroport Lockdrop

Link: https://astroport.fi/

Implemented a two-phase token launch mechanism. Phase 1 consisted of a 7-day lockdrop where users could commit Terraswap LP tokens with lock periods of up to 1 year, with longer locks receiving higher rewards. The protocol distributed 7.5% of total ASTRO supply through this mechanism. Phase 2 featured a Liquidity Bootstrap Auction where lockdrop participants could commit their ASTRO tokens to an ASTRO-UST pool, while others could provide UST, establishing initial price discovery and liquidity. LP shares from Phase 2 were locked and vested linearly over 3 months.
