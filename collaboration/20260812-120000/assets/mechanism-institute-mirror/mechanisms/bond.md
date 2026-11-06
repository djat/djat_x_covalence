---
name: "Bond"
alias: "Crowdlending"
categories:
  - "Fundraising"
source_url: "https://mechanism.institute/library/bond/"
captured_at: "2026-07-17"
---

# Bond // Crowdlending

> Raising capital in exchange for a contractual promise of future repayment, typically with periodic interest payments.

A bond represents a standardized lending agreement where borrowers receive capital in exchange for defined repayment terms, including principal amount, interest rate, payment frequency, and maturity date. The mechanism can accommodate various structures, including fixed interest rates, floating rates that adjust based on benchmarks, zero-coupon configurations that offer single payments at maturity, and revenue-based models where repayment is tied to specific cash flows. Repayment schedules, transfer rules, penalty fees, and default proceedings can be programmed directly into smart contracts.

Traditional bond markets emerged as cornerstones of government and corporate financing, relying on complex networks of intermediaries. The first onchain bond structures emerged in late 2020, with TrueFi launching as one of the first protocols to enable uncollateralized lending through smart contracts. In 2022, platforms like DebtDAO emerged to enable DAOs and DeFi protocols to borrow against their future cash flows.

**Advantages**

- Ownership Preservation: Allows projects to access funding without diluting ownership or governance rights, while maintaining control over operations and future revenue.
- Risk-Return Calibration: Offers precise control over risk exposure through adjustable parameters like maturity, seniority, and covenants, enabling lenders to match their exact risk tolerance.

**Limitations & Risks**

- Creditworthiness Assessment: Requires robust mechanisms to evaluate borrower reliability and capacity for repayment.
- Limited Upside: Unlike equity investors, bondholders don't participate in the project's potential upside beyond the agreed-upon interest payments.
- Cash Flow Requirements: Unlike equity, bonds might require regular interest payments regardless of project performance, which can strain projects during downturns.

**Design Considerations**

- Structure: Optimize bond terms to balance issuer needs with market demand. Options include fixed vs. floating rates (stable vs. benchmark-adjusted interest payments), zero-coupon bonds (single lump-sum repayment at maturity), and revenue-linked bonds (repayments tied to project cash flow rather than fixed schedules).
- Management: Ensure seamless revenue capture, payment distribution, and default handling. Consider collateralized bonds, requiring issuers to lock assets as security, and cascading liquidation mechanisms, where lenders receive repayments in predefined seniority tiers if a borrower defaults.
- Reputation: Establish robust credit assessment frameworks. Look into onchain credit scoring, where past repayment history influences future borrowing terms, stake-weighted lending pools, where lenders collectively set terms based on risk appetite, and protection market-backed bonds, where third-party guarantors cover defaults in exchange for fees.

## Resources

- [Types of Bonds and How They Work (Investopedia)](https://www.investopedia.com/financial-edge/0312/the-basics-of-bonds.aspx)
- [Smart bond (Wikipedia)](https://tinyurl.com/2p9nt9za)

## Examples

### DebtDAO

Link: https://github.com/debtdao

Permissionless marketplace for crypto-native credit for DAOs and DeFi protocols to borrow from future cash flows. It provides debt financing through Line of Credit contracts. The technical implementation includes features like automated liquidation mechanisms, flexible loan terms, and revenue claiming functionality.

### Union Finance

Link: https://union.finance/

Member-owned credit protocol built on Ethereum that enables uncollateralized lending through social vouching, where members can underwrite lines of credit to other member addresses. The protocol allows members to accumulate credit lines in a permissionless, crypto-native way by aggregating trust into available credit, with DAI being used for vouching across multiple accounts until actively borrowed.

### EthicHub

Link: https://app.ethichub.com/projects

Connects global investors with smallholder farmers in emerging economies, enabling access to affordable financing. Lenders pool funds in stablecoins to finance loans for smallholder farmers, who repay with favorable terms enabled by access to international markets. To reduce risks, the platform uses collateral provided by investors through Ethix, its native token. Auditors validate trustworthy loan originators who select and support farmers, while Originators stake collateral to ensure accountability.
