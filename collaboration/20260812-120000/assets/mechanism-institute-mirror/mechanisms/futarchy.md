---
name: "Futarchy"
categories:
  - "Governance"
source_url: "https://mechanism.institute/library/futarchy/"
captured_at: "2026-07-17"
---

# Futarchy

> Combines voting with prediction markets to decide which policies will best achieve success metrics.

Futarchy combines democratic value-setting with market-based decision-making. Participants vote on key metrics to define success, such as GDP growth or healthcare improvements. Prediction markets are then created for different policy proposals; each focused on achieving these established metrics. Participants in these markets buy and sell shares based on their predictions of the success of each policy. The price of each policy's shares reflects the collective belief in its effectiveness. The policy with the highest market price is then implemented, as it is predicted to achieve the best outcome according to the selected metrics.

Economist Robin Hanson proposed the concept of futarchy in 2000 in the context of representative democracies, where elected officials manage the implementation of policies and measure success metrics. In 2014, Vitalik Buterin extended Hanson’s conceptualization to a decentralized context where smart contracts would automatically enforce the link between prediction market outcomes and policy execution.

**Advantages**

- Wisdom of Crowds: Leverages collective intelligence and market efficiency for more informed policy decisions.
- Improved Decision-Making: Can enhance the speed of complex decisions and rewards accurate predictions and expertise, potentially leading to better decision-making.
- Nuanced Preference Expression: Allows for more detailed expression of preferences and beliefs compared to simple voting systems.

**Limitations & Risks**

- Oversimplification: Relying on a single metric to guide policy decisions can oversimplify the multifaceted nature of human values and the complex impacts of different policies.
- Short-term Bias: Prediction markets might favor short-term outcomes over long-term benefits that are harder to quantify or predict.
- Questionable Market Efficiency: Potentially requires the organization to seed liquidity for each decision it needs to make, which could prove expensive for the long tail of decisions.
- Market Manipulation: Lack of liquidity in the prediction market for each decision could make it subject to manipulation by well-capitalized actors.

**Design Considerations**

- Value Metrics: Select success metrics that will guide decision-making, whether single or multiple metrics, and how they will be measured and verified.
- Market Structure: In conditional-on-pass, traders speculate on the outcome assuming the policy is implemented. In a conditional-on-fail structure, traders bet on what happens if the policy is not implemented, helping compare the alternative scenario.
- Trading Parameters: Design conditional token systems, trading period durations, and price differential thresholds for determining proposal outcomes.
- Liquidity Provision: Develop strategies to ensure sufficient liquidity in the prediction markets. This might include incentivizing market makers or providing initial liquidity to jumpstart the markets.

## Resources

- [Futarchy: Vote Values, But Bet Beliefs (Robin Hanson)](https://mason.gmu.edu/~rhanson/futarchy.html)
- [An Introduction to Futarchy (Vitalik Buterin)](https://blog.ethereum.org/2014/08/21/introduction-futarchy)
- [Futarchy and Governance: Prediction Markets Meet DAOs on Solana (Helius)](https://www.helius.dev/blog/futarchy-and-governance-prediction-markets-meet-daos-on-solana)

## Examples

### MetaDAO

Link: https://docs.metadao.fi/

Platform for futarchy-based DAOs that uses prediction markets to evaluate proposals based on their expected impact on token value. It consists of three parts: (1) a conditional vault managing speculative tokens with reversible trades, (2) an Automated Market Maker with TWAP oracle for manipulation resistance, and (3) an autocrat program that coordinates the entire proposal process based on market signals.

### Futarchy.fi

Link: https://futarchy.fi/

Decentralized governance platform that implements automated decision-making through dual prediction markets to evaluate proposal outcomes based on token value. It consists of three parts: (1) a dual market system that simultaneously tracks conditional token prices for proposal passage and failure, (2) an order book trading mechanism that allows direct buying and selling of outcome shares, and (3) an execution protocol that automatically implements proposals based on the price spread between conditional markets.
