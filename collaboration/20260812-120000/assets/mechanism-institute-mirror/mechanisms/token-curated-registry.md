---
name: "Token Curated Registry"
categories:
  - "Data"
source_url: "https://mechanism.institute/library/token-curated-registry/"
captured_at: "2026-07-17"
---

# Token Curated Registry

> List of entries maintained by economically incentivized token holders.

Token Curated Registries (TCRs) operate as decentralized listing systems where quality is maintained through economic incentives. TCRs work through three main participant groups: candidates who want to be listed submit applications with token deposits, curators who own governance tokens vote on submissions and can challenge existing entries, and consumers who use the final registry. When candidates apply, they stake tokens that are returned if accepted but redistributed if rejected. Curators can challenge any entry by matching the candidate's deposit, triggering a token-weighted voting period. The winning side (applicant or challenger) receives their deposit back, while the losing side's tokens are typically distributed among winning voters. This economic model incentivizes curators to maintain high standards since their tokens derive value from the registry's usefulness and reputation.

Mike Goldin introduced TCRs in 2017 while working at Consensys. The concept gained traction in 2018 with implementations like AdChain's advertising publisher registry, FOAM's location data system, and Kleros's identity verification system. Over time, several variations have been proposed, including ordered TCRs (which allow entries to be ranked rather than included or excluded), graded TCRs (which enable rating across multiple criteria), and layered TCRs (hierarchical curation systems).

**Advantages**

- Self-Sustaining: Creates natural motivation for ongoing maintenance. Curators are rewarded for active participation and quality decisions, while candidates are incentivized only to submit entries that meet quality standards.
- Scalability: Unlike traditional centralized lists that bottleneck with a single authority, TCRs can theoretically scale as the curation work is distributed across many token holders.

**Limitations & Risks**

- Collusion: Curators may still collude between themselves or with candidates or act based on speculation rather than based on the established quality requirements.
- Participation Costs: Curators face a significant mental and time burden. They must constantly evaluate new submissions, monitor existing entries, and participate in challenges to maintain their stake in the system.
- Cold Start Challenges: New TCRs struggle to bootstrap initial participation. The token value depends on the registry utility, which depends on the quality entries and active curators.

**Design Considerations**

- Token Distribution Strategy: The initial token distribution is crucial for establishing a competent curator base. To bootstrap quality curation, consider allocating tokens to domain experts or respected entities in the relevant field.
- Entry Standards: Develop clear, objective criteria for submissions. The standards should be specific enough to guide curator voting but flexible enough to accommodate edge cases and the evolution of the registry's purpose.
- Economic Parameters: Carefully calibrate key variables like minimum stake amounts, voting periods, and reward distributions. Stakes should be high enough to prevent spam, but not so high that they deter legitimate entries. Rewards must adequately compensate curators for their time and expertise.
- Challenge Mechanics: Design voting periods and challenge thresholds to enable effective quality control without excessive friction. Consider integrating commit-reveal voting to prevent herd behavior; Schelling games to incentivize voters; graduated challenge stakes based on entry age or status; and appeal mechanisms for disputed decisions.

## Resources

- [Token-Curated Registries 1.0 (Mike Goldin)](https://medium.com/@ilovebagels/token-curated-registries-1-0-61a232f8dac7)
- [Token Curated Registries The New Search? (sherminvo)](https://github.com/sherminvo/TokenEconomyBook/wiki/Token-Curated-Registries---The-New-Search%3F)
- [The Token Curated Registry Reading List (Token Curated Registry)](https://medium.com/@tokencuratedregistry/the-token-curated-registry-whitepaper-bd2fb29299d6)

## Examples

### AdChain

Link: https://www.bitdegree.org/crypto-tracker/top-ethereum-dapps/the-adchain-publisher-registry

Implemented a TCR system that created a trusted whitelist of web domains for digital advertising. Publishers had to stake 1500 adTokens to apply, followed by a 7-day waiting period during which token holders could challenge the application by matching the deposit. Challenges triggered a voting period where adToken holders determined the outcome, with winning challengers receiving the applicant's deposit and a 50 adToken bonus.

### FOAM

Link: https://foam.space/

Implemented TCR as a decentralized mapping system where Points of Interest (POIs) are validated through a crypto-economic model. The system operates with three key actors: Candidates who submit POIs with FOAM token deposits, Cartographers (token holders) who vote on submissions, and Consumers who use the registry. When a POI is submitted, it enters a challenge period where token holders can dispute it by matching the deposit, triggering a community vote. Successful listings remain on the map with staked tokens, while failed submissions result in token redistribution to successful challengers and voters. The system includes flexible parameters such as minimum deposits, voting periods, and reward distributions, with the unique feature of allowing partial stake withdrawal after successful listing and market-driven deposit amounts.

### Proof of Humanity Registry

Link: https://proofofhumanity.id/?ref=blog.kleros.io

TCR of unique and singular humans that operates on the Ethereum network. Before the 2022 fork of the project, users seeking inclusion in the registry would submit a video of themselves stating a specific phrase and providing their Ethereum address. The submission process required a token deposit and vouching from existing registry members. After submission, a challenge period allowed members to dispute entries by matching the submitter’s deposit. Disputes were sent to Kleros’ Humanity Court for arbitration, where jurors reviewed the evidence and voted on the outcome. If the jury ruled in favor of the challenger, the submission would be marked as “Removed,” and the challenger would receive the submitter’s deposit. If approved, the profile as added to the registry, the deposit was returned to the submitter, and the Ethereum address specified in the submission began accruing a UBI token, distributed in the fashion of a Universal Basic Income.
