---
name: "Payment Token"
categories:
  - "Value Capture"
source_url: "https://mechanism.institute/library/payment-token/"
captured_at: "2026-07-17"
---

# Payment Token

> Acts as the exclusive medium of exchange for purchasing a particular set of goods or services.

With payment tokens, users must acquire them to pay for services, while service providers must accept them as payment. This creates a forced market for the token, theoretically driving demand through necessary usage for accessing the system's utilities.

This mechanism draws inspiration from traditional economic systems like casino chips, credit card points, and club memberships - all forms of tokens representing units of value recognized and enforced by their respective systems. Payment tokens were popularized by blockchains like Ethereum, where the native token (ETH) was required to pay transaction fees. During the ICO boom (2016–2018), many dApps adopted this approach, including Golem’s GNT, used for decentralized computing purchases. However, the payment tokens revealed significant flaws over time, particularly its inefficiency in capturing long-term value due to the “velocity problem,” where tokens are quickly bought and sold during transactions without incentivizing holding. Recently, projects have shifted toward more sophisticated token models incorporating staking, governance, and revenue-sharing mechanisms.

**Advantages**

- Natural Demand: Forces service users to acquire tokens, creating consistent market demand.
- Simplicity: Straightforward value capture mechanism that's easy to understand and deploy.

**Limitations & Risks**

- User Friction: Creates unnecessary barriers for users who must acquire volatile, niche tokens.
- High Velocity: Lack of holding incentives allows users to instantly buy and sell tokens, limiting value capture potential. In theory, buyers can buy the token at the moment needed for the transaction, and service providers can merely sell the token the moment after receiving it.

**Design Considerations**

- Utility: Define whether the token is required for all transactions within the ecosystem (stronger demand but higher friction) or only for premium services (reducing barriers but limiting token circulation).
- Liquidity & Onboarding: Ensure smooth user access by integrating automated swaps, fiat on-ramps, or stablecoin pairings to reduce purchasing complexity.
- Service Pricing: Structure service costs to account for token price volatility while maintaining predictable user costs.
- Price Stability: Implement dynamic pricing models, such as pricing services in stable assets while dynamically adjusting the required token amount to counteract volatility.
- Holding Incentives: Introduce mechanisms like discounted transaction fees, staking rewards, or rebate programs to encourage retention rather than immediate sell-offs.

## Resources

- [Understanding Token Velocity (Kyle Amani)](https://multicoin.capital/2017/12/08/understanding-token-velocity/)

## Examples

### Ethereum's ETH

Link: https://ethereum.org/en/eth/

Initially introduced as a native token for paying transaction fees (gas). Users must acquire ETH to interact with the Ethereum network, whether deploying smart contracts, sending ETH, or transacting with smart contracts. With EIP-1559, token burning was introduced as an enhancement to the original payment token model. With the move to proof of stake, Ethereum also introduced staking as a secondary utility for ETH, requiring long-term holding to secure the network and earn rewards. This dual utility significantly reduced token velocity and enhanced value capture, setting a precedent for combining payment functionality with additional mechanisms.

### Golem's GNT

Link: https://glm.golem.network/

Proposed GNT as a payment token for its decentralized compute marketplace, where users could purchase computational resources from other network participants. This model exemplified the early ICO-era approach of linking service access directly to a native token.
