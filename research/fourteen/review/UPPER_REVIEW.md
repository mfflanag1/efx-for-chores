# Independent review of the upper obstruction at fourteen

**Verdict.** The hand argument in the two reviewed files passes under the stated reductions. I did not rely on the optional finite check. The held-item implication and the sparse complement lemma are inputs. The latter has a separate review.

## Slot and neighborhood tests

With at least one second slot present the represented agents collectively reach every item that touches any represented row and all items high throughout the designated pair. The remaining items must meet a designated agent and avoid every represented agent. Bounding their count by the full slot capacity of the unrepresented agents suffices even when the represented agents have omitted slots. A matched second slot high to its owner uses an item high to both designated agents, so dropping such items meets the held-item requirements.

The upper obstruction forces internal excess at least two by integrality. Deleting a nonempty subset of a minimal maximizer gives the strict extra slot for one triple. The matching on the difference between maximal and minimal maximizers uses only items touching the difference, disjoint from the minimal maximizer's internal inventory. Conversely adding a nonempty outside set to the maximal maximizer gives the strict upper bound on projected internal counts. The projection retains every occurrence cheap to an outside agent, including repeats. This validates both the inherited hypotheses and the extension of a projected feasible pair to the whole instance. The case of a single outside agent is actually excluded by strict surplus.

## No outside agents

The internal excess is exactly two. In a minimal maximizing group of size at least two, every nonempty set has surplus at least one over doubled demand. Intersecting surplus-one sets have surplus-one union. Thus two agents can be selected in no common surplus-one set and both extra slots can be matched.

For a singleton minimal maximizer the four private items are exact. The other five agents have ten nonempty projections and doubled Hall. If all have degree at least four, a failing pair needs a common witness of surplus at most three over single demand. Uniting such witnesses through any agent avoiding surplus two would put the whole group at surplus at most three, contradicting five. Surplus-two sets would therefore cover all five agents by disjoint pairs, impossible. A low-degree owner receiving the final private item sees at most one cheap occurrence outside her matched pair, enough for all comparisons.

## The five-agent projection with nine nonempty occurrences

Complementing the strict upper bounds gives doubled Hall on proper subsets and at most one private occurrence per agent. A chosen short owner can always be assigned one cheap item, leaving two per other owner. With one uniformly high item each for the short owner and the mixed triple owner, the only additional tests concern rival piles in those two views. Degree at most three suffices for the mixed triple owner. The short owner is safe at degree two, or at degree three if the other two low items go to different owners.

When at most one row has degree two, the higher-degree rows must belong to surplus-two sets by the union argument applied to at least four such agents. A degree-four row must then contain a degree-two row or have an identical copy, with degree three excluded as a partner by the merge rule. The exceptional one-degree-two case in the proof forces both a repeated pair and a different containing row, giving a witness extended to at least four agents with no extra items. With no degree-two row a repeated pair leaves six incidences on five outside items across three agents, hence four private occurrences, impossible.

In the all-degree-three case I checked the disjoint-pair witness implication and all private counts. With four private items the two nonprivate items outside the last row have at least four incidences. A private owner missing both forces another to meet both, contradicting that implication. With five private items the intersecting star and triangle possibilities both fail. With three private items the six other items are ordinary edges allowing parallel edges but no loops. Pairing each private owner's two edges to one partner gives either a doubled edge between two private owners and unmatchable residual degrees one and three, or three doubled edges requiring three distinct nonprivate owners. Thus a private owner with distinct partners exists and her short matching is forced as claimed.

## File identities

```
d46d9321fa1e631935b5bdbd82e871d46bb66815ffd396360350a85b1b9d0d2b  ../upper/RESULT.md
3c9f6ba6656a51772e7587821aeff10da822a98977b82b74ef9e7e3a677458e3  ../upper/NINE.md
```
