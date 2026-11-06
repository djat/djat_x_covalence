---
name: "Fair Ranking"
categories:
  - "Data"
source_url: "https://mechanism.institute/library/fair-ranking/"
captured_at: "2026-07-17"
---

# Fair Ranking

> Token-based curation system where content ranking is determined by stake weight, with a downvoting mechanism that makes highly-ranked content proportionally easier to challenge.

In Fair Ranking, users stake tokens to upvote content, increasing its ranking. Staked tokens generate votes according to an exponential voting curve, with the cost of minting new votes increasing as more votes are cast. Users can also downvote content, and the cost to do so is inversely proportional to the amount staked, creating a natural balance where heavily-staked content becomes increasingly vulnerable to community challenges. When users downvote, their tokens are transferred directly to the content creator being downvoted, creating an economic feedback loop that helps maintain ranking equilibrium.

The concept was developed by Andy Tudhope and first implemented by the platform [Dap.ps](http://Dap.ps) in 2019. Fair Ranking innovated on traditional stake-weighted systems by introducing dynamic vote pricing and partial stake availability for vote minting. This design addressed common issues in token-based curation systems, such as plutocratic control and vote manipulation, while maintaining simple "Reddit-like" interfaces that users understand intuitively.

**Advantages**

- Self-Balancing: The inverse relationship between stake size and downvote cost prevents content from being unchallengeable while still allowing significant stakes to carry weight.
- Attacks Resistance: Since downvoted content creators receive the tokens used for downvotes, adversarial attacks are economically disincentivized, reducing the effectiveness of Sybil and griefing attacks.
- Incentive Alignment: The partial stake lockup reduces token circulation, which can align incentives for long-term holders and stabilize the token economy.

**Limitations & Risks**

- Early-Ranked Entrenchment: High-ranking content that accumulates significant stake may become disproportionately expensive to downvote, leading to potential stagnation and centralization of attention.
- Economic Barriers: Users must stake tokens to engage, which can create accessibility issues, particularly in ecosystems where tokens have high market value.
- Price Volatility: The dynamic cost of votes, influenced by the exponential pricing curve, may lead to unpredictable and potentially prohibitive costs for late-stage voters.
- Downvoting Attacks: Although downvoted creators receive tokens, this mechanism may still be exploited for targeted reputation attacks, where well-funded actors manipulate rankings to suppress competition.

**Design Considerations**

- Token Liquidity vs. Lockup: Design a balance between staked tokens remaining locked in the system and ensuring sufficient liquidity for new participants. Consider partial unlocking, where a percentage of staked tokens can be withdrawn periodically while maintaining voting power.
- Vote Influence: Define how stake translates into ranking impact to prevent dominance by early voters. Implement logarithmic or quadratic vote scaling to reduce marginal influence as stake increases, ensuring content does not become permanently entrenched at the top.
- Downvote Cost: Fine-tune the stake-to-downvote ratio to ensure that ranking corrections remain feasible without enabling excessive volatility or manipulation.
- Temporal Dynamics & Rank Decay: Implement mechanisms such as time decay, periodic resets, or epoch-based adjustments to prevent stagnation in rankings and ensure continued competition for visibility.
- Sybil & Collusion Resistance: Consider mechanisms to mitigate the formation of voting cartels or strategic coordination that could game the ranking system like onchain identification solutions or correlation discounts/bridging bonuses.

## Resources

- [TechTalk: DApp Curation (Andy Tudhope)](https://www.youtube.com/watch?v=82wMcgHSej0)

## Examples

### Dap.ps

Link: https://observablehq.com/@andytudhope/embedded-discover

Implemented the original Fair Ranking mechanism for dApp discovery. The system used SNT tokens with an exponential curve that minted virtual votes based on staked amounts. When users staked SNT to rank their dApp, the contract would calculate available votes using a ceiling of 1.6% of total SNT supply (~1.09M SNT) to prevent single-party dominance. The cost to downvote decreased as more SNT was staked, creating an equilibrium where highly-ranked dApps became increasingly vulnerable to community challenges. All downvote costs were sent directly to dApp developers, providing compensation even when targeted by coordinated downvoting campaigns.
