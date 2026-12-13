# Common bi-valued costs with three agent types through eight agents

12 December 2026 · Local computer-assisted proof

**Theorem.** Let five to eight agents have nonnegative additive chore costs drawn from a common positive pair, normalized to $\{1,r\}$ with $r\ge1$. If there are at most three cost rows, then every finite inventory admits a complete EFX allocation. For nine and ten agents this conclusion holds whenever the population can be partitioned into three groups of identical rows with a singleton. With rational input and explicitly listed chores, a labelled allocation can be found in polynomial time.

Identical rows may be split among groups. Thus one or two distinct rows cause no difficulty. EFX requires that for every owner, removal of **any** one of its chores leaves cost at most the cost it assigns to every other pile. The claim gives no Pareto guarantee.

## Reduction

The [singleton proof](../ladder/RESULT.md) handles every split with a singleton, including every split at five agents. Up to renaming, the remaining splits through eight agents are precisely $222,322,422,233$. The remainder of this proof concerns these four.

For $r\le2$ write $m=qn+s$, $0\le s<n$. Let the first $s$ agents pick once, then run $q$ full rounds in the same order with all $n$ agents. Everyone chooses a cheapest remaining chore. Against a later picker over equal-length rounds there is no excess cost. Against an earlier picker match all own picks except the last with the earlier picker's next picks. The excess is at most $r-1\le1$, so any deletion suffices. For two initial pickers count their initial picks as one more round. An agent without an initial pick cannot envy an initial picker because the extra pick costs at least one. In the reverse comparison the excess is at most the initial pick's cost, which was cheapest in its owner's pile. This also handles $q=0$.

Hence take $r\ge2$. Encode each item by the bit mask of groups that pay one. The bits are 1, 2 and 4. Delete mask 7 for now. To restore such an item, let everyone point to an owner of a cheapest pile in their own view. Rotate the piles along any directed cycle so those agents receive their chosen piles. Append the item to one of them. Removing any chore there leaves cost at most the chosen pile's previous cost. All other assigned piles are unchanged or cheapest, and the only changed comparison pile has grown. Repeat after every insertion.

## A finite certificate for an infinite set of inventories

For mask $j=0,\ldots,6$ write its multiplicity as $d_j+nq_j$ with $0\le d_j<n$. A record describes a base inventory $w=d+nv$, a set of groups $F$, a closed ratio interval, and $n$ piles in group order. Each pile is a nonempty word of mask digits. Counting the digits recovers $w$ without trusting an inventory label. The header gives five decimal integers, the bit mask $F$ followed by the numerator and denominator of each interval endpoint. The final denominator zero means the interval extends to infinity.

Besides EFX, require for **each owner** $i$ in a group in $F$ that
$$
 c_i(P_i)-1\le c_i(P_k)\qquad\text{for every pile }k.
$$
This condition also applies when the owner has no cheap item. The record then certifies every target with the same residues and
$$
 q_j\ge v_j \text{ if } j\subseteq F,\qquad q_j=v_j \text{ otherwise}.
$$
Here inclusion refers to mask bits. Add $q_j-v_j$ rounds of mask $j$, assigning one copy to every owner in each round. All pile costs increase by the same amount for each observer. Removal of an old item still works. For a new cheap item use the extra inequality. For a new expensive item use that it costs at least as much as any old one. If the old pile was empty, its former load minus the price of an expensive item is nonpositive. Mask 0 is always free to extend, and its base quotient is always zero.

When $\sum d_j<n$ and all six nonzero-mask quotients vanish, assign at most one residual item per owner, then restore the mask-0 rounds. This is the only elementary case assumed by the checkers.

## Exact verification

[verify.cpp](verify.cpp) checks each record at both endpoints. At $p/q$ each cheap item costs $q$ and each expensive item $p$. For the infinite endpoint use $(p,q)=(1,0)$ to test the slope. Each comparison is affine in $r$, so these tests prove it on the entire interval. The checker compares the largest required left side for a group to the least pile cost in that group's view. It verifies that intervals for each $(w,F)$ cover $[2,\infty)$ and applies all permutations preserving the three group sizes. These permutations act on the masks, price rows and owner groups together.

For each of the $n^7$ labelled residue vectors the checker proves coverage of all six remaining quotient coordinates. Start with every coordinate free and lower bound zero. In any recursive call a coordinate is fixed at its lower bound or allowed to be any integer above or equal to it. Find a record covering the lower corner. It certifies all points except possibly where some free coordinate that this record cannot extend exceeds the corner. Partition these exceptions by their first such coordinate. In each subproblem, fix all earlier nonextendible free coordinates and raise that first coordinate's lower bound by one. This enumerates all missed points. Each base quotient is at most three, so a record covering a corner at four in a coordinate must permit all further increments there. Consequently the recursion terminates. Failure to find a record halts verification with the missing corner.

| Split | Records | Keys | Labelled residues | Second check, labelled classes | Gaps |
|---|---:|---:|---:|---:|---:|
| [2+2+2](core/verify.log) | 69,667 | 67,487 | 279,936 | 204,073,344 | 0 |
| [3+2+2](seven/verify.log) | 532,350 | 519,177 | 823,543 | 600,362,847 | 0 |
| [4+2+2](422/verify.log) | 1,453,878 | 1,375,813 | 2,097,152 | 8,589,934,592 | 0 |
| [2+3+3](233/verify.log) | 1,343,049 | 1,305,412 | 2,097,152 | 8,589,934,592 | 0 |
| **Total** | **3,398,944** | **3,267,889** | **5,297,783** | **17,984,305,375** | **0** |

A [separate checker](couple/check_grid.cpp) directly tests each removal, cuts the ratio axis at all endpoints, and unions bitsets of covered quotient classes for each closed interval. For six and seven agents the classes in each coordinate are $0,1,\ge2$. For eight the [adaptation](check8.cpp) uses $0,1,2,\ge3$. A record may certify a last class only if it permits further rounds there. Thus each grid covers arbitrarily large counts. The second method does not use the recursive corner argument. A separate Codex reviewer wrote and ran it for [six](couple/REVIEW.md) and [seven](couple/REVIEW_SEVEN.md) agents. The primary session extended it to eight and checked [both](422/grid.log) [splits](233/grid.log). The [independent eight-agent review](REVIEW_EIGHT.md) then checked the adaptation and reproduced both reports.

This completes the finite check. Given the chosen record, assign labels arbitrarily within masks, restore the extra rounds and then restore common cheap items. With these fixed tables each step is polynomial in the explicitly listed input, including exact rational comparisons. The number of distinct groups and the number of agents are bounded in the theorem.

## Reproduction and scope

Run `python3 -B replay.py` here and `python3 -B replay.py` separately in the parent folder for the singleton dependencies. For a single primary table, compile `c++ -O3 -std=c++17 verify.cpp -o verify` and run, for example, `./verify 422 < 422/all.txt`. The table folders in order are core, seven, 422 and 233. Search code is unnecessary to verify the proof.

The labelled [allocator](allocate_three.py) accepts three positive group sizes, a rational ratio and masks in original item order. For example, `allocate((2,3,3), '7/2', [0,1,2,3,4,5,6,7]*3)` returns eight lists of zero-based chore labels. It checks conservation and every deletion on the original problem. The [test report](labelled.json) covers 2,554 labelled instances.

At nine agents the first remaining splits with three groups are $522,432,333$. At five agents the four-row and five-row questions remain outside this theorem.
