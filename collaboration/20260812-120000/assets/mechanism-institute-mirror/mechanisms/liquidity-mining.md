---
name: "Liquidity Mining"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/liquidity-mining/"
captured_at: "2026-07-17"
---

# Liquidity Mining

> Rewards users with protocol tokens for providing liquidity to designated trading pools.

Liquidity mining operates by distributing protocol tokens to users who deposit their assets into specific liquidity pools, typically requiring the resulting liquidity provider (LP) tokens to be staked in a separate contract. The rewards are typically distributed continuously over a set period, with each participant earning a share proportional to their staked amount relative to the total pool. The mechanism creates a mutually beneficial relationship where protocols acquire necessary liquidity while users earn additional yields beyond standard trading fees.

The concept originates from traditional finance's market-making incentive programs, where exchanges would offer rebates or reduced fees to participants who provided consistent liquidity. Synthetix pioneered the mechanism in 2019 by rewarding sETH/ETH liquidity providers with SNX tokens. This innovation sparked widespread adoption during the "DeFi Summer" of 2020, notably with projects like Yearn and Curve. The mechanism has since evolved to include variations like concentrated liquidity mining, vote-escrowed tokens, and dynamic reward rates that adjust based on participation and market conditions.

**Advantages**

- Bootstrapping Liquidity: Helps new projects establish deep liquidity quickly, which is crucial for price stability and user confidence.
- Token Distribution: Distributes protocol tokens to active protocol participants, potentially creating a more decentralized ownership and governance structure.

**Limitations & Risks**

- Mercenary Capital: Attracts temporary liquidity that migrates to higher-yielding opportunities once rewards diminish.
- Token Price Pressure: Continuous token emissions can create selling pressure as participants liquidate rewards.
- Impermanent Loss: LPs may experience impermanent loss when the value of the deposited tokens changes over time, leading to a loss compared to holding the tokens.

**Design Considerations**

- Pool Selection: Incentivize trading pairs based on strategic importance and market demand.
- Emission Schedule: Balance bootstrapping with sustainability. Mechanisms include decaying emissions (gradual reductions to limit inflation), halving schedules (periodic drops to maintain scarcity), and dynamic issuance (scaling emissions based on TVL or market conditions).
- Reward Multipliers: Adjust rates to direct liquidity efficiently. Consider boosted staking (higher yields for longer commitments), tiered incentives (higher rewards for smaller LPs to promote decentralization), or concentrated liquidity mining (extra rewards for liquidity within key price ranges).
- Vesting Mechanics: Reduce sell pressure and encourage long-term participation. Look into linear vesting (gradual unlocks), lock-up multipliers (higher rewards for longer commitments), and bonded liquidity mining (rewards must be restaked before withdrawal).

## Resources

- [Liquidity Mining: The Good, The Bad, The Ugly (Gauntlet Team)](https://www.gauntlet.xyz/resources/liquidity-mining-the-good-the-bad-the-ugly)
- [How to Implement a Stake and Reward Contract in Solidity (Alberto Cuesta Cañada)](https://hackernoon.com/how-to-implement-a-stake-and-reward-contract-in-solidity)

## Examples

### Synthetix sETH/ETH liquidity mining

Link: https://blog.synthetix.io/

In July 2019, Synthetix initiated a four-week trial to incentivize liquidity provision for the sETH/ETH pool on Uniswap V1. Participants who staked their liquidity provider (LP) tokens received SNX rewards, initially constituting 5% of the weekly SNX staking rewards, approximately 72,000 SNX tokens per week. These rewards were distributed weekly based on each participant’s share of the total staked liquidity. The program successfully attracted significant liquidity to Synthetix’s synthetic asset pools and served as an early model for liquidity mining, where rewards were adjusted as market depth improved.

### Yearn Finance YFI token launch

Link: https://yearn.fi/

In July 2020, Yearn Finance introduced its governance token, YFI, through a unique liquidity mining initiative. Unlike traditional token launches, Yearn Finance distributed 100% of the 30,000 YFI tokens to users who provided liquidity to specific pools on platforms like Curve and Balancer. Participants could earn YFI by supplying assets to these pools and staking the resulting liquidity provider tokens in Yearn’s contracts.
