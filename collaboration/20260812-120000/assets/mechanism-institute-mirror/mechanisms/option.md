---
name: "Option"
categories:
  - "Exchange"
source_url: "https://mechanism.institute/library/option/"
captured_at: "2026-07-17"
---

# Option

> Gives holders the right, but not obligation, to buy (call) or sell (put) tokens at a predetermined price within a specific timeframe.

Options involve three key components: the premium payment, which represents the option's cost, the strike price, which sets the execution terms, and the expiration date, which limits the exercise window. The asymmetric nature of the obligation creates distinct risk-reward profiles - buyers risk only their premium while gaining potentially unlimited upside, while sellers receive the premium but take on potentially significant downside risk.

Options trading has ancient roots, with the first documented options contract appearing in Aristotle's writings about the philosopher Thales using olive press rights. The first organized options market emerged in 17th century Holland during the Dutch tulip mania, where traders bought and sold tulip bulb options. Modern options trading was standardized with the creation of the Chicago Board Options Exchange (CBOE) in 1973, coinciding with the publication of the Black-Scholes options pricing model. In blockchain, implementation began in 2018-2019 with Opyn being one of the early projects offering onchain options trading. The DeFi boom of 2020 brought AMM-based options and other customization features.

**Advantages**

- Precise Position Sizing: Unlike futures or spot trading which require full position value, options enable fine-tuned exposure with only premium at risk.
- Premium Generation: Allows capital holders to earn yield by writing options, distinct from lending or liquidity provision.

**Limitations & Risks**

- Liquidity Fragmentation: The combination of different strikes, expiries, and option types (calls/puts) divides liquidity across many distinct markets, potentially increasing slippage.
- Oracle Dependencies: Price feeds for both underlying assets and volatility metrics create points of failure that could be manipulated or experience downtime during critical trading periods.

**Design Considerations**

- Exercise Windows: Opt for European-style options to restrict execution to the expiration date, simplifying risk management and reducing front-running. Alternatively, use American-style options to allow early exercise, improving flexibility but requiring liquidity buffers to handle unpredictable execution.
- Collateral Management: Implement dynamic collateral requirements that adjust based on market volatility, optimizing capital efficiency. Alternatively, use static collateralization with a fixed requirement to ensure solvency and reduce liquidation risks.

## Resources

- [Option (finance) (Wikipedia)](https://en.wikipedia.org/wiki/Option_(finance))
- [What Are Options? Types, Spreads, Example, and Risk Metrics (Investopedia)](https://investopedia.com/terms/o/option.asp)

## Examples

### Opyn

Link: https://markets.opyn.co/welcome?redirect=%2Ftrade%2Fperps%2FWETH-USDC-1

Leverages its Gamma Protocol where options are tokenized as ERC-20 tokens called oTokens. Users can mint oTokens by locking collateral in Opyn’s smart contracts, ensuring the options are fully collateralized. Buyers can then purchase these oTokens on decentralized exchanges, representing the right to buy (call) or sell (put) an underlying asset at a specific strike price by the expiration date. The mechanism ensures that if a buyer exercises the option, the collateral held in the smart contract automatically settles the trade, transferring the underlying asset or equivalent value.

### Hegic

Link: https://www.hegic.co/

Implements peer-to-pool model, where liquidity providers deposit funds into pools that act as underwriters for options contracts. Users can purchase call or put options directly from these pools by specifying parameters like strike price, expiration date, and asset type. The premium paid by the buyer is automatically distributed to the liquidity providers as compensation for underwriting the options. When an option is exercised, the pool uses its collateral to settle the trade, either delivering the asset or paying the difference between the strike price and the market price.
