---
name: "Delegated Domain Allocation"
categories:
  - "Allocation"
source_url: "https://mechanism.institute/library/delegated-domain-allocation/"
captured_at: "2026-07-17"
---

# Delegated Domain Allocation

> Empowers individual experts with budgets to independently distribute resources.

Delegated Domain Allocation (DDA) decentralizes the fund allocation process by empowering trusted individuals to independently allocate portions of the overall budget. These delegates are tasked with allocating funds to initiatives that they believe align with the overarching goals of the system. Delegates are chosen based on their track record of expertise and network connectivity and can be compensated through fixed fees or as a portion of their allocation budget. Additional mechanisms can be used to incentivize high quality allocations, such as vested or time-locked tokens of the overall system and bonuses based on profitability or impact metrics of initiatives funded. The size of a delegate’s budget can also be dynamically adjusted based on these performance indicators. Penalty mechanisms such as slashable bonds can also be used to disincentivize low-quality or fraudulent allocations. By empowering and incentivizing individual allocators, DDA can address common issues in committee and voting-based allocation mechanisms, such as risk aversion and popularity contest dynamics.

DDA evolved from “scout programs” used in Venture Capital to incentivize entrepreneurs and influencers to source deals. Scouts are given capital to invest in startups and receive a share of the profits if the startups succeed. In 2022 Questbook productized this mechanism for DAO grant programs like Arbitrum and Compound. This approach allows for more targeted resource distribution while maintaining transparency and accountability through onchain tracking of fund allocation and performance.

**Advantages**

- Agility: Delegates can act quickly and take bold risks, supporting high-potential projects that larger bodies might overlook.
- Targeted Expertise: Fund allocation decisions benefit from the specialized knowledge and networks of selected delegates.
- Performance Accountability: Dynamic budget adjustments and performance metrics incentivize delegates to make thoughtful, impactful decisions.

**Limitations & Risks**

- Subjectivity: Delegate decisions may reflect personal preferences or biases rather than broad system goals.
- Power Concentration: Risks arise if too much decision-making authority is concentrated in a small group of delegates.
- Misalignment of Incentives: Poorly designed incentive structures may lead to suboptimal fund distribution or conflicts of interest.

**Design Considerations**

- Delegate Selection: Ensure expertise and alignment with system goals. Mechanisms include reputation-based delegation, where past contributions determine eligibility, sortition, randomly selecting delegates from a qualified pool to prevent centralization, and web of trust, requiring endorsements from existing delegates to onboard new members.
- Performance Metrics: Define measurable criteria to track delegate effectiveness.
- Dynamic Budget Allocation: Adjust delegate budgets based on performance. Consider tiered budget scaling, where top-performing delegates receive increased capital, slashing mechanisms, reclaiming funds from misaligned or low-performing delegates, and revenue-sharing models, where successful allocations generate ongoing rewards tied to project impact.
- Risk Tolerance: Balance autonomy with safeguards against misallocation. Options include spending caps, limiting how much a single delegate can allocate within a given period, multi-chamber governance, requiring additional approvals for large allocations, and stake-backed bonds, where delegates stake funds that can be slashed for fraudulent or low-quality decisions.

## Resources

- [Science Angels (Science Better)](https://www.scibetter.com/angels)
- [Questbook proposal for Delegated Domain Allocators (Questbook)](https://blog.questbook.xyz/posts/delegated-domain-allocators/)

## Examples

### Arbitrum

Link: https://forum.arbitrum.foundation/t/delegated-domain-allocation-by-questbook/14081

Implementation of DDA through Questbook focused on decentralizing its grants program by appointing domain allocators to manage specific funding categories. These allocators are empowered to distribute resources to projects within their designated focus areas, such as developer tooling or community growth.

### Compound

Link: https://www.comp.xyz/t/cgp-2-0-delegated-domain-allocation-by-questbook/3352/63

Adopted the DDA model through Questbook as part of its CGP 2.0 initiative to streamline its governance and grants process. Domain allocators are designated to oversee fund distribution within distinct areas of expertise, such as protocol upgrades or ecosystem developments, and operate within pre-defined budgets and are evaluated based on the impact of their funding decisions.
