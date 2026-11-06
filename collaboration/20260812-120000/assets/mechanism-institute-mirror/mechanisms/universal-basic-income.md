---
name: "Universal Basic Income"
categories:
  - "Allocation"
source_url: "https://mechanism.institute/library/universal-basic-income/"
captured_at: "2026-07-17"
---

# Universal Basic Income

> Regular, unconditional payments to all participants, typically distributed at predetermined intervals.

Universal Basic Income (UBI) establishes a systematic framework for distributing regular, equal payments to all qualified participants within a defined community or system. It operates through three core components: a standardized payment amount, a predetermined distribution frequency, and a verification system to establish participant eligibility. The mechanism aims to create a baseline economic floor, ensuring all members can access minimum resources regardless of their circumstances or financial activity.

The idea of UBI dates back to Thomas Paine’s 1797 pamphlet *“Agrarian Justice,”* where he proposed payments to all citizens funded by a land tax to address resource inequality. In the mid-20th century, various countries conducted significant experiments, including Canada's Mincome project and Alaska's Permanent Fund Dividend. Democracy Earth Foundation proposed onchain UBI in its 2017 whitepaper, The Social Smart Contract, marking a shift toward automated, decentralized distribution systems. Projects like Circles UBI in 2020 pioneered the first working blockchain implementations, followed by Proof of Humanity in 2021, which introduced additional verification layers to ensure one-person-one-account distribution. Worldcoin emerged as one of the most extensive experiments in UBI distribution, reaching more than 9 million verified users by the end of 2024.

**Advantages**

- Equal Access: Provides baseline economic participation opportunities to all verified members.
- Predictable Distribution: Creates a reliable, transparent system for regular token distribution to all participants.
- Network Effects: Encourages continuous participation and engagement within the ecosystem.

**Limitations & Risks**

- Token Value Stability: Continuous minting of tokens can lead to inflationary pressures affecting purchasing power.
- Network Participation: Success depends on broad acceptance and use of the distributed tokens.
- Sybil attacks: Multiple accounts created by single entities can drain resources and distort distribution, potentially undermining the system's ability to provide equitable basic income to genuine participants.

**Design Considerations**

- Verification Mechanics: Implement identification mechanisms to prove uniqueness and singularity and prevent Sybil attacks. Options include issuing verifiable credentials or soul-bound tokens based on biometrics, government IDs, or vouching.
- Emission Rate: Structure inflation-aware issuance models to maintain economic sustainability. Mechanisms include fixed supply caps (preventing hyperinflation), dynamic issuance (where UBI payouts fluctuate based on economic activity or protocol revenue), and burn-offset mechanisms (where excess supply is removed based on network engagement).
- Distribution Parameters: Determine payment frequency (e.g., daily, weekly, monthly) based on user needs and network constraints. Implement vesting schedules to prevent instant liquidation and stabilize token value.

## Resources

- [Universal Basic Income (Wikipedia)](https://en.wikipedia.org/wiki/Universal_basic_income)
- [The Social Smart Contract (Democracy Earth Foundation)](https://github.com/DemocracyEarth/paper)

## Examples

### Circles UBI

Link: https://aboutcircles.com/

Built on Gnosis Chain, it enables participatory currency creation. Users receive 1 Circle (CRC) token per hour automatically and can mint their own personal currency at the same rate. All tokens are automatically demurred at a rate of 7% per year. To join the network, new participants need verification from three existing trustees, implementing a "web of trust" mechanism where connections between users enable token flows throughout the network. The platform's v2 contracts leverage the ERC-1155 token standard, supporting multiple token types including personal, group, and organizational currencies. Circles provides reference implementations for minting, burning, and redeeming group currencies, allowing for custom policy creation.

### Proof of Humanity UBI

Link: https://proofofhumanity.id/

Launched as the first application built on the Proof of Humanity registry, which ran on the Ethereum blockchain. At launch, 1 UBI token was streamed per hour per verified human (720 UBI per month). 10 million UBI tokens minted at genesis with 20% allocated to early contributors, 40% for initial liquidity mining, 40% for the UBI community treasury. The distribution parameters became a subject of significant debate within the DAO up until it voted in favor of forking in 2022, highlighting the challenge of balancing fair distribution with token value stability.

### GoodDollar

Link: https://www.gooddollar.org/

Distributes G$ tokens daily to verified members through a sustainable funding mechanism. The protocol operates across multiple chains, with token creation on Ethereum mainnet and distribution on L2s and sidechains like Celo and Fuse to ensure accessibility and low costs. Unlike many crypto projects, GoodDollar had no pre-mint, and 80% of minted tokens go directly to UBI distribution, with new tokens minted based on deposits into the GoodReserve. The system is funded through interest generated from DeFi protocols, yield farming, and corporate support. Users must verify their identity through face verification to claim daily UBI, which is equally divided among all active claimants in a 24-hour period.
