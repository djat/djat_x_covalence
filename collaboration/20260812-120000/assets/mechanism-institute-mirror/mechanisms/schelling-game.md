---
name: "Schelling Game"
alias: "Dispute Resolution Game"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/schelling-game/"
captured_at: "2026-07-17"
---

# Schelling Game // Dispute Resolution Game

> Coordinates group decision-making by rewarding participants who align with the majority while penalizing those who deviate, creating a natural incentive to choose the most obvious "focal point.”

A Schelling game leverages game theory principles where participants independently submit their judgment on a question or outcome, with rewards distributed based on alignment with the majority decision. The mechanism typically requires participants to stake assets as a commitment, which can be slashed if their choice deviates significantly from the consensus. This creates a powerful incentive structure where the optimal strategy is to choose what you believe others will choose, naturally converging on the most obvious or truthful answer. The system often implements multiple rounds of voting, appeal mechanisms, and stake-weighted voting to enhance the quality of decision-making.

The concept originates from Thomas Schelling's 1960 work "The Strategy of Conflict," where he demonstrated that people can often coordinate their behavior without communication by choosing obvious focal points. This principle was first implemented onchain by Augur in 2015 for determining real-world outcomes when automated oracles were insufficient. Kleros used Schelling games for decentralized dispute resolution by randomly selecting token stakers as jurors who independently evaluate evidence and vote on case outcomes, with financial incentives structured to reward consensus with the majority. Modern implementations can incorporate cryptographic commit-reveal schemes or zero-knowledge proofs to prevent gaming and multiple rounds of escalating stakes to ensure high-quality outcomes.

**Advantages**

- Self-reinforcing Truth: Creates economic incentives for participants to converge on truthful or optimal outcomes without the need for external verification systems or trusted oracles.
- Minimizes Communication Overhead: Enables coordination without requiring participants to communicate directly, reducing governance bandwidth requirements.
- Scalable Participation: Maintains effectiveness across varying participant counts while potentially improving accuracy with larger pools.
- Adaptive Complexity: Can handle questions of varying complexity and subjectivity that would be difficult to resolve algorithmically.

**Limitations & Risks**

- Convergence Without Correctness: May result in consensus around a convenient but incorrect answer if that emerges as the natural focal point.
- Coordination Attacks: Vulnerable to offchain collusion and bribing attacks, especially in low-liquidity or early-stage systems.
- Complexity-Quality Tradeoff: As question complexity increases, the likelihood of finding a clear focal point decreases, limiting applicability for nuanced issues.

**Design Considerations**

- Stake Calibration: Adjust deposit sizes dynamically based on historical accuracy, market liquidity, or decision impact. Implement progressive staking where participants with stronger reputations or higher past accuracy contribute lower stakes.
- Participant Selection: Define eligibility criteria to ensure informed decision-making. Use randomized juror selection to prevent strategic positioning, reputation-weighted entry where past accuracy increases selection probability, or knowledge verification tests before granting participation rights in complex cases.
- Incentive Structure: Design reward and penalty mechanisms that maximize the correlation between honest reporting and financial outcomes. Implement majority alignment multipliers where larger consensus results in higher payouts, and slashing escalations where repeat dishonest behavior leads to increasing penalties over time.
- Appeal Mechanisms: Consider implementing multiple rounds or escalation paths to handle contested outcomes and increase decision reliability.

## Resources

- [Focal Theory (game theory)](https://en.wikipedia.org/wiki/Focal_point_(game_theory))
- [An Analysis of p+ε Attacks on Various Models of Schelling Game Based Systems (William George and Clément Lesaege)](https://cryptoeconomicsystems.pubpub.org/pub/george-schelling-attacks/release/7?readingCollection=a1e776d2)

## Examples

### Kleros Dispute Resolution

Link: https://kleros.io/

Implements a decentralized arbitration protocol where disputed transactions are resolved by randomly selected jurors who evaluate evidence and vote on outcomes. Jurors stake the platform's PNK token and earn fees for coherent judgments (those that match the majority), while losing stakes for divergent decisions. The system includes an appeal process where cases can be escalated to larger juror panels with progressively higher stakes, creating economic disincentives against sustained manipulation.

### DAOstack Voter Rewards/Penalties

Link: https://docs.google.com/document/d/1b3UXvIDjxTVjS1nZNAn0umSY4DT5Y1yJeNHg07ny_5k/edit?tab=t.0#heading=h.20dru87luru6

Allows DAOs to configure reputation rewards specifically for members who vote with the winning side, and reputation slashing for those who vote with the losing side. Voters use their non-transferable reputation to vote on proposals, knowing they'll receive additional reputation if they select what most others select (and lose reputation for voting against the majority). This creates a direct incentive to vote based on what one believes others will decide, rather than arbitrary preferences.
