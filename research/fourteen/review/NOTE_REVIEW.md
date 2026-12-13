# Review of the fourteen-chore synthesis

12 December 2026 · Built-in Codex session sixstruct

**Verdict.** The [integrated manuscript](../manuscript.tex), SHA-256 `de372ed6cf19a48f9cbf0ec63fd6e0a8c1a0684edbd6ce9d2d8c5b18b426983b`, passes this reading. I found no material gap in the stated six-agent common-positive-pair theorem through fourteen occurrences after deferral. The hand proof still relies on earlier computer-assisted results, as disclosed.

**Scope.** I checked the synthesis and the changes from the component arguments, taking the earlier results as inputs. I contributed the upper-obstruction, nine-projection and one-outsider arguments, reviewed the local lemmas and contributed to earlier six-agent work. My reading of those contributions is a self-check. Separate readings are recorded in [UPPER_REVIEW.md](UPPER_REVIEW.md) and [HAND_REVIEW.md](HAND_REVIEW.md). This review involved no new search, external literature check or external referee.

## Reductions and matching

The [four-row reductions](../../six_agents/close/RESULT.md) never increase the reduced inventory. Uniformly high rounds lift even if the old pile was empty, since a new deletion then leaves no old cost. The [matching](../../repair/manuscript.tex) and [singleton](../../sevenplus/manuscript.tex) results give exactly the strict surplus used here. The [thirteen-item input](../../thirteen/PROOF.md) leaves fourteen items, at least nine nonempty. With an optional slot present, every occurrence high throughout the designated pair is accessible, as is every occurrence cheap to a represented agent. The upper test covers exactly the possible missing items. Discarding high optional assignments preserves the [held-item hypothesis](../../sevenplus/HOLD.md).

## Local construction and six rows

The merger of the [local](../local/RESULT.md) and [nine-nonempty-item](../tiny/RESULT.md) arguments preserves the stock counts. For six rows the released configuration already has fourteen items. A first cheap occurrence in a unique maximal row needs at most three additional witnesses by mask size. In the small-row case at most four rivals exclude one completion each among five. With a repeated large row and an outside item only small rows can obstruct its completion. If the repeated row covers all nine items, each other row sees at most four labels and one extra copy. Hence at least 44 triples are acceptable, exceeding the circular-order bound of 28. The four remaining piles use three nonempty and five empty occurrences. For smaller populations the exceptional two-copy case at two rows explicitly keeps the outside triple. The external comparisons hold in both stock configurations.

## Upper obstruction

The [maximal-set argument](../upper/RESULT.md) uses disjoint internal occurrences for the doubled matchings on the minimal maximizer and its complement in the maximal one. The projection preserves all outside cheap rows. Its capacity bound suffices for every outside pair even on mixed test sets. When the maximal set is the whole population, a singleton minimal maximizer has exactly four private occurrences. Its weak projection bound still gives doubled Hall by taking complements among ten items. Under the high-degree assumption each pair failure must include both agents, so the union argument forcing a cover by disjoint pairs applies.

For the [nine-item projection](../upper/NINE.md), proper-set bounds allow any short owner. In the high-degree argument the witnesses are needed only for pairs of degree at least three. In the all-three case a third witness for disjoint private owners' secondary pairs must have no private occurrence. The incidence arguments for three, four and five private items retain their hypotheses. With three, the short owner's private occurrence is forced and her two remaining cheap occurrences go to distinct rivals.

## Failed mandatory demands

The [contraction](../low/RESULT.md) minimizes independently over disjoint block neighborhoods. Every failed outside pair has a common witness. Empty outside population, small total contracted surplus, [one outsider](../upper/ONE.md) and larger contracted surplus exhaust the cases. The [separated construction](../low/SEPARATED.md) satisfies the single-color cuts and every larger cut has capacity ten. At neighborhood size eight the singleton takes a private item and a uniformly high item. This leaves the exact released five-row stock, and only one remaining occurrence cheap to the singleton.

The [contracted-group argument](../local/CONTRACT.md) survives omitting the group-size ordering. For positive excess the forbidden-edge bounds are 13, 12, 12 for zero touched agents and 18, 20 for one. With two touched agents the bounds are 18, 13 or 17, the last using the prescribed shared-column reservation rule. They suffice for the disjoint edges, including after the first edge at excess three. For each chosen group of size $b$, its remaining expanded neighborhood has size at most $b+c\le7-D$. Thus at least $D-1-z\ge2$ of the remaining $6-z$ items lie outside it, even at zero excess. Distinct fillers exist for both triples.

## Quantitative scope

The [separate audit](LOW_REVIEW.md) and [transcript](low_check.log) agree with all three rows of Section 10. The 14,623,154 records give 2,456,689,872 inequalities at 168 per record, including both endpoints and self-comparisons. The counts allow repeated descriptions. The [local check](LOCAL_REVIEW.md) and [five-row log](../upper/verified.log) confirm the subsidiary counts of 1,948,786 and 3,554,824 records and the sixteen mandatory-test failures. These checks are supplementary to the new hand arguments.
