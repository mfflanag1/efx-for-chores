# Seventeen copies suffice for a six-agent reserve

12 December 2026 · Computer-assisted theorem with a matching bound for the method

**Theorem.** Six agents have additive costs with prescribed high and low labels on each chore. A column is a six-bit vector whose ones mark agents who see that chore as low. Take the columns occurring at least **17** times. Suppose every agent sees both labels on these columns and at least three distinct restricted rows occur. Then one complete allocation is EFX for **every** choice of independent nonnegative low and high prices respecting those labels. Repeated rows, other arbitrary chores, and columns of every support size from zero to six are permitted. Deleting a free chore counts.

An identically zero cost row is automatic. Otherwise normalize the high cost to one and write the low price as $x_i\in[0,1]$. Let $H_i(P)$ count the high occurrences of pile $P$ in agent $i$'s view. We will give every agent a pile with minimum high count in her own view and keep all pile sizes within one. Then
$$
c_i(P_i)-x_i\le c_i(P_j)
$$
by affinity, since this holds at $x_i=0$ and $1$. This inequality suffices for every deletion.

## A reserve fixed before the subsidy vector

Choose a minimal subset of the abundant columns retaining the two hypotheses. The table below specifies an inventory on that subset using at most 17 of each column. Set aside that inventory. On every other item use the matching approach of [Brustle and coauthors](https://arxiv.org/abs/1912.02797), adapted to binary costs as follows.

Pad to a multiple of six with fewer than six universally low dummy items. At each round assign six distinct remaining items, one per agent, minimizing the total number of own high assignments. Use all dummies in the first round, possible by replacing chosen items by dummies without worsening the objective. Let $P_i$ denote the resulting piles and put arc weight $H_i(P_i)-H_i(P_j)$ on $i\to j$. Every cycle has nonpositive weight by rotating the assigned items within each round. Every simple path has weight at most one. Indeed, in a round before the last, give each predecessor its successor's item and the terminal agent her next round's item, still available. The path weight in that round is at most the terminal agent's next high indicator minus her current one, by optimality. In the last round give her the start agent's item instead, bounding the contribution by one minus her current indicator. These bounds telescope. Thus maximum outgoing path weights $s_i$ are zero or one, allowing empty paths. Concatenating an arc and a maximizing path and removing any cycles yields
$$
 H_i(P_i)-H_i(P_j)\le s_i-s_j.
$$
Removing dummies leaves high counts unchanged and pile sizes within one.

For **each** of the 64 vectors $s$, the certificate partitions the **same** inventory into six equal-size piles $Q_i$ such that
$$
 H_i(Q_i)-H_i(Q_j)\le s_j-s_i.
$$
Add each $Q_i$ to $P_i$. The two inequalities cancel, sizes still differ by at most one, and every choice made used only the labels. This proves the theorem given the finite check.

## Exact domain and table

Write $k$ for the minimal number of selected columns under inclusion and $b$ for the number of distinct restricted rows. Then $3\le k\le6$. Two coordinates permit at most two mixed words. Each necessary column either creates a constant row upon deletion, or reduces the number of distinct rows to at most two. A mixed word of length at least three can witness the first event for at most one column. For $b\ge5$ the second event is impossible since deletion at most doubles the number of preimages. For $b=3$ every second event requires an edge in its own coordinate between two words of Hamming distance one. Three words span at most two such edges since the cube is bipartite. For $b=4$ each second event requires two disjoint edges in its coordinate, and four words span at most four edges. Thus $k\le b$ for $b\ge5$ and $k\le b+2$ otherwise. Duplicate columns are never necessary.

[The verifier](verify.cpp) enumerates all sorted six-row multisets of nonzero, nonfull $k$-bit words, including repetitions. It tests minimality by deleting each coordinate. For each stored class it expands every permutation of columns and sorts the rows. It checks that this covers exactly the enumerated domain without duplicated classes. The largest stock in each row of the table is an upper bound for those witnesses, with no separate optimality assertion by dimension.

| Columns | Row multisets enumerated | Minimal | Classes | Largest stock |
|---|---:|---:|---:|---:|
| 3 | 462 | 381 | 75 | 17 |
| 4 | 27,132 | 1,616 | 114 | 12 |
| 5 | 1,623,160 | 880 | 39 | 10 |
| 6 | 99,795,696 | 64 | 7 | 7 |

The [assignment file](assignments.txt) consists of 235 blocks. Each header gives $k$, the six row words as integers, then the $k$ stock counts. Bit $j$ is set in a row exactly when column $j$ is low. For subsidy masks 0 through 63 in that order, one line gives six strings of zero-based column indices. Every string has the same length in a block. Counting occurrences verifies the same stock at every mask. Integer high counts verify all 541,440 comparisons, including diagonal ones. No search algorithm is a proof input.

## Why the stock bound is sharp for this test

For the requirement of a **fixed** inventory partitionable into **equal** piles for **every** binary subsidy vector, no uniform bound below 17 works. Use three columns $a,b,c$. Four agents of type $A$ see only $a$ as low. Agent $B$ sees only $b$ as low. Agent $C$ sees $b,c$ as low. Set $s_B=0$, $s_C=1$, and choose $p$ subsidized agents among the four of type $A$.

In equal-size piles each $A$ must hold $T+s_i$ copies of $a$ for some common integer $T$, by the two directed comparisons within that class. Write $u,v$ for the counts of $a$ in the piles of $B,C$. Comparing $A$ with $B$ gives $u\le T$. Comparing $C$ with $B$ gives $v+1\le u$. Consequently the fixed stock $a_0$ satisfies
$$
 4T+1\le a_0-p=4T+u+v\le6T-1,\qquad T\ge1.
$$
The union of these integer intervals begins with $\{5\},[9,11],[13,17],[17,23]$. To contain all five consecutive integers $a_0-4,\ldots,a_0$ requires $a_0\ge17$. This lower bound concerns the reserve test alone. It gives no lower bound on the stock needed for EFX itself.

## Reproduction

From this directory run

    c++ -std=c++17 -O3 verify.cpp -o verify
    ./verify
    python3 -B exercise.py

The [exact log](verified.log) concerns all classes. The [constructor](six.py) calls the [shared matching routine](../construct.py). From this folder use `from six import allocate`, then `allocate(masks)` on a list of integer cheap masks. It returns six lists of zero-based item labels. The [execution tests](exercise.py) use randomized agent labels, item orders and extra items at each residue on every stored class. All 1,410 calls and 1,368,972 endpoint deletion comparisons passed in the [constructor log](exercise.log). These tests supplement the coverage argument.
