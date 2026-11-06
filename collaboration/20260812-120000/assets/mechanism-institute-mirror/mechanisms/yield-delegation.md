---
name: "Yield Delegation"
alias: "Crowdstaking"
categories:
  - "Fundraising"
source_url: "https://mechanism.institute/library/yield-delegation/"
captured_at: "2026-07-17"
---

# Yield Delegation // Crowdstaking

> Users stake assets and direct the yield to projects while retaining ownership of their principal, often in exchange for project tokens proportional to contributed yield.

Yield delegation allows projects to raise capital by having supporters delegate the yield from their staked assets rather than transferring the assets themselves. When users stake their assets, they retain ownership of the principal while the generated yield flows to the project. Projects can receive these yields either as donations or as a means of payment for purchasing rights, such as governance tokens or lottery tickets. Such rights can be allocated pro rata in proportion to the portion of yield remitted over a given period. This creates a model where supporters can fund projects by foregoing future yield rather than parting with the assets.

One of the first projects to implement this mechanism was PoolTogether in 2020. This no-loss lottery used vaults to aggregate yield from user deposits that would be periodically awarded to one of the depositors. Another early example was Popcorn, launched in 2021 as a yield aggregator that extracted fees from yield-generating strategies and directed them to charitable organizations. This mechanism has since been adopted by various projects seeking to leverage psychological preferences around capital retention while still accessing funding.

**Advantages**

- Psychological Appeal: Reduces resistance to participation by allowing supporters to retain their principal. Users maintain ownership of their base assets while supporting projects.
- Steady Revenue Stream: Projects receive continuous funding through yield generation.
- For-profit & Non-profit: Can be used either in a donation model or as an investment mechanism when used in exchange for tokens.

**Limitations & Risks**

- Low Capital Efficiency: Large amount of staked assets needed to generate meaningful funding.
- Slow Capital Formation: Takes significant time to accumulate substantial funding through yield.
- Market Dependency: Funding stream varies with market yield rates.

**Design Considerations**

- Asset Selection: Optimize for yield potential and stability. Consider high-yield liquid staking tokens (LSTs), maximizing rewards while retaining flexibility, stable-yield assets, such as staked ETH, reducing volatility, and multi-asset staking, allowing diversified contributions across different yield-bearing assets.
- Lock-up Parameters: Balance user flexibility with predictable funding streams. Options include fixed staking periods, ensuring consistent project funding but limiting user liquidity, rolling lock-ups, where users can unstake after a notice period, and stake-weighted benefits, where longer commitments provide greater governance influence or reward multipliers.
- Yield Distribution: Structure allocation between stakeholders for sustainability. Look into pro-rata yield distribution, where funding recipients receive rewards proportionally to delegated stake, and tiered contribution models, where larger or longer-term stakers gain additional perk.

## Examples

### Octant

Link: https://octant.app/

Implemented yield delegation for public goods funding, where the Golem Foundation stakes 100,000 ETH and distributes 70% of the staking rewards to the community for allocation between personal claims and charitable donations.

### Breadchain

Link: https://breadchain.mirror.xyz/nwQx4CqPAcwZ5zSNB2_K25N1quOF1NGcKaYcS3S33CA

Created a cooperative model where users stake xDAI to generate sDAI yield, which flows to a democratically managed treasury. Stakers receive BREAD tokens equivalent to their staked amount, serving both as collateral and as a local currency within their ecosystem.

### PoolTogether

Link: https://pooltogether.com

Prize savings protocol that allows users to deposit assets into prize vaults, where the yield generated from these deposits is distributed as random prizes. Participants can deposit tokens like USDC, WETH, or DAI into the vaults or swap directly into prize tokens. These deposits generate yield by interacting with lending protocols (initially Compound and now Aave V3 on Optimism). The collected yield from all deposits is pooled and awarded as prizes through daily random draws. Users can withdraw their original deposits at any time, ensuring a “no-loss” system where only the yield is used for the prizes.

### MorpheusAI Capital Provider

Link: https://mor.org/MOR20

Uses yield delegation by allowing users to deposit stETH into a smart contract that generates staking yield. The yield is allocated to multiple purposes: a portion is used to market buy MOR tokens, some is paired with MOR to provide Protocol-Owned Liquidity, and some is used to buy and burn MOR to reduce the circulating supply.
