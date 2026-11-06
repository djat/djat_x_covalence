---
name: "Swapper"
categories:
  - "Exchange"
source_url: "https://mechanism.institute/library/swapper/"
captured_at: "2026-07-17"
---

# Swapper

> Automatically converts incoming tokens into a predefined output token, enabling automated treasury management.

Swapper typically functions through a three-part architecture: a receiving contract that accumulates incoming tokens, an oracle system that establishes fair conversion rates, and a permissionless execution layer that enables third-party traders to perform the actual swap. When tokens are received, they're held as balances until either the contract owner or external parties initiate the conversion process. The mechanism can be configured with parameters like minimum output amounts, maximum slippage, and preferred trading routes, while incorporating safety features such as price validation and failed transaction handling.

This concept comes from multi-currency payment gateway in fintechs like Stripe and PayPal, which allow merchants to accept payments in any currency and then automatically convert them into a single currency for the merchant. In 2023, 0xSplits (now Splits) productized this onchain to address the common challenge faced by DAOs, creators, and validators who generate revenue in one currency (typically ETH) but need another for expenses (typically stablecoins). The design evolved to incorporate modular oracle implementations, starting with Uniswap v3 TWAP and later expanding to support other price feeds like Chainlink. Swapper can be combined with other mechanisms such as Splitter to enable dynamic conversion rules, where incoming tokens are converted to multiple output tokens based on conditions like maintaining specific price ratios, balancing portfolio allocations, or responding to market conditions. This flexibility has enabled the mechanism to adapt to various use cases, from simple revenue distribution systems to complex treasury management solutions.

**Advantages**

- Currency Flow Control: Enables recipients to define their preferred token for incoming payments regardless of the sender's token choice.
- Modular Integration: Can be combined with other primitives like Splits or Waterfalls to create sophisticated treasury management systems.

**Limitations & Risks**

- Price Impact: Large token conversions may face slippage or price impact depending on available liquidity.
- Execution Delay: Tokens remain unconverted until a third party triggers the swap function, potentially causing temporary value fluctuations.

**Design Considerations**

- Oracle/Exchange Selection: Balance between exchange and oracle types (e.g., TWAP vs. spot) based on token liquidity and volatility characteristics. High-volume tokens may use shorter TWAP windows, while illiquid tokens need longer windows.
- Token Compatibility: Implement fallback mechanisms for handling tokens that the chosen exchange cannot convert. Consider auto-routing mechanisms that detect when a token lacks a direct trading pair and route it through intermediary tokens for conversion (e.g., ETH as a bridge asset).
- Buffer Management: Look into gas-fee-aware execution, where conversion delays can be reduced when gas prices are low, ensuring more cost-efficient transactions. Consider implementing batch processing for multiple incoming tokens.

## Resources

- [Multi-currency Payment Gateway: Definition and How It Operates (Paulina Twarogal & Andrzej Puczyk)](https://neontri.com/blog/multi-currency-payment-gateway-definition/)

## Examples

### Splits Swapper

Link: https://app.splits.org/new/swapper/?chainId=1

A modular smart contract designed to programmatically swap any token received into a predefined output token, enabling streamlined onchain revenue management. It directly interacts with third-party traders via a flash mechanism, allowing traders to utilize the Swapper’s funds to generate and return the required output token. Pricing is determined using a modular Oracle interface, supporting implementations like Uniswap v3’s TWAP and future support for Chainlink, with options for scaling factors to customize pricing. Governance is flexible, with the owner able to modify settings, execute arbitrary calls, and handle unswappable tokens. This structure ensures adaptability across diverse use cases while maintaining a robust trust model suited for DAOs, multisigs, or EOAs.

### Sushi xSushi

Link: https://www.sushi.com/blog/sushi-bar-faq

SushiSwap implements a fee-sharing mechanism through xSUSHI that automatically converts trading fees into SUSHI tokens for stakers. The SushiMaker contract implements the swapper mechanism through a **convert** function that first burns LP tokens to receive both underlying tokens (**token0** and **token1**), then uses **convertStep** to trade these tokens into SUSHI through the protocol's liquidity pools. The converted SUSHI tokens are then sent to the **SushiBar** to be shared with xSUSHI holders through the receipt token mechanism.
