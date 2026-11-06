---
name: "Selective Disclosure"
categories:
  - "Data"
source_url: "https://mechanism.institute/library/selective-disclosure/"
captured_at: "2026-07-17"
---

# Selective Disclosure

> Enables verification or computation of private data while revealing only specific information to authorized parties.

Selective disclosure enables a party to prove statements about private data without revealing the data itself. The mechanism uses cryptographic techniques to transform sensitive information into a format where specific properties can be verified or computations performed, while keeping the underlying data confidential. This creates a way to share only the minimum necessary information with specific parties while maintaining verifiability of claims. The process typically involves three steps: (1) encoding the private data, (2) generating proofs or computations about that data, and (3) verifying those proofs or results.

The evolution of selective disclosure in cryptography began with blind signatures (Chaum, 1982), followed by zero-knowledge proofs (ZKPs) (Goldwasser, Micali, Rackoff, 1985), which enabled proving knowledge of secrets without revealing them. In the 1990s, commitment schemes provided a way to bind to a value while deferring disclosure, and digital credential systems (Chaum, Brands, Camenisch, Lysyanskaya) introduced attribute-based selective disclosure. Later, secure multi-party computation (MPC) and fully homomorphic encryption (FHE) (Gentry, 2009) advanced the ability to compute on encrypted data. These innovations collectively shaped modern privacy-preserving identity systems, confidential transactions, and decentralized authentication methods. Onchain selective disclosure gained prominence with Monero's ring signatures in 2014 and zk-SNARKs by Zcash in 2016. Since 2023, there has been a rapid acceleration in widely available cryptographic libraries and infrastructure for selective disclosure such as Zama for onchain FHE, Semaphore by Privacy Scaling Explorations for ZKPs, Provable Object Datatype (POD) by ZuPass and 0xParc, Aztec and DarkFi for private smart contracts, and trusted execution environments (TEEs).

**Advantages**

- Verifiable Claims: Provides cryptographic guarantees about hidden data, rather than requiring trust in the disclosing party.
- Granular Privacy: Enables revealing specific data properties (e.g., age > 18).
- Regulatory Compliance: Facilitates adherence to data protection regulations while maintaining necessary information sharing.

**Limitations & Risks**

- Size Overhead: Privacy-preserving proofs are typically much larger than the original data they protect.
- Technique-Specific Constraints: Each approach has unique limitations (e.g., ring signatures scale poorly with group size, TEEs require specialized hardware).
- Trust Assumptions: Some approaches require trusted setup or specific security assumptions.

**Design Considerations**
Choose appropriate privacy mechanism based on specific requirements for computation, verification, and trust model:

- Zero-Knowledge Proofs: Allows one party (prover) to prove to another party (verifier) that a statement is true without revealing any information beyond the validity of the statement itself.
  - High privacy with no interaction needed for verification, but proof generation is computationally expensive.
- Secure Multi-Party Computation: Enables multiple parties to jointly compute a function over their inputs while keeping those inputs private, ensuring no party learns anything beyond the computed output.
  - Strong privacy without a trusted third party, but high communication overhead and coordination complexity.
- Homomorphic Encryption: Allows computations to be performed directly on encrypted data, producing an encrypted result that, when decrypted, matches the result of the same operations performed on the plaintext.
  - Enables computation on encrypted data, but suffers from extreme performance overhead and large ciphertext expansion.
- Ring Signatures: A type of digital signature that lets a user sign a message on behalf of a group while providing anonymity among possible signers, making it impossible to determine which group member created the signature.
  - Provides strong anonymity, but verification scales poorly with group size due to large signature sizes.
- Trusted Execution Environments: Isolated processing environments with hardware-level isolation and protection, providing a secure area of a central processor for executing code with guarantees of confidentiality and integrity.
  - High-performance execution with strong isolation requires trusting hardware vendors and is vulnerable to side-channel attacks.
- Commitment Schemes: Allow a party to commit to a chosen value while keeping it hidden from others, with the ability to reveal the committed value later in a way that proves the value wasn’t changed.
  - Efficient and straightforward for proving data integrity, but offers only basic privacy guarantees and limited functionality.

## Resources

- [Blind Signatures for Untraceable Payments (David Chaum, 1982)](https://link.springer.com/chapter/10.1007/978-1-4757-0602-4_18?utm)
- [On Defining Proofs of Knowledge (Mihir Bellare & Oded Goldreich, 1992)](https://cseweb.ucsd.edu/~mihir/papers/pok.pdf)
- [Digital Credential System (Stefan Brands, 2000)](https://www.amazon.com/Rethinking-Public-Infrastructures-Digital-Certificates/dp/0262024918)
- [A Fully Homomorphic Encryption Scheme (Craig Gentr, 2009)](https://crypto.stanford.edu/craig/craig-thesis.pdf)
- [Commit/Reveal strategies in cryptography explained (Thinklair)](https://www.youtube.com/watch?v=EheJz5fUD2E)
- [Zero-Knowledge Proofs (Ethereum)](https://ethereum.org/en/zero-knowledge-proofs/)
- [How Can Fully Homomorphic Encryption (FHE) Work With DeFi? (Rishabh Gupta)](https://www.the-edge.xyz/p/how-can-fully-homomorphic-encryption-fhe-work-with-defi)
- [Digital Encryption As Privacy (Eric Alston and Sofia Cossar)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4847953)
- [Programmable Cryptography - Part 1 (0xparc)](https://0xparc.org/blog/programmable-cryptography-1)

## Examples

### Monero

Link: https://www.getmonero.org/

Launched in 2014, the protocol employs ring signatures that obscure transaction origins by combining the sender's signature with other potential signers, making it statistically impossible to determine the true source. The system uses stealth addresses to generate unique one-time addresses for each transaction, preventing address clustering and transaction linking. Additionally, Ring Confidential Transactions (RingCT) hide transaction amounts while allowing selective disclosure through view keys that can be shared with specific parties for compliance or auditing purposes.

### Zcash

Link: https://z.cash/

Launched in 2016, the protocol offers both transparent and shielded addresses, with the latter enabling users to selectively disclose transaction details through "viewing keys" for compliance or audit purposes. This selective transparency is achieved through zk-SNARKs (Zero-Knowledge Succinct Non-Interactive Arguments of Knowledge), which allow transaction verification without revealing the underlying data.

### DarkFi

Link: https://dark.fi/

Launched in 2023, represents a multi-layered privacy architecture. The protocol combines zero-knowledge proofs at the application layer with network-level privacy through Tor integration, enabling fully anonymous smart contracts and transactions. Its architecture includes a specialized zkVM (Zero-Knowledge Virtual Machine) and a WASM runtime that allows developers to build privacy-preserving applications using a simplified ZK assembly language. The platform implements several advanced selective disclosure techniques, including partial homomorphic encryption for anonymous swaps, Shamir secret sharing for spam protection through rate limit nullifiers, and anonymous inclusion proofs for transaction validation. This comprehensive approach ensures that both transaction details and network-level metadata remain private, while still maintaining verifiability through zero-knowledge proof.
