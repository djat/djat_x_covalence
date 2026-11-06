---
name: "Demurrage"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/demurrage/"
captured_at: "2026-07-17"
---

# Demurrage

> Continuous decay applied to held tokens, automatically reducing their quantity or value over time.

Demurrage implements automatic value decay for held tokens, creating a holding cost that incentivizes active circulation. The mechanism typically applies a fixed annual rate of reduction to token balances, calculated and applied continuously or at regular intervals. These deductions can be burned, redistributed to active participants, or channeled to a common fund. Unlike simple inflation which dilutes all holders equally, demurrage specifically targets held tokens to encourage circulation. This creates a natural pressure against value accumulation while rewarding those who maintain active engagement with the system through activities like spending, lending, or productive deployment of assets.

The concept originated in the 1920s with economist Silvio Gesell's proposal for "free money" that would lose value over time to maintain economic velocity. Gessell’s ideas led to successful experiments like the Wörgl stamp scrip during the Great Depression. In 2013, Freicoin became the first cryptocurrency to implement demurrage, applying a 5% annual fee on held coins to encourage circulation.

**Advantages**

- Targeted Penalization: Unlike inflation, which affects all holders equally, demurrage creates targeted incentives by specifically penalizing inactive holdings.
- Automated Redistribution: Enables systematic value transfer from passive to active participants without requiring manual intervention or governance decisions.
- Supply Management: Provides an automatic mechanism for contracting token supply over time.

**Limitations & Risks**

- Value Retention: Makes the asset unsuitable as a long-term store of value, potentially limiting its adoption in certain use cases.
- Behavioral Friction: May create artificial transaction patterns as users attempt to avoid decay penalties rather than transact based on genuine need.
- Accounting Complexity: Continuous decay challenges financial reporting and integration with existing DeFi primitives.

**Design Considerations**

- Decay Rate: Set a rate that encourages circulation without excessive friction. Options include variable decay (lower rates for active users), progressive demurrage (fees increasing with inactivity), and dynamic demurrage (rates adjusting to network velocity or liquidity).
- Fee Distribution: Decide how to allocate collected fees. Mechanisms include burning (reducing total supply), redistribution (rewarding active users via transactions or staking), and treasury allocation (funding public goods, ecosystem development, or liquidity incentives).
- Exemption Rules: Define conditions for avoiding decay, such as active staking (exempting locked tokens), liquidity provision (shielding users contributing to DeFi pools), and velocity-based exemptions (protecting wallets meeting transaction thresholds).

## Resources

- [Demurrage (currency) (Wikipedia)](https://en.wikipedia.org/wiki/Demurrage_(currency))
- [Demurrage (P2PF Wiki)](https://wiki.p2pfoundation.net/Demurrage)
- [Demurrage vs. Inflation (Josh Sidman - Silvio Gessell Foundation)](https://joshsidman.substack.com/p/demurrage-vs-inflation)
- [Demurrage advantages & opportunities (Web3Economy)](https://money.web3economy.io/web3-network-money/demurrage-advantages-and-opportunities)

## Examples

### Freicoin

Link: https://freico.in/

Implemented a 5% annual demurrage rate on held coins, automatically deducting value through a continuous decay function. The demurrage fees were redistributed to miners to maintain network security while encouraging coin circulation.

### XRP Ledger

Link: https://xrpl.org/

Provided native support for demurrage tokens through custom currency codes that indicate the demurrage rate. The platform allows creating separate versions of tokens with varying demurrage rates, displayed as "XAU (-0.5%pa)" format.

### Perishable USD (PUSD)

Link: https://ethresear.ch/t/perishable-usd-an-uncollateralized-stablecoin-based-on-demurrage/3979

A proposed uncollateralized stablecoin design that uses a 5% annual demurrage rate as its core stability mechanism. When the price rises above $1, the protocol prints new PUSD as helicopter money, while price drops below $1 trigger natural supply contraction through the continuous demurrage decay.

### Circles Demurrage

Link: https://circles.garden/welcome

Implements a 7% annual demurrage rate as a core mechanism to maintain fair distribution of purchasing power. While users continuously mint new tokens at a fixed rate, the demurrage ensures that those who accumulate large balances face natural dilution over time. This creates an equilibrium where balances above 120,804 tokens experience net decay while smaller balances grow, helping maintain economic participation across the network.
