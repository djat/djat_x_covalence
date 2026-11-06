---
name: "Reserve Backed Token"
categories:
  - "Exchange"
source_url: "https://mechanism.institute/library/reserve-backed-token/"
captured_at: "2026-07-17"
---

# Reserve Backed Token

> Maintains price stability through direct redeemability against collateral assets held in reserve.

A reserve-backed token maintains its target value through a direct claim on underlying assets held in reserve. The collateral framework may range from fully-backed models with centralized custody to over-collateralized decentralized systems, or hybrid models using multiple asset classes and algorithmic components. Stability is maintained through a price feedback loop: when market price exceeds the peg, users are incentivized to mint new tokens by depositing collateral; when price falls below the peg, redemption for underlying assets becomes profitable, reducing supply. This self-correcting mechanism works alongside governance systems that may adjust parameters including interest rates, collateralization ratios, and accepted collateral types to respond to market conditions.

Reserve-backed currencies date back to national currencies, where paper money represented a claim on physical gold held by central banks. BitShares introduced the first crypto-collateralized stablecoin (BitUSD) in 2014. Tether (USDT) established the centralized, fiat-backed approach in 2015, becoming the dominant model due to its simplicity. MakerDAO's Dai, launched in 2017, innovated with a decentralized over-collateralization framework, while 2020-2021 saw the rise of hybrid models like Frax Finance, which combined collateral backing with algorithmic supply controls. The mechanism has since evolved beyond simple stablecoins to include tokenized real-world assets, and yield-bearing instruments.

**Advantages**

- Price Stability: Direct redeemability provides more reliable price stability than algorithmic or market-making approaches, as arbitrage directly enforces the peg.

**Limitations & Risks**

- Collateral Volatility: Reserve assets may experience significant price fluctuations, potentially triggering liquidations or threatening the token's stability during market stress.
- Scalability Constraints: Growth can be limited by the availability and cost of appropriate collateral, especially in over-collateralized models.
- Trust Dependencies: Centralized models require trust in the issuer's custody and honesty about reserves, while decentralized systems depend on oracle reliability and governance quality.
- Black Swan Vulnerability: Extreme market conditions can cause cascading liquidations or rapid depegging events if stabilization mechanisms are overwhelmed by exceptional volatility.

**Design Considerations**

- Collateralization Model: Select between full backing, over-collateralization, or hybrid approaches based on the desired balance between capital efficiency, decentralization, and stability assurance.
- Stability Mechanisms: Design complementary mechanisms beyond basic collateralization, such as algorithmic supply adjustments, incentive structures, or emergency stabilization tools for extreme conditions.
- Governance Framework: Establish clear processes for adjusting key parameters, managing reserves, and responding to market shifts. Consider multi-chamber governance for policy adjustments require approval from different stakeholder classes (e.g., token holders, reserve managers, independent auditors). Implement time-locked parameter changes to prevent abrupt policy shifts that could destabilize the system.
- Redemption Dynamics: Determine whether redemptions should be direct (one-to-one for underlying assets) or indirect (through market mechanisms), affecting the token's resilience, scalability, and trust requirements.

## Resources

- [Reserve-Backed Tokens: a money for the future? (Tirupam Goel)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4570178)
- [ERC-7770: Fractional Reserve Token (Yaron Velner)](https://github.com/ethereum/ERCs/pull/644/files)

## Examples

### USDT

Link: https://www.investopedia.com/terms/t/tether-usdt.asp

Maintains a 1:1 peg with the US dollar through a reserve-backing system. For every USDT token in circulation, Tether maintains an equivalent amount of US dollars or dollar-equivalent assets in reserve accounts. When users want to obtain USDT, they deposit US dollars, and Tether mints new USDT tokens; conversely, when users want to redeem USDT, they can exchange their tokens for US dollars, and those tokens are removed from circulation. This system operates across multiple blockchain networks like Ethereum, Tron, and Solana.

### DAI

Link: https://en.wikipedia.org/wiki/Dai_(cryptocurrency)

Maintains a 1:1 USD peg through over-collateralization, requiring users to deposit crypto assets like ETH into Maker Vaults. Price stability is achieved through the Target Rate Feedback Mechanism (TRFM), automatic liquidation of under-collateralized positions, and market arbitrage. The system mints new DAI when users deposit collateral and take loans, and burns DAI when loans are repaid, creating dynamic supply adjustment. Positions must maintain a collateralization ratio above 150% to avoid liquidation. Stability is further maintained through automated liquidations and dynamic stability fees.

### Reserve

Link: https://app.reserve.org/

Functions as a platform for creating customizable reserve-backed stablecoins called RTokens. Each RToken is backed by a basket of collateral assets managed through smart contracts that automatically maintain the required backing. The system uses a dual-token model with RSR (Reserve Rights Token) serving as the protocol's insurance and governance token. When an RToken's collateral becomes compromised, the protocol can automatically substitute assets through its basket manager or recapitalize by auctioning RSR tokens. Anyone can deploy their own RToken with custom parameters including collateral types, ratios, and revenue models. The protocol incorporates a unique collateral default protection mechanism that allows for the seamless swapping of backing assets when necessary, enabling RTokens to maintain stability even if individual collateral components fail.

### Frax

Link: https://frax.com/

Implements a fractional-algorithmic approach where part of the token is backed by collateral and part is stabilized algorithmically. The protocol maintains its $1 peg through a dynamic collateral ratio (CR) that adjusts based on market demand—increasing the collateralized portion when FRAX trades below peg and decreasing it when above peg. When users mint FRAX, they provide USDC for the collateralized portion and burn FXS (FRAX Shares) for the algorithmic portion. The system includes multiple stability mechanisms: the FRAX Price Index (FPI) for inflation resistance, Algorithmic Market Operations (AMOs) that deploy protocol-owned liquidity across DeFi to generate yield, and veFXS time-locking for governance that aligns long-term incentives. When FRAX trades below peg, the protocol increases collateral requirements; when above peg, it decreases them, creating a market-driven stability system.
