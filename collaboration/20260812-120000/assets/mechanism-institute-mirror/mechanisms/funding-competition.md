---
name: "Funding Competition"
categories:
  - "Allocation"
source_url: "https://mechanism.institute/library/funding-competition/"
captured_at: "2026-07-17"
---

# Funding Competition

> Allocates a predetermined funding amount to one or more recipients through a competitive selection process.

In funding competitions, a fixed funding pool is allocated based on predefined criteria and competitive evaluation. Organizations specify the problem to be solved and the available funding, while participants submit proposals during a set timeframe or until satisfactory solutions emerge. This approach enables direct comparison of all potential solutions, ensuring the selection of optimal proposals rather than accepting solutions based on their order of arrival. The evaluation can be conducted through various methods including voting, expert assessment, or satisfaction of objective criteria.

This concept evolved from government procurement processes and prize competitions. One of the early onchain implementations was DAOstack’s competition scheme, as DAOs sought more efficient treasury management approaches. Platforms like Jokerace and Nouns Prop House further popularized the approach.

**Advantages**

- Resource Optimization: Enables direct comparison of multiple solutions to select the most effective proposal for a given funding amount.
- Problem-Driven Allocation: Allows organizations to proactively direct resources toward specific challenges rather than reactively funding proposals.
- Quality Enhancement: Competition among providers incentivizes higher quality proposals and more innovative solutions.

**Limitations & Risks**

- Participation Uncertainty: Success depends on attracting sufficient quality proposals during the competition period.
- Resource Lock: Funds must be reserved for the duration of the competition, potentially limiting other opportunities.
- Evaluation Complexity: Comparing multiple proposals simultaneously can make the selection process more challenging.

**Design Considerations**

- Eligibility Requirements: Define submission criteria to ensure quality participation. Mechanisms include token-gated entry, restricting participation to verified stakeholders, allowlists, pre-selecting vetted participants, submission fees, deterring low-effort entries while funding competition costs, and refundable bonds, requiring participants to stake tokens that are returned upon valid submission.
- Incentive Structure: Optimize reward distribution to encourage both quality and participation. Consider tiered rewards, where top submissions receive proportionally larger payouts, participation incentives, offering small rewards to all valid entries to reduce winner-takes-all discouragement, and follow-on funding, where high-potential but non-winning proposals receive partial support for further development.
- Competition Parameters: Structure the contest to balance engagement and efficiency. Options include fixed-duration competitions, ensuring clear deadlines and urgency, rolling competitions, where rounds reopen periodically to attract ongoing participation, and multi-stage funding, where initial winners receive milestone-based funding to ensure continued accountability.
- Evaluation Mechanism: Choose a selection process aligned with governance priorities. Look into quadratic voting, amplifying collective preference while limiting dominance by large stakeholders, expert panels, assigning final decision-making to specialized reviewers, and scoring models, where predefined metrics determine winning submissions based on measurable performance indicators.

## Resources

- [Government Procurement (Wikipedia)](https://en.wikipedia.org/wiki/Government_procurement)
- [The Power of Incentive Prize Competitions (Christopher Frangione, Jennifer Bravo, Stephanie Wander)](https://investinresults.org/chapter/power-incentive-prize-competitions.html)
- [What is a Competitive Grant? (GrantCycle)](https://grantcycle.com/article/what-is-a-competitive-grant)
- [Effective operation of competitive research funding systems (OECD)](https://www.oecd.org/en/publications/effective-operation-of-competitive-research-funding-systems_2ae8c0dc-en.html)

## Examples

### Nouns Prop House

Link: https://prop.house/

Launched as an onchain community funding platform that transforms traditional grant programs into competitive rounds. The system uses two key components: Houses (collections of funding rounds) and Rounds (actual competitions). Each round can distribute ETH, ERC20 tokens, or NFTs to winners, with voting conducted on Starknet for cost efficiency. The platform features both timed rounds with specific proposal and voting periods, and infinite rounds that run until finalization.

### Jokerace

Link: https://www.jokerace.io/

Funding competition platform where people submit entries, then vote on them. Competition creators can let anyone participate or restrict access through allowlists, and set how long each phase lasts. There is also a self-funding option, where creators can direct 50% of all submission and voting fees into a reward pool, creating an incentive cycle where more participation leads to bigger prizes. Participants can earn rewards, reputation points, and credentials based on their performance, making it useful for everything from grant programs and hackathons to community decisions and idea competitions.

### DAOstack Competition

Link: https://github.com/daostack/arc/blob/master/contracts/schemes/Competition.sol

Reputation-weighted voting on competitive proposals. The system supports up to 100 winners with customizable reward distributions across multiple types including ETH, ERC20 tokens, and non-transferable reputation points. Competition creators can configure key parameters such as submission and voting periods, maximum votes per participant, and reward allocation percentages between winners. With features like tie-breaking mechanisms and a 90-day reward redemption window, this implementation served as a pioneering model for managing complex multi-winner competitions.
