---
name: "Bounty"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/bounty/"
captured_at: "2026-07-17"
---

# Bounty

> Predefined reward offered for completing a specific task or achieving a predetermined objective, with payment contingent on verification of successful completion.

Bounties function as task-based incentive mechanisms where rewards are allocated upon successful completion and verification. The system typically involves three main roles: bounty creators who define tasks and provide funding, bounty hunters who complete the tasks, and verifiers who confirm task completion. Smart contracts hold the reward funds in escrow and automate payment distribution upon verification. Tasks can range from identifying security vulnerabilities to creating content or developing software features. Advanced implementations may include features like partial payments for milestone completion, tiered reward structures based on submission quality, or time-based bonuses to encourage rapid responses.

The concept originated in traditional software development, with Hunter & Ready launching the first "Bug for a Bug" program in 1981, followed by Netscape's pioneering cash reward program in 1995. In the blockchain space, bounties gained prominence in the 2017 ICO boom, with projects issuing tokens for completion of specific tasks like translation and social media promotion. During this time, several projects launched bounty marketplaces to standardize this practice, such as Gitcoin (before later pivoting to donation matching) and Bounties Network. Later on, specialized marketplaces emerged for bug bounties in particular, such as Immunefi, Sherlock and Hats Finance.

**Advantages**

- Resource Optimization: Enables projects to access a global talent pool without maintaining full-time staff.
- Aligned Incentives: Creates direct correlation between value delivery and compensation.
- Parallel Problem-Solving: Multiple participants can work simultaneously on the same challenge, increasing the likelihood of finding optimal solutions.

**Limitations & Risks**

- Specification Challenges: Unclear task definitions can lead to disputes and wasted effort.
- Duplicate Work: Multiple participants may work on the same task simultaneously without coordination.
- Quality Variance: Without proper verification mechanisms, may incentivize quick, low-quality submissions over thorough, high-quality work.
- Verification Overhead: Can require significant resources to properly validate submissions and manage disputes.

**Design Considerations**

- Reward Structure: Balance fixed and variable rewards based on task complexity, expertise, and market conditions. Options include tiered rewards (payouts based on submission quality), milestone-based payouts (partial payments for phased completion), and time-based bonuses (extra incentives for early submissions).
- Submission Process: Define clear requirements for evaluation without excessive barriers. Include structured templates (standardizing data for easier review), commit-and-reveal schemes (concealing solutions until submission to prevent copying), and reputation-based weighting (streamlined verification for trusted contributors).
- Time Parameters: Maintain urgency while allowing quality work. Consider rolling deadlines (accepting submissions until final cutoff), priority time slots (faster reviews for urgent tasks), and grace periods (allowing revisions before rejection).
- Participation Requirements: Ensure capable contributors with criteria like reputation-gated access (verified credentials or past bounties), staking-based entry (requiring token stakes as commitment), and skills-based whitelisting (proof of expertise, e.g., GitHub history or hackathon achievements).

## Resources

- [Bug Bounty Program (Wikipedia)](https://en.wikipedia.org/wiki/Bug_bounty_program)
- [Bounty (CrypticOcean)](https://www.hackquest.io/en/glossary/Bounty)

## Examples

### Hats Finance

Link: https://hats.finance/

Operates a decentralized bug bounty protocol with several unique features: Non-custodial vault system where projects create bounty pools using their native tokens and pay-for-results model where projects only pay fees (20%) when vulnerabilities are discovered. There are two competition types: public competitions open to all auditors with first-come-first-served submissions and private competitions restricted to whitelisted auditors for stealth projects. It relies on an onchain submission system that filters spam and ensures only high-quality reports reach project teams. Hats Finance has stated that it will integrate with Kleros for decentralized arbitration.

### Sherlock

Link: https://www.sherlock.xyz/

Implements a three-party audit marketplace system where protocols seek audits, stakers provide coverage, and security experts (called Watsons) perform audits. Protocols can receive smart contract coverage of up to 50% for both white-hat bounties and black-hat exploits. Stakers deposit USDC to earn yield from protocol premiums and SHER token incentives. Security experts compete in audit contests with dedicated prize pools, with top performers promoted to Senior Watson status. Additionally, Sherlock employs a three-tiered dispute resolution system for bug bounties: starting with a Sherlock team member as judge, escalating to a 7-member Protocol Claims Committee for a $1,000 fee, and culminating in the UMA Optimistic Oracle as final arbitrator for a $15,000 fee. Before escalation, parties can engage in a 14-day supervised negotiation period, promoting efficient dispute resolution while maintaining professional conduct.

### POIDH

Link: https://poidh.xyz/

POIDH ("pics or it didn't happen") allows anyone to create micro-bounties to pay others for completing real-world tasks. The protocol operates through a three-step process: 1) creator escrows tokens to create a bounty; 2) claimant submits visual proof of task completion through a photo; 3) creator reviews submissions to either accept (transferring funds to the claimant) or reject them. The system employs visual verification as the proof mechanism, creating a privacy-preserving marketplace for micro-tasks. When a creator accepts a submission, they receive the proof photo as an NFT while the claimant receives the escrowed payment.
