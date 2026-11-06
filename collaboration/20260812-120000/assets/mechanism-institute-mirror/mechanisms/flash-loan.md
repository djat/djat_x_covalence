---
name: "Flash Loan"
categories:
  - "Exchange"
source_url: "https://mechanism.institute/library/flash-loan/"
captured_at: "2026-07-17"
---

# Flash Loan

> Provides loans to borrowers without the need for collateral, requiring repayment plus fees within a single block before the transaction completes in order to enable capital-efficient arbitrage and liquidations without upfront funds.

Flash loans enable instant, uncollateralized borrowing through a mechanism that requires both the loan and repayment to occur within a single, indivisible operation. When initiated, the system transfers assets to the borrower, who must execute their intended strategy and return the borrowed amount plus fees before the operation completes. If repayment fails, the entire operation is canceled, guaranteeing that the system’s assets are returned. Between borrowing and repayment, the borrower can perform multiple actions such as arbitrage trades, collateral swaps, or debt refinancing, making it a powerful tool for capital-efficient operations that would traditionally require significant upfront funding.

This mechanism has parallels in traditional finance through intraday trading credits and high-frequency trading strategies where brokers provide momentary credit for arbitrage opportunities. The concept emerged in the DeFi ecosystem when Aave introduced flash loans in 2020, building upon the atomic loan pattern first implemented by Marble Protocol. The flash loan was standardized through EIP-3156 in late 2020, which defined a common interface for flash lenders and borrowers, enabling broader adoption across DeFi protocols. While flash loans have democratized access to arbitrage opportunities, they have also been implicated in numerous exploit vectors, where attackers leverage the temporary capital to manipulate markets or exploit vulnerabilities in connected protocols.

**Advantages**

- Capital Democratization: Enables users without significant assets to execute capital-intensive operations like arbitrage or liquidations.
- Guaranteed Repayment: The atomic execution model eliminates default risk entirely, contrasting with traditional loans where lenders must assess creditworthiness.

**Limitations & Risks**

- High Upfront Planning: All operations must be pre-programmed and guaranteed profitable before execution.
- MEV Exposure: Profitable flash loan opportunities can be front-run or sandwiched by validators.
- Attack Vector: Can be used to exploit vulnerabilities in connected protocols by temporarily securing large amounts of capital.

**Design Considerations**

- Fee Structure: Optimize flash loan fees to balance accessibility with protocol sustainability. Consider flat fees (fixed cost per loan, ensuring predictable revenue), percentage-based fees (scaling fees based on loan size to align with arbitrage potential), or dynamic fees (adjusting based on asset volatility, liquidity depth, and network congestion).
- Liquidity Management: Implement safeguards to ensure protocol stability and prevent excessive capital drain. Strategies include tiered borrowing limits (restricting flash loan size based on asset liquidity), real-time utilization caps (dynamically adjusting loan availability to prevent pool depletion), and cooldown mechanisms (limiting repeated high-volume borrowing in short intervals).

## Resources

- [ERC-3156: Flash Loans (Alberto Cuesta Cañada, Fiona Kobayashi, fubuloubu, Austin Williams)](https://eips.ethereum.org/EIPS/eip-3156)
- [Introducing Marble (Max Wolff)](https://medium.com/marbleorg/introducing-marble-a-smart-contract-bank-c9c438a12890)
- [Flash Loans in DeFi: Understanding Instant, Collateral-Free Loans in the Web3 World (Chao)](https://www.endlessdomains.io/blog/posts/flash-loans-defi-guide)
- [What is a flash loan? (Kraken)](https://www.kraken.com/learn/what-is-a-flash-loan)

## Examples

### Aave Flash Loans

Link: https://aave.com/

Borrowers interact with a dedicated flash loan contract. Their mechanism requires implementing a specific interface (IFlashLoanReceiver) in the borrowing contract, which must include an executeOperation function. This function receives the borrowed assets and handles the loan's business logic. Aave charges a 0.09% fee on successful flash loans and allows borrowing of any asset in their liquidity pools up to the pool's total liquidity. The protocol enforces repayment through a balance check before and after the executeOperation call, ensuring the borrowed amount plus fee returns to the pool.

### dYdX Solo Margin

Link: https://dydx.exchange/

Implements flash loans through their margin trading protocol using a different approach called "solo margin." Their implementation allows users to withdraw assets without prior deposits, provided they maintain a positive account balance by the end of the transaction. Unlike Aave's dedicated flash loan interface, dYdX uses a more flexible operation system where users can sequence multiple actions including withdrawals, trades, and deposits. This design enables complex trading strategies without requiring explicit flash loan calls, though it achieves the same atomic borrowing functionality. The protocol doesn't charge specific flash loan fees but profits from trading fees when flash loans are used for arbitrage.
