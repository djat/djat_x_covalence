---
name: "Decentralized Identifier"
categories:
  - "Data"
source_url: "https://mechanism.institute/library/decentralized-identifier/"
captured_at: "2026-07-17"
---

# Decentralized Identifier

> Globally unique, persistent, and cryptographically verifiable identifier that enables individuals to control their own identity data.

Decentralized Identifiers (DIDs) function as unique references that map to documents containing verification methods, service endpoints, and authentication protocols. The core mechanism involves three key components: the identifier itself, a resolution system that locates the corresponding DID document, and a verification system that proves control. When an entity wants to prove their identity, they use their private keys to sign a challenge, which can be verified using the public information in their DID document. This creates a chain of trust without requiring a central authority to validate the identity.

Around the 2000s, discussions on decentralized identity and user-controlled credentials emerged in cryptography and identity management circles. Research on digital credentials, particularly in public key infrastructure (PKI) and X.509 certificates, played a key role in shaping VCs. In 2005, Kaliya Young, Phil Windley, and Doc Searls co-founded the Internet Identity Workshop (IIW), which influenced widely adopted identity standards. In 2016, Christopher Allen published *The Path to Self-Sovereign Identity*, which helped popularize DIDs as a component of Self-Sovereign Identity (SSI). By 2019, the W3C introduced standards for DIDs and verifiable credentials (VCs), providing a formal foundation for self-sovereign identity systems. While DIDs do not require blockchain, it provides a tamper-resistant record for anchoring DIDs, enabling decentralized key management and revocation registries.

**Advantages**

- User Control: Users maintain complete ownership and control over their identifiers and associated data regardless of the status of any external organization.
- Interoperability: Standardized format allows DIDs to work across different platforms and networks while maintaining consistent identity verification.
- Privacy-Preserving: Enables selective disclosure of identity information and minimizes data correlation across different services.

**Limitations & Risks**

- Key Management: Loss of private keys can result in permanent loss of control over the identifier and associated credentials.
- Bootstrapping Trust: Establishing initial trust in DIDs without traditional centralized authorities requires new trust frameworks and onboarding processes.
- Privacy Leakage: Improper implementation or usage patterns can still lead to correlation across services despite privacy-preserving capabilities.

**Design Considerations**
While the W3C DID standard defines the structure and resolution of DIDs, several key aspects of implementation remain open to design choices:

- Key Management: Define secure mechanisms for key generation, storage, rotation, and recovery for DID controllers. Consider hierarchical deterministic key derivation for managing multiple DIDs and threshold cryptography for multi-signature control to prevent key compromise.
- Resolution and Discovery: Establish reliable methods for resolving DIDs to DID documents across different DID methods and ledger systems. This includes defining caching mechanisms, resolution fallback strategies, and interoperability between onchain and offchain registries.
- Verification Methods and Signature Schemes: Choose cryptographic primitives for DID authentication, such as elliptic curve signatures (e.g., secp256k1, Ed25519), post-quantum cryptography, or multi-signature verification.
- Revocation and Key Rotation: Design robust revocation and key rotation strategies that do not compromise security or availability. This includes implementing cryptographic accumulators, status lists, or offchain attestations to update verification methods without disrupting existing credentials.
- Interoperability: Ensure DIDs remain usable across different ecosystems by defining cross-ledger compatibility, DID method standardization, and common transport protocols for DID documents.
- Correlation Resistance: Prevent unwanted identity linkage by using pairwise DIDs, rotating identifiers, and employing blinded signatures or zero-knowledge proofs (ZKPs). These mechanisms ensure that DID usage does not create unintended tracking vectors.

## Resources

- [Decentralized identifier (Wikipedia)](https://en.wikipedia.org/wiki/Decentralized_identifier)
- [Decentralized Identifiers (DIDs) v1.0 (W3C)](https://www.w3.org/TR/did-1.0/)
- [A Comprehensive Guide to Self Sovereign Identity (Heather Vescent & Kaliya Young)](https://www.amazon.com/Comprehensive-Guide-Self-Sovereign-Identity-ebook/dp/B07Q3TXLDP)
- [The Path to Self-Sovereign Identity (Christopher Allen)](https://www.lifewithalacrity.com/article/the-path-to-self-soverereign-identity/)

## Examples

### Ceramic

Link: https://ceramic.network/

Implements Decentralized Identifiers (DIDs) as the foundation for decentralized data streams, enabling users to create, own, and manage their data through DID-linked data stores. The network supports multiple DID methods, including **did:pkh**, which generates persistent identifiers from wallet addresses’ public key hashes, facilitating seamless integration with various blockchain networks while maintaining consistent identity management across different applications.

### ENS

Link: https://ens.domains/

Uses DIDs to create persistent identifiers for Ethereum addresses, enabling human-readable names that can resolve to various resources including cryptocurrency addresses, content hashes, and other metadata. The system allows users to establish verifiable connections between their blockchain addresses and other identity credentials.
