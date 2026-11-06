---
name: "Liquidity Bonding"
alias: "(3,3) Bonding"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/liquidity-bonding/"
captured_at: "2026-07-17"
---

# Liquidity Bonding // (3,3) Bonding

> Offers protocol tokens at a discount in exchange for liquidity provider tokens, typically involving a vesting period for token claims.

Liquidity bonding enables protocols to acquire long-term liquidity by exchanging native tokens at a discount for liquidity provider (LP) tokens. Users first provide liquidity to designated pools, receiving liquidity provider (LP) tokens, which they can then bond to the protocol in exchange for native tokens at below-market rates. The protocol enforces a vesting period during which tokens gradually become claimable to reduce short-term sell pressure. The mechanism typically incorporates dynamic pricing based on market conditions and protocol metrics to optimize capital efficiency and manage token supply.

The concept was pioneered by Olympus DAO in 2021, which introduced the idea of “Protocol Owned Liquidity” (POL). In contrast to liquidity mining programs, which incentivize external liquidity providers with token emissions, liquidity bonding allowed Olympus DAO itself to accumulate liquidity within its treasury. However, Olympus’ model was more complex than just liquidity bonding—it attempted to algorithmically regulate OHM’s price using a combination of staking rewards, liquidity bonding, and active treasury interventions based on the OHM/DAI exchange rate. This added reflexivity—when bond demand weakened, liquidity fell, accelerating OHM’s decline. Later projects, such as Olas Bonds, removed these algorithmic elements and focused solely on liquidity bonds, making the model more stable and sustainable.

**Advantages**

- Protocol Owned Liquidity: Enables protocols to accumulate permanent liquidity rather than relying on temporary incentives.
- Capital Efficiency: Generates protocol revenue through bond sales while maintaining sustainable liquidity.
- Aligned Incentives: Creates long-term alignment between liquidity providers and protocol success through vesting periods.

**Limitations & Risks**

- Opportunity Cost: Vesting periods lock up capital that could be deployed elsewhere.
- Price Impact: Large bonding events can create temporary market imbalances during vesting periods.
- Bonding Competition: High demand for bonds can create pressure to increase discount rates, potentially diluting token value.

**Design Considerations**

- Vesting Parameters: Balance lock-up duration and stability. Consider linear vesting (gradual unlocks to reduce sell pressure), cliff vesting (full lock-up before claimability), and dynamic vesting (adjusting unlock speed based on market conditions or liquidity health).
- Discount Calculation: Use dynamic pricing that adapts to market conditions. Consider auction-based bonding (users bid for discounts), and tiered discounting (larger commitments earn higher incentives while smaller bonds get lower discounts).
- Emission Control: Regulate bond availability to prevent excessive dilution. Consider bond caps (limiting issuance per period), revenue-based bonding (scaling availability with protocol earnings), and dynamic bonding curves (automatically reducing discounts as liquidity reserves grow).

## Resources

- [Attracting Capital via Bonding (Autonolous)](https://www.autonolas.network/blog/code-capital-attracting-capital-via-bonding)

## Examples

### KlimaDAO Liquidity Bonding

Link: https://www.klimadao.finance/

KlimaDAO applied the liquidity bond model to the voluntary carbon market, allowing users to deposit carbon-backed tokens (such as BCT) or liquidity provider (LP) tokens into the protocol’s treasury in exchange for discounted KLIMA tokens. This mechanism aimed to acquire Protocol Owned Liquidity (POL) while accumulating carbon assets, positioning KLIMA as a decentralized reserve currency for carbon credits. The protocol utilized dynamic bond pricing to adjust discounts based on demand and introduced inverse bonds, which let users redeem KLIMA for treasury assets when the token traded below its intrinsic value, helping to stabilize prices. Initially, KlimaDAO experienced rapid growth, attracting significant capital and driving up demand for carbon credits. However, like Olympus DAO, its model depended heavily on continuous bond sales and high Annual Percentage Yields (APY) to sustain participation. As market conditions shifted and demand for KLIMA bonds decreased, treasury inflows declined, leading to reduced protocol revenue and mounting sell pressure. This triggered a liquidity crunch, eroding the protocol’s reserves and causing KLIMA’s price to collapse from its early highs.

### Olas Network Liquidity Bonding

Link: https://olas.network/

Users first provide liquidity to the OLAS-ETH Uniswap pool and then exchange their LP tokens for discounted OLAS tokens through the protocol's bonding interface. The system features a 7-day vesting period before bonded tokens become claimable, and uniquely ties bond emissions to the protocol's development rewards mechanism - as ecosystem activity and developer contributions increase, the bonding capacity adjusts proportionally. This dynamic adjustment helps moderate token inflation while ensuring liquidity incentives remain aligned with actual protocol usage and growth.

### Olympus DAO Liquidity Bonding

Link: https://www.olympusdao.finance/

Olympus DAO pioneered the concept of liquidity bonds by allowing users to exchange LP tokens or stablecoins for discounted OHM tokens. This system created a feedback loop where bond sales increased treasury assets, which in turn raised the protocol’s reserve floor value and the perceived intrinsic value of OHM. At its peak, Olympus maintained ownership of 99.5% of its liquidity and attracted significant market attention due to its high Annual Percentage Yield (APY), which incentivized users to stake OHM rather than sell. However, the model was heavily reliant on continuous bond sales to sustain rewards and high APYs, making it susceptible to reflexivity. As market conditions shifted and demand for OHM bonds declined, liquidity dried up, reducing the protocol’s treasury value and leading to a collapse in OHM’s price. This decline was further exacerbated by speculative trading and sell pressure from participants who had primarily bonded to take advantage of short-term arbitrage rather than contribute to long-term liquidity stability. As confidence eroded, Olympus’ treasury reserves became insufficient to support OHM’s valuation, leading to a massive devaluation from its all-time highs.
