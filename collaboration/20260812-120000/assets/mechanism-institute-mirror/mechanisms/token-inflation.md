---
name: "Token Inflation"
alias: "Inflation Funding"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/token-inflation/"
captured_at: "2026-07-17"
---

# Token Inflation // Inflation Funding

> Increase in token supply distributed to participants as rewards for contributing to the system.

Token inflation is an incentive mechanism that systematically distributes newly created tokens to reward desired participant behaviors and bootstrap network effects. The mechanism defines token creation and distribution rules, typically targeting specific activities like network validation, liquidity provision, or protocol development. These rules can include fixed schedules, performance-based metrics, or dynamic adjustments based on system parameters. Participants who engage in incentivized activities receive new tokens, while those who don't face gradual dilution of their holdings.

Using inflation to incentivize behavior traces back to traditional monetary policy, where central banks adjust currency supply to influence economic activity and achieve policy objectives. Bitcoin adapted this concept in 2009 by creating the first programmatic, permissionless inflation system through its block reward mechanism, demonstrating how inflation could bootstrap network security without central coordination. Proof of Stake networks like Ethereum later refined this approach through inflation rates that vary over time through periodic protocol upgrades. In the DeFi ecosystem, Uniswap hardcoded perpetual inflation rates, while others like Yearn adopted governance-controlled inflation through discrete emissions proposals. Meanwhile, DAOs like dOrg have pioneered inflation models that dynamically adjust in response to contributor participation and value creation.

**Advantages**

- Bootstrap Participation: Provides strong early incentives for network participation when alternative revenue sources are limited.
- Capital Efficiency: Creates natural rewards for desired behaviors without requiring transaction fees or external funding sources.
- Aligned Incentives: Can effect value transfer from passive to active participants through dilution.

**Limitations & Risks**

- Value Dilution: Reduces purchasing power for non-participating token holders over time.
- Price Impact: Continuous token creation can create selling pressure if recipients regularly liquidate rewards.
- Balance Complexity: Determining optimal inflation rates that balance incentives with long-term value preservation is challenging.

**Design Considerations**

- Emission Schedule: Choose fixed, declining, or dynamic inflation rates based on network maturity and participation needs.
- Distribution Targeting: Define which activities earn inflation rewards. Consider staking-based rewards, liquidity mining incentives (rewards for market liquidity), or patronage dividends (distribution based on work contributions).
- Counterbalance Mechanisms: Offset inflationary pressure. Mechanisms include token burning (removing fees from supply), buybacks (protocols repurchasing tokens), and staking lockups (time-locked tokens to reduce sell pressure).
- Supply Caps: Determine whether inflation is capped or perpetual. Options include hard-capped models (fixed maximum supply), floating supply (governance-adjusted emissions), and inflation decay (gradual reduction in issuance).

## Resources

- [How do inflationary vs. deflationary token models affect market liquidity? (Tanuj Surve)](https://cointelegraph.com/explained/how-do-inflationary-vs-deflationary-token-models-affect-market-liquidity)
- [Cryptocurrency Inflation: Inflating Assets: Block Rewards and Their Effect on Cryptocurrency Value (Faster Capital)](https://www.fastercapital.com/content/Cryptocurrency-Inflation--Inflating-Assets--Block-Rewards-and-Their-Effect-on-Cryptocurrency-Value.html)

## Examples

### BTC Supply Curve

Link: https://charts.bitbo.io/inflation/

Pioneered programmatic inflation in blockchain through its mining reward system. Starting with 50 BTC per block, rewards halve approximately every four years, creating a diminishing inflation schedule. This model implements a deflationary approach with a fixed maximum supply of 21 million coins, making it the first example of programmatic monetary policy. Once the maximum supply is reached, no new tokens will be created, transitioning the system to a purely deflationary model.

### UNI Perpetual Inflation

Link: https://app.uniswap.org/

Demonstrates a hybrid approach to inflation through its governance token UNI. The protocol launched with a fixed supply of 1 billion tokens, followed by a 2% perpetual inflation rate after the initial four-year distribution period. This inflation mechanism funds ongoing protocol development and governance participation while maintaining long-term value alignment. The treasury-controlled distribution enables targeted liquidity mining programs and governance initiatives, creating a balanced approach between fixed and flexible supply management.

### dOrg Reputation Token

Link: https://www.dorg.tech/

Implements a continuous inflation model for its internal coordination as a service DAO. The DAO mints reputation tokens proportionally to revenue earned by contributors, creating an automatic ownership-attribution system. This approach ensures that ownership shares (percentage of all tokens held) accurately reflect ongoing contribution rather than just historical participation. While members who become inactive retain their existing tokens, they face natural dilution as new tokens are minted to active contributors, creating strong incentives for sustained participation.
