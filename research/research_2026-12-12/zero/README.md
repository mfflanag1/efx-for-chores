# Strong EFX with zeros and two positive costs per agent

## Theorem

Let costs be additive. For every agent $i$ suppose that its individual costs belong to $\{0,\alpha_i,\beta_i\}$ with $0<\alpha_i\le \beta_i\le 2\alpha_i$. There is a strong EFX allocation for **any number of agent types**, computable in polynomial time with explicit chores and rational costs. Strong EFX requires $c_i(P_i\setminus\{e\})\le c_i(P_j)$ for every $i,j$ and **every** $e\in P_i$. In particular, any owner of a zero-cost chore must be envy-free. Ties are allowed.

## Proof

Normalize each row separately to $\{0,1,r_i\}$ with $1\le r_i\le2$. Call chores positive if everyone pays a positive cost for them. Write their count as $qn+s$ with $0\le s<n$. There will be $s$ long positions, each with an initial positive pick, and $n-s$ short positions without one. All positions will subsequently pick in $q$ full rounds. Every pick minimizes the picker's cost among the remaining positive chores.

For each remaining chore $e$, let $F_e$ be the nonempty set of agents who pay zero for it. Choose an inclusion-minimal set $S$ meeting all $F_e$, for example by deleting redundant agents. Give each such chore to any member of $S\cap F_e$. Write $Z_i$ for the resulting bag. Every member $i$ of $S$ has a private chore with $S\cap F_e=\{i\}$ by minimality. Thus $c_i(Z_i)=0$ and $c_j(Z_i)\ge1$ for each distinct $i,j\in S$.

**Initial round.** Put as many members of $S$ as possible in the short positions, followed by agents outside $S$ if necessary. Process the remaining members of $S$ in arbitrary order. For each such $i$, let $e$ be its cheapest remaining positive chore.

* If every current short bag costs $i$ at least $c_i(e)$, give $e$ to $i$ and record $i$ as the next long picker.
* Otherwise, choose a short position whose bag costs $i$ less than $c_i(e)$. Replace its occupant $j$ by $i$ in that position, merge all of $Z_j$ into $Z_i$, and clear $Z_j$. The displaced agent $j$ joins the list of agents still to pick, with no bag. No positive pick occurs at this step.

Once all the original pending members of $S$ have been processed, let all agents without bags who still need long positions make their initial picks in arbitrary order. This completes the $s$ initial picks. Run the $q$ full rounds in the same fixed order each time, first the long agents in initial pick order and then the short agents in position order.

The following facts justify the construction.

1. If a replacement is possible, every short position already holds a member of $S$. Its bag includes that agent's private chore, so it costs the incoming $i$ at least one. Strict inequality with $c_i(e)\le r_i\le2$ implies that its total cost to $i$ is exactly one and $c_i(e)=r_i>1$. Hence every positive chore remaining then, including all full-round picks of *all* agents, costs $i$ exactly $r_i$. If $i$ is later displaced it passes on the entire bag. Every short position's bag only grows as a set, so previous long pickers' inequalities remain true.
2. In any block of equal-length rounds in fixed order, an agent pays at most as much for its own picks as for those of a later agent. Against an earlier agent the excess is at most $r_i-1\le1$. Indeed, match each of $i$'s picks except the last to the earlier agent's pick in the following round. The last pick costs at most $r_i$ and the unmatched first rival pick costs at least one. Empty blocks have zero discrepancy.

Consider first the positives alone. Two long agents have equal-length rounds including the initial round. Two short agents have equal-length full rounds. A short agent cannot envy a long one, since any excess in the full rounds is covered by the initial pick. A long agent's excess over a short one is at most the cost of its initial pick, which is cheapest in its own positive bundle. Thus every agent with empty final bag satisfies strong EFX, since adding the bags to rivals only increases their costs.

It remains to prove envy-freeness for each agent retaining a bag.

* A long agent with a bag made its initial pick before every bagless long agent. It cannot envy any later long agent. Its excess over an earlier long agent is at most one, covered by that agent's private chore. Against each short position its initial cost was covered when it picked, and that position's bag has only grown.
* An original short agent retaining its bag cannot envy a long agent. Among shorts, any earlier agent also has a bag with a private chore, covering the possible one-unit excess. Later shorts cannot be envied.
* A short agent $i$ who entered by replacement pays $qr_i+1$. Every rival pays $qr_i$ in $i$'s view for its full-round picks, plus at least one for either an initial positive pick or a private chore in its short bag.

These are all the cases. The algorithm uses at most $n$ cover deletions, at most $n$ merges and one pick per positive chore. Basic scans and rational additions suffice. $\square$

## Exact tests

Run `python3 -B strong.py` from this folder. The recorded output is in `checks.jsonl`. A separate direct checker verifies the partition and every individual removal inequality, with no use of the proof's comparison bounds. All costs are integers after independent row scaling.

| Test | Instances | Bag merges | Most merges in one run |
|---|---:|---:|---:|
| Every ordered matrix on $\{0,1,2\}$ for $(n,m)=(2,6),(3,4),(4,3)$ | 1,594,323 | 20,544 | 1 |
| Every multiset of ten columns for five agents and every nonempty split of two types on $\{0,2,3\}$ and $\{0,1,2\}$ | 175,032 | 400 | 1 |
| Seeded cases, including private zero columns, $1\le n\le14$, $0\le m\le64$, row ratios in $\{5/5,6/5,\ldots,10/5\}$ | 25,000 | 17,924 | 7 |

All 1,794,355 returned allocations passed. These are computational regression tests. No independent human or external literature review is claimed here.

## Limits and other observations

* The earlier project scripts `../../checks/search_zero_costs.py` and `../../checks/search_zero_costs_n4.py` enumerate multiset allocations directly. The second records 485,628 four-agent tests with no failure at ratios 2 and 4. The theorem here gives no guarantee above 2. In particular the two-type arbitrary-ratio question remains unresolved by this argument.
* For arbitrary ratios and one singleton type, even arbitrary nonnegative additive costs work. Partition all chores into $n$ piles by decreasing cost to the repeated type, always adding to a cheapest pile in that view. Every pile is strong EFX for that type by its last placement, including zero last placements. Let the singleton take its favorite pile.
* With just one noncommon zero column $(0,1)$, any ratio and two types, start with the positive theorem. For each such chore find an owner of a cheapest bundle in its own view, swapping two owners of opposite types if necessary as in the manuscript's common-cheap insertion lemma. An A recipient remains envy-free. A B recipient holds only B-positive chores of cost at least one, so its trimmed load after insertion is at most its old load. Repeat. Common zeros can always be inserted last by the same cheapest-bundle argument.
* A preliminary exploratory search asked whether positive instances always allow an envy-free member of a prescribed type. That incomplete search was stopped without a conclusion. It plays no role in the theorem.
