---
name: "Vesting"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/vesting/"
captured_at: "2026-07-17"
---

# Vesting

> Gradually grants ownership of tokens to recipients based on time elapsed or milestones achieved, with unvested tokens subject to forfeiture.

Token vesting enables conditional token ownership where recipients earn their allocation over time through continued participation. The mechanism automatically allocates tokens to the recipient according to a predefined schedule. Common vesting patterns include linear release (steady stream) or monthly release and cliff periods (initial waiting period). The mechanism can also incorporate revocation conditions, allowing issuers to reclaim unvested tokens if recipients fail to meet obligations. In addition to time-based vesting, some projects have introduced variations tied to protocol metrics like market capitalization or trading volume benchmarks to create additional alignment with performance goals.

The concept originated from traditional equity compensation, where companies would grant stock options that vest over time to retain employees. Blockchain implementations emerged during the ICO boom of 2017 as projects sought ways to ensure sustained contribution from team members and advisors. OpenZeppelin later standardized customizable vesting schedules for ERC-20 tokens. A significant evolution came in 2022 with ERC-5725, which transformed vesting positions into transferable NFTs, enabling secondary market trading of future token rights. Projects like Hedgey further innovated by creating DeFi primitives around vesting, including the ability to borrow against vested tokens and create custom vesting schedules with forward-starting periods.

**Advantages**

- Distribution Control: Compared to instant token distributions, vesting enables precise control over supply entering circulation, preventing market flooding that often occurs with unlocked airdrops.
- Participation Quality: The time delay between contribution and reward realization attracts participants focused on long-term value creation, unlike instant reward mechanisms that can attract short-term opportunists.
- Sustained Alignment: Unlike lockups, can revoke future tokens if recipients stop contributing.

**Limitations & Risks**

- Administrative Complexity: Requires ongoing management of vesting status and forfeiture conditions.
- Reward Uncertainty: The value of vested tokens at release may differ significantly from their value when granted, creating misalignment between contribution and compensation.

**Design Considerations**

- Schedule Structure: Balance immediate access with long-term retention. Options include linear vesting (gradual unlocks), cliff vesting (delayed start, then gradual release), backloaded vesting (accelerated unlocks toward later stages), and dynamic curves (adjusting schedules based on participation or governance activity).
- Transferability Model: Decide between non-transferable and tradeable vesting rights. Consider ERC-5725 vesting NFTs (sellable or used as collateral), soulbound contracts (permanently tied to recipients), and delegated vesting (assignable rights, claimable only at full maturation).
- Release Triggers: Choose between time-based (fixed schedules), milestone-based (performance-linked unlocks), or hybrid approaches.
- Claims Process: Choose between automatic or manual claims for token releases.

## Resources

- [VestedERC20 (ZeframLou)](https://github.com/ZeframLou/vested-erc20)
- [ERC-5725: Transferable Vesting NFT](https://eips.ethereum.org/EIPS/eip-5725)
- [When to use vesting vs lockups for your tokens (Liquidfi)](https://www.liquifi.finance/post/when-to-use-vesting-vs-lockups-for-your-token)

## Examples

### OpenZeppelin VestingWallet

Link: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/finance/VestingWallet.sol

Offers a streamlined approach with linear vesting for both ERC20 tokens and native cryptocurrency, using a simple mathematical formula to calculate continuous token releases based on elapsed time.

### Hedgey

Link: https://hedgey.finance/

Vesting platform that supports both linear (per-second) and periodic (monthly/yearly) unlock strategies, customizable cliff periods, backdated start dates, and revocation capabilities. It integrates governance features, allowing vested tokens to maintain voting rights and enabling partial or full delegation to multiple addresses.
