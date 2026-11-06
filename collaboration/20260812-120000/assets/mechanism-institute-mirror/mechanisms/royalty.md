---
name: "Royalty"
categories:
  - "Value Capture"
source_url: "https://mechanism.institute/library/royalty/"
captured_at: "2026-07-17"
---

# Royalty

> Automatically distributes a portion of each sale to original creators and rights holders following predefined revenue-sharing rules.

Royalty mechanisms enable creators to capture value from secondary market transactions by automatically taking a percentage of each sale price and distributing it to designated beneficiaries. This process involves establishing ownership rights, calculating shares, and executing payments whenever a qualifying transaction occurs. Royalties can support both simple percentage-based splits and complex hierarchical structures where multiple parties receive different proportions based on their contribution or rights level.

Onchain royalties gained prominence with the rise of NFTs. In 2021, EIP-2981 introduced a standardized way to signal royalty information for NFTs on Ethereum. By late 2022, NFT marketplaces like OpenSea and Magic Eden began making royalties optional, revealing a fundamental challenge: without protocol-level enforcement, royalty payments relied entirely on marketplace cooperation. This sparked intense debate about creator compensation models and led to various technical proposals for stronger royalty enforcement, including both onchain and off-chain solutions. Some projects experimented with enforcing royalties through transfer restrictions or allowlist mechanisms, while others explored alternative compensation models entirely.

**Advantages**

- Direct Value Flow: Captures value at the point of exchange, ensuring immediate compensation aligned with market demand.
- Value-Based Pricing: Compensation automatically scales with the market value of the work rather than being fixed upfront.
- Incentive Alignment: Creates incentive alignment between creators and collectors since both benefit from increasing work value.

**Limitations & Risks**

- Circumvention: Parties may conduct transactions outside the royalty-enabled system to avoid payments.
- Value Timing: Only captures value during transfer events, missing potential ongoing usage or utility value.
- Value Attribution: Difficulty in fairly distributing royalties when works build upon or incorporate other works.

**Design Considerations**

- Rate Structure: Optimize royalty percentages to balance creator earnings with market competitiveness. Mechanisms include tiered royalties, where long-term holders or collectors with multiple assets pay lower fees.
- Distribution Logic: Define how royalties are split among multiple beneficiaries, ensuring fair compensation across contributors. Consider fractional splits, where multiple creators receive proportional payouts, and cascading royalties, where funds trickle down to prior contributors or derivative creators.
- Payment Triggers: Determine which types of transactions should incur royalties and how to handle edge cases.

## Resources

- [What Are Royalties? Understanding What They Are and How They Work (Public.com)](https://public.com/learn/what-are-royalties)
- [How NFT Royalties Work – and Sometimes Don’t (CCI)](https://cryptoforinnovation.org/how-nft-royalties-work-and-sometimes-dont/)
- [NFT royalties: The story so far (MK Manoylov)](https://www.theblock.co/post/185497/nft-royalties-the-story-so-far)
- [ERC-2981: NFT Royalty Standard (Zach Burks, James Morgan, Blaine Malone and James Seibel)](https://eips.ethereum.org/EIPS/eip-2981)
- [ERC-4910: Royalty Bearing NFTs (Andreas Freund)](https://eips.ethereum.org/EIPS/eip-4910)

## Examples

### OpenSea

Link: https://opensea.io/

Initially supported creator royalties of up to 10% on all secondary sales. In late 2022, amid market competition and the rise of zero-royalty marketplaces, OpenSea introduced the Operator Filter Registry - a tool for creators to block their NFTs from being listed on marketplaces that don't honor royalties. By August 2023, they shifted to an optional model where buyers can choose whether to pay creator royalties.

### SuperRare

Link: https://help.superrare.com/en/articles/5482222-how-royalties-work-on-superrare

Implements one of the most comprehensive and strictly enforced royalty systems in the NFT space. The platform maintains mandatory 10% royalties on all secondary sales, which cannot be circumvented as trading is restricted to their proprietary marketplace smart contracts. This is complemented by their primary sales structure, where artists receive 85% of initial sales. The platform's focus on high-end, curated 1/1 artworks has helped justify and maintain these fixed royalty rates, as the higher average sale prices make the royalty percentages more palatable to collectors.
