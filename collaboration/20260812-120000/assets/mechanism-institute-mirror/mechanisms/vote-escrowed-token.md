---
name: "Vote-Escrowed Token"
alias: "Time-Locked Voting"
categories:
  - "Value Capture"
  - "Governance"
source_url: "https://mechanism.institute/library/vote-escrowed-token/"
captured_at: "2026-07-17"
---

# Vote-Escrowed Token // Time-Locked Voting

> Grants non-transferable governance or economic rights in proportion to quantity and duration of tokens locked.

Participants lock tokens in escrow for a predetermined period to receive vote-escrowed tokens (veTokens) that confer governance and economic rights but cannot be transferred during the lockup period. The longer the lock duration, the greater the number of veTokens issued.

Curve Finance introduced veTokens in 2020, pioneering a model that has since been widely adopted across DeFi. The mechanism gained significant traction as it addressed the limitations of simple token voting, which allowed large holders to manipulate decisions for short-term financial gain. Notable innovations came from projects like Balancer, which extended the model by enabling participants to lock LP tokens instead of base tokens. This created a hybrid system that preserved liquidity while maintaining the benefits of time-weighted commitments.

**Advantages**

- Reduces Short-termism: Creates a direct relationship between commitment duration and weighting influence by long-term skin-in-the-game.
- Supply Control: Reduces circulating supply through lock-ups, potentially reducing short-term sell pressure and supporting token value.

**Limitations & Risks**

- Early Exit Limitations: Lack of exit options during lock-up periods may deter participation from risk-averse or liquidity-sensitive participants.

**Design Considerations**

- Lock Parameters: Define the lock duration curve to balance long-term commitment with flexibility. Linear weighting (e.g., a 4-year lock grants 4x the power of a 1-year lock) is common, but non-linear models (e.g., logarithmic scaling) can reduce extreme advantages for max-lockers while still rewarding commitment.
- Exit Mechanisms: Consider bonded exits (early unlocks which require forfeiting part of the stake) or liquid wrappers (synthetic tokens that represent veTokens and can be traded separately) to improve participation without undermining lock-up incentives.

## Resources

- [To ‘ve’ or not to ‘ve’ – What are veTokens? (Callen)](https://wintermute.com/to-ve-or-not-to-ve-what-are-vetokens)
- [What is veTokenomics and how does it work? (Onkar Singh)](https://cointelegraph.com/news/what-is-vetokenomics-and-how-does-it-work)
- [What are veTokens and Understanding veTokenomics (Kofi J)](https://www.coingecko.com/learn/vetokens-and-vetokenomics)

## Examples

### Curve veCRV

Link: https://curve.readthedocs.io/dao-vecrv.html

Introduced the original veToken model with veCRV, implementing a system where users lock CRV tokens for one week to four years to receive voting power and economic rights. The mechanism uses a linear decay formula where voting power decreases as the lock period approaches expiration. For instance, locking 4000 CRV for one year provides the same voting power as 2000 CRV locked for two years. The system includes slope calculations and epoch tracking to manage voting power without requiring periodic user check-ins. Users can increase their lock amount or extend their lock period, but cannot withdraw tokens until the lock expires.

### Balancer veBAL

Link: https://forum.balancer.fi/t/introducing-vebal-tokenomics/2512

Instead of locking the native BAL token directly, users must provide liquidity to an 80/20 BAL/ETH pool and lock the resulting Balancer Pool Tokens (BPT). This design maintains BAL's liquidity while creating stronger protocol alignment. Balancer limits the maximum lock period to one year. The system distributes 75% of protocol revenues to veBAL holders and uses a gauge system for liquidity mining where veBAL holders vote on pool incentives across multiple chains.
