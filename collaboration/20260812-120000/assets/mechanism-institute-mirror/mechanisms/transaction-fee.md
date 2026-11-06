---
name: "Transaction Fee"
categories:
  - "Value Capture"
source_url: "https://mechanism.institute/library/transaction-fee/"
captured_at: "2026-07-17"
---

# Transaction Fee

> A charge applied to each transaction that passes through a system.

Transaction fees are charges users make for the privilege of accessing and using a system's services. A certain amount is deducted from each transaction and typically redistributed to system operators or used to fund further development operations. Fees can take multiple forms, from flat to dynamic. The collected fees typically support system maintenance, reward key stakeholders, or contribute to protocol-owned liquidity.

The concept originated in traditional banking and commerce as a means to cover operational costs and generate profit. In Web 2.0, transaction fees became prevalent in platform marketplaces like Apple’s App Store, Amazon’s marketplace, and Airbnb. In the blockchain ecosystem, Bitcoin's block reward system pioneered transaction fees, where miners collect fees as an incentive for processing transactions. This model has been adopted beyond Layer 1 networks, particularly among DEXs and NFT marketplaces.

**Advantages**

- Reliable Revenue: Provides a reliable source of revenue for maintaining and scaling the system.
- Spam Prevention: Discourages unnecessary or malicious transactions by imposing a cost.
- Network Health: Dynamic fees help manage congestion and allocate resources efficiently.

**Limitations & Risks**

- Barrier to Participation: High fees can deter small-scale users or limit accessibility.
- Unpredictability: Dynamic fees can introduce uncertainty, especially during network congestion.
- Competitive Pressure: Users may migrate to alternatives with lower fees, and overly competitive fee structures might erode revenue or sustainability.

**Design Considerations**

- Fee Type: Choose between flat, percentage-based, or tiered fees depending on system goals. Consider hybrid models, such as minimum flat fees with percentage-based scaling for high-value transactions.
- Dynamic Adjustment**s**: Implement congestion pricing where fees increase during peak usage and decrease in low-traffic periods.
- Revenue Allocation: Determine how fees are split among stakeholders or saved as treasury reserves. Consider mechanisms like buyback-and-burn for value redistribution.

## Resources

- [What are Blockchain transaction fees and why they exist? (Scaling Parrots)](https://www.scalingparrots.com/en/blockchain-transaction-fees-what-is-it/)

## Examples

### Bitcoin Transaction Fees

Link: https://shs.hal.science/halshs-00951358v1/document

Implements dynamic fees where transaction costs fluctuate based on network congestion and block space demand. The fee calculation uses a "satoshi per byte" metric, where users pay based on their transaction's data size rather than the amount being transferred. During periods of high congestion, users compete for limited block space through a fee market, with miners prioritizing transactions offering higher fees per byte. This creates a self-regulating system where fees naturally adjust to balance network usage and transaction confirmation speed.

### dYdX Transaction Fees

Link: https://docs.dydx.exchange/concepts-trading/rewards_fees_and_parameters

For trading, it applies volume-based fees that differ whether you are a ‘maker’ (who provides liquidity by placing limit orders) or a ‘taker’ (who consumes liquidity by executing market orders). For makers with monthly volumes under $100,000, the platform offers zero trading fees to encourage participation. Above this threshold, maker fees range from 0.02% to 0%. For takers, fees span from 0.05% to 0.2%, with rates decreasing as trading volume increases. The platform also implements percentage-based fees for other services, including free deposits, a 0.1% fee for fast withdrawals of maximum $25,000, and a 1% liquidation fee. This comprehensive approach incentivizes higher trading volumes while maintaining platform sustainability.
