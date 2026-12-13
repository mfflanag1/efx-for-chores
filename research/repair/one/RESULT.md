# A missing cheap row at six agents

12 December 2026 · Computer-assisted proof

**Theorem.** Defer every chore cheap to at least five of six agents. Suppose some agent now sees only high items. A complete EFX allocation exists for a common positive pair. It also exists for independent low prices in $[0,1/2]$ with high prices one. Every deletion counts, including removal of a free chore.

Use the [preliminary reductions](../tight/RESULT.md) for small ratios, deferral, uniformly high rounds and at most twelve items. At most five empty masks remain after stripping rounds. If two agents are inactive, or if the other five have no cheap matching, some set of at least two agents has fewer neighbors than members. In the latter case add the inactive agent to a deficient subset of the others. Apply the [earlier deficiency theorem](../../six_agents/struct/README.md). Thus suppose the five active agents $L$ have a matching. Number them zero through four. Masks are in $0,\ldots,30$.

## Preserving a matching

This argument works for general population $n$ and $u\ge1$ active agents $L$ admitting a cheap matching. Write $N(R)$ for their cheap neighbors on a subset $R$, counting occurrences. While $m\ge n+u$ chores remain, maximize
$$
2|R|-|N(R)|,\qquad R\subseteq L,
$$
taking the empty set if the maximum is zero. Put $r=|R|$, $e=|N(R)|-r$ and $H=L\setminus R$. For each $D\subseteq H$, comparison with $R\cup D$ gives $|N(D)\setminus N(R)|\ge2|D|$. Hence two copies of every member of $H$ have a joint matching outside $N(R)$. Retain one matching of $H$ and a matching of $R$ into $N(R)$.

If $e\le m-n-u$, there are $m-u-e\ge n$ items outside $N(R)$ avoiding the retained items. Remove a batch consisting of the second matching of $H$, padding to size $n$ from this pool with empty masks taken first. Each matched owner receives a cheap item. Others see every batch item as high. Hence each owner gets a minimum item within the batch. The remainder still has a matching of $L$.

Otherwise stop. The maximum was positive and $m-n-u+1\le e\le r-1$, giving $m\le n+u+r-2\le n+2u-2$. This also bounds a terminal below the loop threshold. For six and five the maximum length is fourteen. Keep each removed batch with its matching and padding slots.

## Terminal checks

A protected allocation satisfies $c_i(P_i)-x_i\le c_i(P_j)$ for $i\in L$ and all $j$, and ordinary EFX for the inactive agent. Any removed batch can be added in any order. Each active owner's increment is at most every rival increment in her view, and all increments are high in the inactive row.

The [domain generator](domain.hpp) uses the following cases, all with at most five empty masks.

* At lengths 5 through 10 take all multisets with a matching of $L$. Denote this branch by $r=0$.
* At length $m\ge11$, take $2\le r\le5$, $11\le m\le9+r$ and every multiset with $m+r-10\le |N(R)|\le2r-1$. Require a matching of $L$ and the doubled Hall inequalities on $H$ outside $N(R)$. Omitting maximality of $R$ enlarges the domain safely.

Give $R$ the first $r$ bits, sorting occurrences touching $R$ before the others, numerically within each block. Permute rows of the two groups separately, first sorting low degrees within each group and then retaining a lexicographically greatest count vector on masks 1 through 30 among permutations preserving degrees. Each orbit is represented. The independent Burnside calculation in [the review](../verify/INACTIVE_REVIEW.md) counts the same orbits.

The [direct check](direct.cpp) either exhibits protection or retains a marker. With no removed batch and a marker, use [Kobayashi, Mahara and Sakamoto, Theorem 3.1](https://arxiv.org/pdf/2305.04168#page=7) up to twelve chores. For unpeeled markers of length thirteen or fourteen the checker supplies ordinary EFX. If there was any removal, the remaining number $z$ of empty masks is at most four since every batch has at least one padding position. The [marker list](markers) for this branch encodes each mask by adding 48 to its value. The replay regenerates it from the complete domain.

## Selecting a batch to put back

For a marked terminal reached by at least one removal, choose a removed batch as follows.

* If $z>0$, choose any. Every padding slot in every removed batch was an empty mask since a positive stock survived. Hence $6-|H|+z\le5$. In case of equality there were no other batches, so ordinary EFX suffices once this batch has been included.
* If $z=0$, all fifteen markers have at least three copies of the private mask 16. These occurrences were present in every earlier inventory. Agent 4 cannot belong to any maximizing $R$, since removing her loses two in the first term of the objective and saves at least three neighbors. Every removed batch therefore has $4\in H$. If all have $H=\{4\}$, the checker supplies ordinary EFX with protection of agent 4. Every other agent sees all batch items as high. Otherwise choose a batch with $4\in H$ and $|H|\ge2$, allowing every padding mask supported on $H$.

For the selected batch use one slot for each member $i\in H$, with mask $x\subseteq H$ containing $i$. The remaining slots are the padding above. Enforce the actual alphabet $0,\ldots,30$. The [restoration program](restore.cpp) certifies all choices by three tests.

1. A matched slot can be represented by a placeholder of mask $H$, including the virtual label 31, if it goes to its designated owner. Substitution keeps the owner's cost and only raises comparison costs.
2. For a possible label $x$ at a slot try exchanging it with one terminal occurrence $y\subseteq H$, requiring $y$ cheap to the designated owner for a matched slot. A protected solution of the modified terminal suffices for this value regardless of all other slots. The changed batch remains a batch with the same matching. In the positive-$z$ branch only matched slots are tested for exchange.
3. On the product of all surviving choices, enumerate padding slots first. At any prefix where only matched slots remain, use the placeholder test for all of them at once when possible. Otherwise [the recursion](restore.hpp) fixes one position in all possible ways and checks the total weight of the product. At a leaf the exact assignment must pass. Cache hits are checked anew. Only the equality branch above permits ordinary EFX here. Every other joint assignment protects $L$, so all further batches can be added.

The [validator](proof.hpp) counts items $s_j$ and high items $d_{ij}$ seen by $i$ in each pile $j$. Set $g=d_{ii}-d_{ij}$ and $b=1$ if the owner's nonempty pile is all high, zero otherwise. Ordinary EFX is checked for nonempty owners by $g\le b$ and $g+s_i-s_j\le1+b$. For protection use the same inequalities with $b=0$, including empty piles. These are the cheapest-deletion tests at prices $(0,1)$ and $(1,2)$, or the hypothetical low deletion for protection. They imply the individual deletion inequalities by affinity, including a zero-cost deletion. The discovery routines need no completeness property.

## Verification

| Check | Count |
|---|---:|
| Terminal representatives | 23,783,132 |
| Markers before distinguishing the empty count | 2,080 |
| Ordinary long assignments with no removed batch | 45 |
| Markers with at most four empty masks | 1,903 |
| Choices of marker and $H$ | 8,818 |
| Covered by initial placeholders | 8,348 |
| Further cases with an entire slot eliminated by swaps | 47 |
| Remaining products | 423 |
| Ordered choices in remaining products | 25,065,371 |
| Successful placeholder prefixes within products | 375,213 |
| Explicit leaves within products | 11,774,836 |
| Assignments validated in the restoration stage | 12,169,084 |

Run `python3 -B replay.py -j 4` in this folder with a C++17 compiler. The [log](verified.log) reports the two stages. Successful witnesses may vary with tie ordering. The [independent check](../verify/INACTIVE_REVIEW.md) covers the domain, the endpoint logic and the restoration argument. No unrestricted six-agent claim follows.
