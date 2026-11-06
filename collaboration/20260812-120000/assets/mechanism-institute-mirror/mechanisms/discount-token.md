---
name: "Discount Token"
categories:
  - "Value Capture"
source_url: "https://mechanism.institute/library/discount-token/"
captured_at: "2026-07-17"
---

# Discount Token

> Grants holders reduced fees or preferential pricing on services based on their token holdings, creating a direct relationship between token ownership and service cost reduction.

Discount tokens function by establishing a tiered system where larger token holdings correspond to greater service discounts. The mechanism typically requires users to maintain a minimum token balance in their accounts to qualify for discounts, with the discount percentage increasing at predetermined holding thresholds. This creates a natural demand for the token as users seeking to minimize their service costs must acquire and hold it, potentially leading to price appreciation, further incentivizing holding.

Binance pioneered this model with their BNB token in 2017, offering trading fee discounts to token holders. The success of this model led to widespread adoption among centralized exchanges like Huobi, KuCoin, and FTX, which implemented similar discount token mechanisms. The model has since evolved beyond exchanges to some service platforms due to its capacity to align user incentives with platform growth.

**Advantages**

- Natural Demand: Generates consistent token demand from active service users seeking cost reduction.
- User Retention: Incentivizes continued platform usage and token holding through tangible cost benefits.

**Limitations & Risks**

- Holding Requirements: Users must lock up capital in tokens to receive benefits, which may deter smaller participants.
- Discount-Value Mismatch: Token value may become disconnected from the practical value of the associated service discounts.
- Demand Dependency: Effectiveness relies heavily on consistent service demand and user growth.

**Design Considerations**

- Discount Tiers: Optimize tiered pricing to balance accessibility and revenue sustainability. Consider progressive discount curves, where the benefit per token diminishes as holdings increase, or fixed threshold models, where clear breakpoints define discount eligibility.
- Qualification Mechanisms: Choose between holding-based eligibility, where discounts apply based on wallet balances, or staking-based qualification, where users must actively lock tokens for a set period to access benefits, reducing sell pressure.
- Dynamic Rate: Implement dynamic discounts, where discount rates fluctuate based on token price, user demand, or platform revenue to maintain equilibrium.

## Resources

- [The Fundamentals of Discount Tokens (Alex Felix)](https://blog.coinfund.io/the-fundamentals-of-discount-tokens-cc400c66198e)

## Examples

### Binance BNB

Link: https://www.bnbchain.org/en/blog/exploring-bnb-token-the-heart-of-bnb-chain

Pioneered the discount token model in 2017, offering users a 25% reduction on spot and margin trading fees and 10% on futures trading fees when using BNB for transactions. The model also implements an auto-burn mechanism that systematically reduces BNB's total supply to 100 million tokens, enhancing the token's value capture through controlled supply reduction.

### Vodafone NFT

Offered promotional NFTs as discount tokens within their loyalty program. These NFTs not only provided service discounts but could be collected and traded within the Vodafone ecosystem, creating an interactive relationship between customers and the brand.
