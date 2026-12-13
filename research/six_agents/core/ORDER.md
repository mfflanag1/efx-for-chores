# EFX from an ordered reserve

12 December 2026 · Hand proof for all populations and a finite strengthening for six agents

**Theorem.** Let $n\ge 2$ agents have additive costs with prescribed low and high labels on every chore. If every pair of rows disagrees on at least $2n(n-1)$ occurrences, there is one complete allocation that is EFX for **every** choice of each agent's two nonnegative costs respecting the labels. The allocation uses only the labels. This includes a zero low cost, in which case removing a free chore counts. The threshold is sufficient. No sharpness is claimed.

There is a second sufficient condition. Take any $k$ distinct chore columns that distinguish the rows, meaning that the restrictions to these columns are all different. If each occurs at least $nk$ times, the same conclusion holds, regardless of every other chore. One can choose $k\le n-1$ when the frequent columns distinguish all agents. For **six agents, five copies of each distinguishing column suffice**, by the small certificate below.

These are statements about the full inventory, before any reduction. There is no ratio restriction, no requirement that agents have identical prices and no efficiency claim.

## Extension lemma

Normalize each nonzero high cost to one. Write $x_i\in[0,1]$ for the low cost. An identically zero row satisfies every comparison automatically. A pile is protected for its owner when
$$
 c_i(P_i)-x_i\le c_i(P_j)\quad\text{for every rival }j.
$$
Since all deletions save at least $x_i$, protection suffices. At zero it requires no envy, and at one it means that an owner's pile has at most one item more than any other. For a fixed assignment every comparison is affine in $x_i$.

Order the agents and partition **some** of the items into piles in that order. Write $h_{ij}$ for the number of items in pile $j$ that are high for $i$. Require

1. the pile sizes to be nonincreasing, differing by at most one in total,
2. $h_{ii}\le h_{ij}$ for every $i,j$, strictly when $j<i$.

Then **every extension** admits one protected allocation for the entire independent price cube, retaining all original owners.

To prove this write the number of remaining items as $nq+s$, $0\le s<n$. Move the last $s$ agents to the front, keeping relative order within each block. In this new order have them take $q$ complete rounds of picks, then give the first $s$ agents one more pick. Choose a low item whenever possible, breaking ties by labels fixed in advance. These are tier choices even when numerical costs coincide.

The final sizes differ by at most one because the extra items went to a suffix of the original nonincreasing size sequence. This proves protection at price one. At zero, an earlier picker with the same number of turns as a later one does no worse by comparing corresponding picks. A short picker compares each of her picks with the long picker's next pick and has no envy either. For these two comparisons the observing agent came first in the **original** order. For the reverse comparisons her excess is at most one. In the equal-length case compare all but her last pick to the other agent's next pick. In the long-versus-short case compare corresponding picks and allow one extra item. These reverse comparisons have a strict integer advantage in the reserve. This proves protection at zero, hence throughout the cube independently in each row.

## A distance bound without computation

Write $C_i$ for the set of occurrences cheap to $i$ and order agents by nonincreasing $|C_i|$. For every $i<j$ the directed difference $C_i\setminus C_j$ has at least $n(n-1)$ items. Indeed it is at least the reverse difference and the two counts sum to the distance. This directed lower bound in any fixed order also suffices by itself.

If the last agent has at least $n-1$ cheap chores, reserve that many for her. Give each other agent $n-1$ cheap chores, including a separate member of $C_i\setminus C_j$ for each later $j$. At every choice there are fewer than $n(n-1)$ previously used items. For padding one may choose additional items from $C_i\setminus C_n$. All own high counts are zero. Every later agent sees at least one high item in each earlier pile.

Otherwise avoid all of the last agent's at most $n-2$ cheap items when filling the first $n-1$ piles by the same rule. Each directed set still supplies at least $n(n-1)-(n-2)\ge(n-1)^2$ candidates, enough to fill those piles without repetition. Give the last agent $n-2$ remaining items arbitrarily. There are enough since the inventory has at least $2n(n-1)$ items under the distance hypothesis, or at least $n(n-1)$ under the directed hypothesis. Her own high count is at most $n-2$ while every earlier pile has high count $n-1$. Apply the extension lemma.

For six agents the distance bound is **60**, and for five it is 40. This proof supersedes the larger bound from the fractional allocation and rounding argument in the accompanying earlier review.

## Frequent distinguishing columns

Among the $k$ selected columns, order agents by decreasing number of cheap columns. Each active agent, one with at least one cheap column, receives one copy of every column she finds cheap and pads to $k$ items using any of her cheap columns. Any later agent finds at least one such item high, since the earlier cheap set is no smaller and the sets differ. There is at most one inactive agent. If present, she comes last and takes $k-1$ remaining copies. The stock of $nk$ per column suffices for every choice. Apply the extension lemma. An inclusion-minimal distinguishing set has at most $n-1$ columns. Indeed each retained column alone distinguishes some pair on that set. Join one such pair per column. A cycle is impossible because along a cycle every coordinate changes an even number of times, whereas each edge changes precisely its own distinct coordinate.

## Six agents and five copies

Choose an inclusion-minimal distinguishing subset of the columns occurring at least five times. There are three, four or five columns by the binary word bound and the forest argument. The certificate in [allstairs](allstairs) prescribes an ordered reserve using at most five copies of any one column. It permits all six-bit masks, including masks cheap to five agents. All unused copies go into the extension. No minimum insertion or prior result is needed.

| Columns | Sets of six distinct binary rows with every coordinate essential | Representatives | At most 1 copy used | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3 | 28 | 9 | 0 | 0 | 5 | 2 | 2 |
| 4 | 2,880 | 171 | 0 | 50 | 90 | 28 | 3 |
| 5 | 6,912 | 91 | 20 | 51 | 16 | 3 | 1 |

The last five columns classify the stored constructions by copy budget. No lower bound on necessary stock is inferred. For example take masks $7,11,29$, encoding cheap agents by set bits starting with bit zero. In order $0,1,5,3,2,4$ the reserve piles are $(7,11,29),(7,7,11),(7,11),(11,11),(7,29),(29,29)$. A direct count gives the strict and weak comparisons above.

Each certificate line gives the masks as characters of code $48+$ mask, a copy budget, a permutation and six dot-prefixed piles in permutation order. [The test](test_order.py) checks the contents, budgets, pile sizes, and all comparisons. It independently enumerates all six-element subsets of the binary row cube for each dimension. A coordinate is essential exactly when two rows differ just there. The test requires equality with the sets obtained from the certificate by permuting coordinates. Rows are unordered here, so this covers arbitrary agent labels. Distinguishing supports include arbitrary columns outside the selected ones. The construction is computer-assisted only for this strengthening to five copies.

Run `python3 -B test_order.py` with [order.py](order.py) and [allstairs](allstairs) present. The [reference log](order.log) includes 1,626 concrete six-agent calls and 357 calls to the distance algorithm across populations 2 to 15. These tests supplement the proofs. The functions `distance(n, masks)` and `repeated(masks)` return piles of zero-based item indices in original agent order. Each input is a list of integers with bit $i$ set when agent $i$ finds that occurrence cheap. An unsupported input says nothing about EFX feasibility.

**Limits.** Coincident or nearly coincident rows are outside the distance guarantee. Many distinct profiles do not have a distinguishing set of repeated columns. The equal-cost restrictions in the separate six-agent four-row result cannot be discarded on the basis of this proof. These local results are awaiting human review and priority assessment.
