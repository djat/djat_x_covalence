---
name: "Quest"
alias: "Micro Reward"
categories:
  - "Rewards and Penalties"
source_url: "https://mechanism.institute/library/quest/"
captured_at: "2026-07-17"
---

# Quest // Micro Reward

> A gamified process where participants are incentivized to complete tasks or solve problems.

Quests help to achieve system-level objectives by decomposing them into discrete, verifiable tasks that individuals can complete for predetermined rewards. Participants select from available quests, complete required actions, and receive rewards upon verification. The mechanism can incorporate achievement levels, completion streaks, or point multipliers to encourage sustained engagement. Tasks typically range from simple to complex multi-step challenges, with rewards varying based on difficulty and strategic importance to the organizing entity. Advanced implementations may include features like time-gating, difficulty progression, or cooperative elements to maintain long-term engagement and prevent reward farming.

Quest mechanisms originated in role-playing games and loyalty programs, which were used to guide player progression and maintain engagement. Onchain quests emerged around 2020 as protocols sought ways to drive user engagement and education. RabbitHole pioneered their use for protocol onboarding, while subsequent platforms like Questchain introduced quest creation and verification innovations. The mechanism has since evolved into various formats, including daily tasks, seasonal campaigns, and skill-based challenges.

**Advantages**

- Guided Learning: Provides structured pathways for users to learn about and engage with protocols through hands-on experience.
- Measurable Engagement: Enables precise tracking of user participation and completion rates across different task types.
- Progressive Difficulty: Allows for a gradual increase in task complexity, helping users build expertise while maintaining engagement.

**Limitations & Risks**

- Sybil Attacks: Users may create multiple accounts to complete simple quests repeatedly.
- False Engagement: Users might script automated interactions or share solution paths, bypassing the intended learning or engagement objectives while claiming rewards.

**Design Considerations**

- Task Structure: Balance complexity, completion time, and rewards. Consider tiered difficulty (progressing from simple to complex tasks) and multi-path quests (allowing users to choose routes based on interests or expertise).
- Progression System: Encourage sustained engagement with milestone-based rewards. Look into XP and leveling (unlocking higher-tier quests), streak-based bonuses (rewarding consecutive participation), and quest trees (branching paths unlocking specialized rewards).
- Verification Methods: Ensure task completion integrity based on complexity. Consider onchain proofs (verifying blockchain transactions), zero-knowledge task proofs (confirming completion without revealing data), and challenge-response tests (human interaction to prevent bots).
- Reward Distribution: Scale rewards dynamically to maintain sustainability. Options include scaling rewards (higher incentives for early participants), reputation-weighted rewards (higher payouts for proven contributors), and seasonal reward pools (distribution based on relative participation).

## Resources

- [What are Web3 Quests? (Peter Jonas)](https://thirdwavelabs.com/blog/what-are-web3-quests/)
- [Crypto Quests: What They Are, How they Work, Popular Platforms and How to Use them (Olya Apostolova)](https://www.blockchain-ads.com/post/crypto-quest)
- [Quests in Web3: What Works and What Doesn’t (rzlt)](https://rzlt.io/quests-in-web3-what-works-and-what-doesnt/)

## Examples

### Galxe

Link: https://www.galxe.com/quest

Operates as a no-code platform where projects can create customized engagement campaigns through quests. Projects can set specific tasks, determine reward structures, and utilize the Gas Station feature to cover users' gas fees. The platform offers various reward types including loyalty points, tokens, NFTs, and even Discord role integration, making it particularly effective for community building and user engagement.

### Layer3

Link: https://app.layer3.xyz/quests

Distinguishes itself with narrative-driven quests that combine multiple rewards into cohesive missions. Users progress through tasks to earn XP, tokens, and NFTs, with rewards distributed through their CUBE system which operates on 45-day collection periods. The platform includes unique features like daily streaks and level-gated exclusive quests, creating a more gamified experience.

### BitDegree

Link: https://www.bitdegree.org/crypto/questn-review

Takes an educational approach to Web3 quests, incorporating structured learning materials into its platform. Users navigate through tasks using a 5-heart system that allows for mistakes during the learning process. The platform rewards completion with NFT certificates and includes practical exercises like Q&As, quizzes, and hands-on blockchain interactions using testnets, making it particularly suitable for newcomers to web3.
