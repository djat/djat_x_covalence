---
name: "Dynamic Controller"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/dynamic-controller/"
captured_at: "2026-07-17"
---

# Dynamic Controller

> Adjusts system parameters in real-time based on predefined criteria to optimize system performance or meet specific objectives.

Dynamic controllers continuously monitor system metrics against predefined performance goals, with algorithms to update system parameters accordingly. The mechanism employs feedback loops to maintain system equilibrium, automatically adjusting variables like fees, limits, or thresholds in response to changing conditions. This creates a self-regulating system that can maintain optimal performance levels without manual intervention.

The mechanism originates from control theory and optimization algorithms, particularly those involving feedback loops. In blockchain, it gained prominence with Bitcoin's difficulty adjustment mechanism in 2009. The concept has since evolved to address various on-chain challenges, from gas fee optimization in Ethereum to liquidity management in DeFi protocols.

**Advantages**

- Autonomous Optimization: Automatically adjusts system parameters to maintain optimal performance without manual intervention.
- Real-time Adaptability: Responds quickly to changing conditions and system demands.

**Limitations & Risks**

- Oscillation Risk: System may experience unstable behavior or parameter oscillations if feedback mechanisms are not properly calibrated.
- Local Optimization: May optimize for short-term conditions at the expense of long-term performance.
- Algorithm Exploitation: Sophisticated actors could potentially manipulate the system by understanding and exploiting the adjustment patterns.

**Design Considerations**

- Feedback Loop Design: Define the relationship between input metrics and parameter adjustments. Consider using exponential moving averages for smoother transitions, or step functions for more decisive changes. Set appropriate thresholds that trigger parameter updates.
- Update Frequency: Balance system responsiveness against costs. More frequent updates provide better real-time optimization but increase computational overhead and potential for manipulation. Consider implementing cooldown periods between adjustments.
- Parameter Bounds: Set hard limits on minimum and maximum parameter values to prevent extreme adjustments. Define reasonable ranges based on historical data and stress testing results.
- Fallback Mechanisms: Implement circuit breakers that activate when parameters exceed predefined bounds. Include emergency pause functionality and default parameter values that can be activated if the system becomes unstable.

## Resources

- [Proportional–integral–derivative controller (Wikipedia)](https://en.wikipedia.org/wiki/Proportional%E2%80%93integral%E2%80%93derivative_controller)

## Examples

### Ethereum Base Fee

Link: https://ethereum.org/en/developers/docs/gas/#base-fee

Introduced in [EIP-1559](https://github.com/ethereum/EIPs/blob/master/EIPS/eip-1559.md) and implemented in 2021, this mechanism dynamically adjusts transaction base fees to manage network congestion. The base fee increases by up to 12.5% when blocks are above the gas target (15M) and decreases by the same maximum percentage when below target. The system burns all base fees, creating a deflationary pressure that increases with network usage.

### Bitcoin Difficulty Adjustment

Link: https://en.bitcoin.it/wiki/Difficulty

Implements a dynamic control system that adjusts mining difficulty every 2,016 blocks (approximately two weeks) to maintain a 10-minute average block time. The algorithm calculates the ratio between actual time taken for the previous 2,016 blocks and the target time (20,160 minutes), then adjusts difficulty proportionally. This mechanism has successfully maintained Bitcoin's block time target since 2009, even as network hash rate has grown from personal computers to industrial-scale mining operations.
