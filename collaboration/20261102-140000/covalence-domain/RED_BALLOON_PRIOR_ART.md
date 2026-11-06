# Red Balloon Prior Art: Recursive Incentives for Discovery

**Channel:** `djat-covalence-red-balloon-20261102`
**Pattern:** [`Pattern.Covalence.RecursiveIncentive`](../covalence-pathways/patterns/Pattern.Covalence.RecursiveIncentive.yaml)
**Template:** [`Covalence.Challenge.RedBalloonSeed@v1`](../covalence-pathways/pathways/Covalence.Challenge.RedBalloonSeed.v1.yaml)

This note collects what the primary sources say about the 2009 DARPA Network Challenge (the Red Balloon Challenge) and the mechanism design results that followed. Every figure below carries its source. Where two sources disagree, both are given. Anything not read in its primary form is listed at the end as unverified.

## 1. The challenge

| Fact | Source |
| --- | --- |
| Announced October 29, 2009, at the 40th Anniversary of the Internet event | Tang et al. (CACM 2011); Pickard et al. (2011) |
| December 5, 2009, 10:00 Eastern: ten numbered 8-foot red weather balloons moored at public sites across the continental US, each staffed by a DARPA agent issuing certificates | Tang et al. |
| Prize: $40,000 to the first team to report all ten locations | Tang et al. |
| More than 4,000 individuals from 39 countries registered; team estimates put total participation above 350,000 | Tang et al. |
| 922 sighting submissions to DARPA's site; 58 teams located at least two balloons; 53 team-leader interviews afterward | Tang et al. |
| 50 to 100 teams competed seriously | Pickard et al. |

### Results by strategy

- **MIT: all ten, in 8 hours 52 minutes 41 seconds.** It learned of the challenge a few days before and used recursive incentives: $2,000 to the finder, $1,000 to the finder's inviter, $500 to that inviter's inviter, $250 to the next, and the remainder to charity, from $4,000 allocated per balloon. The invitation tree reached 15 levels, about one in three tweets about the team came from outside the US, and the network grew past 5,000 people from 4 initial nodes (Tang et al.). Pickard et al. report almost 4,400 recruits in about 36 hours.
- **Georgia Tech Research Institute: nine, within nine hours.** It opened its site three weeks early, used mass media and search ranking, grew to about 1,400 people, pledged the prize to charity, and confirmed sightings by direct conversation with spotters or calls to nearby businesses (Tang et al.).
- **Two teams found eight; five found seven** (Tang et al.).
- **iSchools: six, tenth place.** A consortium of five universities used open-source search: a Twitter-capture system, a crawler over competitors' public pages, photo analysis, and dispatched observers. Geotagged tweets were the most reliable signal. One balloon (Scottsdale, Arizona) was located by triangulating a competitor's accidental leak across social sites (Tang et al.).
- **Direct reward deters spreading the word**, because each recruit becomes a competitor, and it excludes anyone who cannot personally see a balloon (Tang et al., explaining why MIT did not offer $4,000 per balloon to finders).

### False reports

- Tang et al.: MIT received more than 200 sighting submissions, of which 30 to 40 were accurate. It filtered them by submission patterns (true reports of one site varied in wording; fabricated ones were identical) and by comparing a submission's IP location with the reported site.
- Naroditskiy et al. (PLoS ONE 2012) count 124 false reports out of 186 for the MIT team.
- These counts differ, likely in what was counted. Both say most reports were false. Neither is used as a model parameter.

## 2. Analysis of the winning mechanism

**Pickard, Pan, Rahwan, Cebrian, Crane, Madan, and Pentland, "Time-Critical Social Mobilization."** Science 334(6055):509 to 512, 2011. Preprint [arXiv 1008.3172](https://arxiv.org/abs/1008.3172).

- **Model.** A diffusion-based task environment: agents, a social network, a set of tasks, the agents able to complete each task, and a budget. Agents are not aware of the tasks a priori and must be informed. A mechanism is feasible when the cost of recruiting plus all payouts stays within the budget.
- **Rule.** In a finder's chain S, the node at depth k is paid v/2^(|S|-k+1). The total is below v, so the rule is never in deficit.
- **Incentives.** A node gains nothing by bypassing its recruiter, because payment comes down the chain rather than from the finder. Recruiting all of one's friends is a Nash equilibrium provided no agent controls half the population.
- **False names.** The rule is not resistant to false-name attacks: inserting m fake identities above oneself yields the sum over l from 0 to m of v/2^(l+1) rather than v/2. No successful attack appeared in the data.
- **Data.** 845 recruitment trees; the largest had 602 nodes and the deepest 14 levels. 56% attrition. Average branching factor 0.93 (0.80 counting single-node trees). Tree sizes were heavy-tailed.

## 3. Sybil-proof propagation

**Babaioff, Dobzinski, Oren, and Zohar, "On Bitcoin and Red Balloons."** ACM EC 2012. [arXiv 1111.2626](https://arxiv.org/abs/1111.2626).

- Setting: information propagates through a network (transactions to Bitcoin miners, or a balloon report to a team). Each node may propagate, withhold, or duplicate itself into Sybils before propagating.
- Almost-uniform schemes with parameters H and β pay every non-finder link the same β unit and the finder the remainder, for chains up to length H. A chain's total does not depend on its length, so duplicating oneself moves no money to oneself. On d-ary trees these schemes are Sybil-proof under iterated elimination of dominated strategies. A Hybrid scheme keeps the overhead low.
- Limit: for H of 3 or more, no Sybil-proof scheme makes both propagation and no duplication dominant strategies for every node at depth 3 or less. Sybil resistance therefore holds only under restrictive assumptions, and no payout rule is Sybil-proof in every setting.
- Related work the paper discusses: Emek, Karidi, Tennenholtz, and Zohar on multi-level marketing mechanisms (EC 2011); Drucker and Fleischer on Sybil-proof referral (2012); Douceur and Moscibroda on lottery trees (2007). These are listed as leads and not summarized here, because they were not read in primary form.

## 4. Verification

**Naroditskiy, Rahwan, Cebrian, and Jennings, "Verification in Referral-Based Crowdsourcing."** PLoS ONE 7(10):e45924, October 10, 2012. [doi:10.1371/journal.pone.0045924](https://doi.org/10.1371/journal.pone.0045924).

- Each parent can verify a child's report at a cost and is penalized if a false report it passed reaches the root.
- The compensation rule that minimizes the cost of getting reports verified is the half split, the rule MIT used.
- Practical reading: verification belongs at the first hop, where the parent knows the child.

## 5. Follow-ups

- DARPA's Tag Challenge (March 31, 2012) asked teams to find five people in five cities within 12 hours (Wikipedia, "DARPA Network Challenge" and its references; not read in primary form).

## 6. What the template takes

1. Pin the targets (sealed), the budget per target, the payout rule, the verification rule, the Sybil policy, the time limit, and the metrics before the first invitation.
2. Pay only on a verified find, never for joining or recruiting alone.
3. Name the Sybil policy, and say what it does not cover: collapsing links by controller works only for identities the commons can link; a chain-length-independent rule (almost-uniform) works without linking but caps chain length at H.
4. Verify at the first hop.
5. Report every result against open search, which pays nobody, and against a direct reward of the same budget.

## 7. Instance

`djat_x_convergence`, snapshot `collaboration/20261102-120000`: Pathway `Convergence.Discovery.SeedRound@v1` and the synthetic discovery round in `use-cases/nexus-discovery-round/`. That repository pins this note, the pattern, and the template by sha256. Its simulation runs all six rules (direct reward, recursive halving, no-pay mass media, open search, almost-uniform, and verification split) on the same synthetic worlds with assumed behavioral rates. Its results are a model, not a forecast.

## Unverified

- Rutherford, Cebrian, Dsouza, Moro, Pentland, and Rahwan, "Limits of social mobilization," PNAS 2013. Not read in primary form; do not cite until it is.
- The iNeighbors team's count (reported as five on Wikipedia); not confirmed against a primary source.
