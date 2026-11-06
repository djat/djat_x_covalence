---
name: "Aggregation Controller"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/aggregation-controller/"
captured_at: "2026-07-17"
---

# Aggregation Controller

> Adjusts system parameters real-time based on the most commonly expressed preferences.

Aggregation controllers implement a continuous parameter adjustment system that processes stakeholder inputs without discrete voting events. The mechanism collects preference signals from participants regarding specific system variables, typically through specialized interfaces where users can set their desired values for various parameters. These individual preferences are then consolidated through mathematical functions such as weighted averages, medians, or other aggregation algorithms to determine the effective parameter values at any given moment. As participants update their preferences, the system recalculates parameter values in real-time, creating a dynamic governance process where system behavior evolves continuously rather than changing in steps through proposal-based governance. This creates a responsive mechanism where parameters reflect current stakeholder preferences without the friction and time delays associated with formal proposal submission, deliberation, and voting cycles.

The mechanism can be thought of as a cybernetic interpretation of the “Median voter theory,” which states that majority-rule voting methods tend toward the median voter’s preference. 1inch introduced this governance approach in 2021 with their Instant Governance system, which updated system parameters continuously based on token-weighted preferences of users. Chainlink adopted a similar concept for their Offchain Reporting Protocol, where node operators submit data points that are aggregated—typically using median values—to produce authoritative outputs for smart contracts.

**Advantages**

- Higher Responsiveness: Parameters update in real time or within short intervals, providing a highly adaptive system.
- Reduced Overhead: Eliminates the need for formal proposals and voting periods to adjust parameters.
- Continuous Decisions: While traditional governance focuses on binary decisions through voting events, aggregation controllers enable nuanced, continuous adjustments.

**Limitations & Risks**

- Parameter Oscillation: Frequent preference changes may lead to unstable or erratic parameter adjustments.
- Preference Dominance: Participants with more influence (e.g., repeated or coordinated preferences, higher stakes) may disproportionately affect the parameter outcome.

**Design Considerations**

- Aggregation Method: Select the appropriate function for consolidating preferences based on system goals. Median filtering minimizes the influence of outliers and prevents drastic fluctuations, making it ideal for risk-sensitive parameters. Weighted average is suitable for systems where certain preferences should be given more influence, such as in stake-based models.
- Update Frequency: Implement a delay or minimum interval between recalculations to balance responsiveness and stability while preventing rapid oscillations. Consider rate-limiting mechanisms where adjustments occur in predefined intervals (e.g., once per hour or block).
- Parameter Boundaries: Define upper and lower limits for parameters to prevent drastic or unmanageable adjustments.

## Resources

- [Median voter theorem (Wikipedia)](https://en.wikipedia.org/wiki/Median_voter_theorem)

## Examples

### 1inch Instant Governance

Link: https://landing-1inch-staging.1inch.io/dao/

1INCH token holders can influence real-time protocol parameters like transaction fees and liquidity pool settings. Users can update the values they desire for any system variable at any given time, and the system aggregates these inputs in real-time using a weighted average. As a result, the system’s parameters are adjusted without formal proposals or voting cycles.

### Chainlink Offchain Reporting Protocol

Link: https://chain.link/

Multiple nodes submit data for offchain reporting, which is assembled into a final report and submitted to an aggregator contract by a leader node. The contract verifies that a quorum of nodes signed the report and exposes the median value to consumers as the final result, along with a block timestamp and a round ID.
