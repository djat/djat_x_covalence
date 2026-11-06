---
name: "Splitter"
alias: "Revenue Share"
categories:
  - "Allocation"
source_url: "https://mechanism.institute/library/splitter/"
captured_at: "2026-07-17"
---

# Splitter // Revenue Share

> Divides incoming payments among multiple recipients based on predetermined or adjustable ownership shares.

Splitter automatically allocates incoming funds to multiple recipients according to their ownership shares, which can be fixed at setup or adjusted over time. When payments arrive, the system calculates each recipient’s portion and either transfers it directly (push model) or holds it for independent withdrawal (pull model), supporting one-time or continuous distributions. This eliminates manual splitting efforts, with recipients managing their own balances and accessing funds without needing to coordinate.

OpenZeppelin standardized this mechanism in 2018 with the first version of their PaymentSplitter contract. Later innovations expanded the mechanism’s capabilities, with Superfluid's Instant Distribution Agreement and Splits introducing features such as transferable shares and flexible recipient management.

**Advantages**

- Reduced Overhead: Automates distribution, cutting out manual calculations and multiple transactions compared to traditional methods.
- Precise Accounting: Ensures accurate proportional splits, even with irregular amounts or timing.
- Independent Withdrawals: Each recipient can claim their share without coordinating with others.

**Limitations & Risks**

- Distribution Costs: Push models may incur per-recipient fees, while pull models shift withdrawal costs to individuals, both less efficient for tiny amounts versus batched payments.
- Idle Funds: Unclaimed balances in pull systems create "float" that could otherwise generate yield elsewhere.

**Design Considerations**

- Push or Pull: Choose between push distribution, ensuring immediate delivery but increasing sender costs, or pull distribution, reducing transaction fees by letting recipients withdraw independently.
- Share Calculation: Implement fixed shares for predictability, admin-adjustable shares for centralized control, or transferable shares, allowing recipients to sell or reassign their portion.
- Idle Funds: Address unclaimed balances through auto-withdrawal triggers, distributing funds periodically, or yield integration, temporarily allocating idle balances to interest-bearing assets.

## Resources

- [The Rise of Automated Payments (The Global Treasurer)](https://www.theglobaltreasurer.com/2008/07/22/the-rise-of-automated-payments/)

## Examples

### Drips

Link: https://docs.drips.network/the-protocol/overview

Applies the splitter mechanism to support open-source software funding by allowing users to create "Drip Lists" that continuously distribute payments to multiple projects, which then further split the funds among maintainers and dependencies according to configurable percentages. Funds flow continuously between addresses at a per-second rate, facilitated by a gas-efficient accounting system. Users deposit funds into the DripsHub contract, which manages the streaming balances and allows recipients to collect their accumulated funds with a single transaction. A splitter mechanism automatically redistributes incoming streams according to predefined ratios. A “squeezing” functionality enables anyone to trigger fund collection on behalf of recipients, ensuring uninterrupted flow of funds through the network.

### Splits SplitV2

Link: https://splits.org/

Launched in May 2024, SplitsV2 can receive ETH or ERC20 token payments and distribute them among a fixed group of recipients based on preset ownership percentages, offering "Push" and "Pull" options to suit different needs. In the Push model, funds are sent directly to recipients when distribution is triggered, while the Pull model holds funds in a separate Warehouse, letting recipients withdraw their shares independently. Each Split acts as a unique wallet with an owner who can pause distributions or make transactions, adding flexibility. This setup separates splitting logic from fund storage, streamlining automated, precise distributions for use cases like DAO payouts or team funding, with recipients either receiving funds automatically or managing their own withdrawals.

### Superfluid Instant Distribution Agreement

Link: https://v2.docs.superfluid.finance/docs/protocol/distributions/overview#distribution-types

Enables sender to distribute tokens to multiple receivers in a single transaction using a unit-based system. The contract maintains indices that track cumulative distribution per unit share, allowing efficient mass distribution updates. It supports the ability for receivers to transfer their assigned units.

### OpenZeppelin PaymentSplitter

Link: https://github.com/binodnp/openzeppelin-solidity/blob/master/contracts/payment/PaymentSplitter.sol

Provides a basic implementation that allows splitting ETH and ERC20 payments among predefined recipients based on share allocations. It follows a pull payment model where funds are kept in the contract until recipients actively claim their shares through a release function.
