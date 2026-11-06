---
name: "Mutual Credit"
categories:
  - "Exchange"
source_url: "https://mechanism.institute/library/mutual-credit/"
captured_at: "2026-07-17"
---

# Mutual Credit

> Credit lines where participants can be both creditors and debtors based on trust relationships within the network.

Mutual credit operates as a reciprocal accounting system in which participants extend credit to each other through bilateral IOUs or agreements. When a transaction occurs, the buyer's account is decremented (moves toward the negative) while the seller's account is incremented (moves toward the positive) by the same amount, maintaining a zero-sum system. Unlike traditional money systems that require a money supply, mutual credit creates units of value at the moment of exchange and removes them upon repayment or reverse transaction. The system typically incorporates credit limits—caps on how negative a balance can become—to mitigate default risk, with these limits often determined by factors including participant reputation, transaction history, and community vouching. Governance structures establish membership criteria and limit adjustments, while advanced implementations may include collateralization requirements for higher limits, demurrage (holding fees) to encourage circulation, or reputation systems that reward reliable repayment patterns.

The concept emerged from Pierre-Joseph Proudhon's mutual banking proposals in the 1840s as an alternative to interest-bearing debt and centralized money creation. Proudhon argued that direct credit between producers based on their capacity to create value was more efficient than bank-intermediated credit requiring collateral. The 20th century saw many implementations of mutual credit, such as the WIR Bank founded in Switzerland in 1934 and the Local Exchange Trading System (LETS) developed by Michael Linton in 1983. The concept of mutual credit entered web3 discourse around 2018-2019, with early theoretical work by Tom Greco, Matthew Slater, and Tim Jenkin on “Credit Commons” influencing projects like Trustlines Network and Holochain's mutual credit implementations. Projects like Circles introduced innovations like trust-weighted credit limits and algorithmic reputation scoring.

**Advantages**

- Permissionless Credit Creation: Enables exchange without requiring pre-existing money or collateral, unlike traditional lending or tokenized systems.
- Natural Credit Limits: Network topology and trust relationships create organic constraints on credit creation, preventing system-wide instability.
- Efficient Capital Use: Multilateral clearing reduces the total credit needed compared to bilateral settlement systems.

**Limitations & Risks**

- Default Risk: Participants who accumulate large negative balances and then exit the system can effectively extract value at the community's expense.
- Scale Limitations: Trust requirements and governance complexity increase with network size, potentially limiting growth beyond communities with strong social connections.
- Value Reference Challenges: Without an external price anchor, establishing consistent valuation across diverse goods and services can prove difficult.
- Cold Start Challenge: New users start with zero trust connections and limited ability to transact until they build relationships.

**Design Considerations**

- Credit Limits: Establish transparent mechanisms for setting and adjusting individual credit limits based on reputation, history, collateral, or other trust metrics.
- Network Boundaries: Define membership criteria and onboarding processes that balance growth with trust preservation. Options include open networks (anyone can join with initial low limits), curated membership (requiring invitations or vouching from existing members), and tiered access (progressive limit increases based on successful repayments).
- Balance Incentives: Encourage participants to maintain near-zero balances to ensure system stability and fairness. Strategies include demurrage fees (small negative interest on positive balances to prevent hoarding), repayment rewards (bonus credit or reputation boosts for users who settle debts quickly), and reciprocity rules (limiting new borrowing for users with consistently high negative balances).
- Exchange Rate Policies: Determine whether to anchor internal accounting units to external currencies or allow purely relative value determination among participants.

## Resources

- [Mutual Credit (Wikipedia)](https://en.wikipedia.org/wiki/Mutual_credit)
- [Mutual Credit (P2P Foundation)](https://wiki.p2pfoundation.net/Mutual_Credit)
- [Why the future of money is mutual credit (and not Bitcoin): Interview with Thomas H Greco Jr. (Lowimpact.org)](https://www.lowimpact.org/posts/future-of-money-thomas-greco/)

## Examples

### Trustlines Network

Link: https://trustlines.app/

Developed a mutual credit system on Ethereum, leveraging the Currency Network Token Factory contract to manage multiple currency networks. Users’ credit relationships were represented as bilateral credit lines recorded in smart contracts. The system incorporated a comprehensive fee structure, including capacity fees for intermediary nodes, relay fees, imbalance fees, and Ethereum transaction fees, all seamlessly managed via smart contracts. The system applied the Six-degree Theorem to ensure scalability, demonstrating that users only need a few direct connections to access the broader network. The technical architecture enabled “multi-hop” transactions by identifying paths through trusted connections, with automatic fee calculations and settlements executed directly on Ethereum.

### Honour

Link: https://honour.community/

Uses non-transferable HON tokens to represent reputation and mutual credit among users, redefining money as a measure of obligation rather than wealth. HON tokens are created when one user accepts another’s proposal and are non-transferable, making them individual liabilities rather than assets. The amount of HON held by a user reflects their reputation and level of obligation within the system. Transactions are consensual and designed to foster social bonds, with money created as needed and forgiven when no longer required. Users can forgive HON equal to the amount they hold, enabling a self-regulating mutual credit system. By blending non-transferable tokens with mutual credit principles, Honour challenges traditional money concepts, emphasizing community engagement, mutual obligations, and trust-driven, dynamic money creation based on social needs rather than market forces.
