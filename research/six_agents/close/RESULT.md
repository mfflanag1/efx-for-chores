# Six agents with four cost rows

12 December 2026 · Local computer-assisted proof

**Theorem.** Six agents divide any finite inventory of indivisible chores. Every cost is additive and belongs to a common positive pair, normalized to $1,r$ with $r\ge1$. If at most four distinct rows occur, a complete EFX allocation exists. This also holds if the following reductions leave at most four rows.

* Set aside any chore cheap for at least five agents.
* Merge groups $I,J$ whenever their rows disagree on at most $|I|$ remaining chores, and $I$ is cheaper on every disagreement. Give the combined group the row of $I$.

Either operation may be repeated. Thus even six distinct residual rows are covered when, for example, there are two disjoint pairs of rows differing in at most one place. The theorem does not cover arbitrary six-agent profiles.

**Directed merge.** In the modified problem permute the piles of the merged agents so that every one of their piles containing a differing item goes to $I$. There are at most $|I|$ such piles. The rows coincide in the modified problem, so all these assignments remain EFX. Restoring the costs of $J$ only increases comparison costs for members of $J$, as none of their assigned piles contains a differing item. Apply this argument in reverse order of the merges. This reduction works in any population.

The [three-row theorem](../../research_2026-12-12/push222/THREE_TYPES.md) already covers at most three rows. The proof below treats both remaining splits, $2+2+1+1$ and $3+1+1+1$. We use two elementary arguments also appearing in [the five-agent paper, Sections 2 and 6](../../five_unrestricted/manuscript.tex).

## Preparation

EFX means that deleting any one item from an owner's pile eliminates envy of every other pile, as measured by that owner. For $r\le2$ distribute $6q+s$ chores by an initial round of $s$ picks followed by $q$ complete rounds in the same six-agent order, each time taking a cheapest remaining chore. For equal numbers of picks the earlier picker weakly prefers her choices termwise. The later picker except for her last choice does no worse than the earlier picker's next choices, so her excess is at most $r-1\le1$. The additional initial item offsets this bound for a short picker comparing with a long one. For the reverse comparison, delete the long picker's initial item, cheapest in her pile, then compare the full rounds termwise. Empty piles require no deletion.

An item cheap to at least five agents can be restored to any EFX allocation. Choose five such agents, each pointing to the owner of a minimum pile in her view. On any directed cycle, including a loop, give its agents their indicated piles and add the item to one of these piles. Any deletion from the enlarged pile leaves at most the old minimum for its new owner. Otherwise all paths end at the sixth agent. Add the item to her pile, keeping all assignments if she accepts it. If she rejects it, give her a new minimum pile, necessarily elsewhere. From that pile's former owner follow the old path to her, giving each displaced agent her indicated pile. Its final predecessor gets the enlarged pile, formerly a minimum for that predecessor. All unchanged owners see only a weak increase in rival costs.

Assume now $r\ge2$. Name the four groups $A,B,C,D$ of sizes $a,4-a,1,1$ with $a\in\{2,3\}$. Encode each chore by the sum of bits $1,2,4,8$ for the groups that find it cheap. After setting aside items cheap for at least five agents, the alphabets are

| Split | Possible masks |
|---|---|
| $2+2+1+1$ | 0,1,2,3,4,5,6,8,9,10,12,13,14 |
| $3+1+1+1$ | 0,1,2,3,4,5,6,8,9,10,12,14 |

For either alphabet let $d_j$ be the residue of each multiplicity modulo six. A **round** of mask $j$ adds one such item to every pile. Let $S$ be the support, the set of nonzero masks with at least one full round. A base with residues $d$ and one round for each member of $T\subseteq S$ suffices if its assignment is EFX and every owner in a group in $F\supseteq\bigcup S$ satisfies the stronger bound
$$
c_i(P_i)-1\le c_i(P_k)\qquad\text{for all piles }k.
$$
A mask here is also the set of its bits. Indeed, omitted rounds raise all pile costs equally in each view. A new cheap deletion uses the stronger inequality. An expensive deletion costs at least as much as any old one and suffices from an empty pile. Mask zero rounds can always be added. This proves the reduction for arbitrary multiplicities.

## Projecting away a singleton

Omit any singleton, naming the retained groups $A,B,C$ and the omitted one $D$ after permuting singleton names. The retained masks are 0 through 6 since the retained population has size five. On a partition into six piles join each of the five retained agents to every pile satisfying all her EFX inequalities and, when required, her stronger unit bound. Check for every nonempty set of retained groups that the union of adjacent piles has size at least the number of agents in those groups plus one. This suffices for every subset of retained agents because rows within a group coincide. Restore the projected rounds, then assign original item labels arbitrarily within projected masks. Every required edge survives. The omitted agent takes a cheapest pile. Hall's theorem matches the retained agents after removal of that pile. Their inequalities include it.

Projection merges counts by addition **before** reduction modulo six. A projected certificate covers a request if its residues agree, its round support is contained in the request's, and its protection contains the union of the request's round support. With fewer than six residual items and no nonzero rounds, at most one item per pile suffices. A projected residue is universal if all 64 possible supports are covered.

## Exhaustive coverage

[The verifier](verify.cpp) checks each certificate using integers. Each projected or direct interval record has a protection mask, rational endpoints and six piles. At an endpoint $p/q$ prices are $q,p$. The endpoint $1/0$ checks the slope. Every individual deletion comparison and every unit inequality is affine in $r$. For projected records the **same** edges pass both endpoint checks. For direct records owners are in group order. The interval union for each base and protection mask must cover $[2,\infty)$. In files beginning with p, pile digits give projected masks. In files beginning with d the character code is 65 plus the mask. In files beginning with f a whole word in that encoding is followed by one owner digit per item. These last assignments require full protection on $[2,\infty)$.

1. Enumerate the $6^7$ residue vectors for the projection omitting $D$. For a nonuniversal projection choose every residue on masks containing $D$ freely. The other seven coordinates are uniquely determined modulo six by subtraction. This gives every preimage.
2. At $a=2$ order $A,B$ by the triples $(d_1,d_5+d_9,d_{13})$, $(d_2,d_6+d_{10},d_{14})$ and $C,D$ by $(d_4,d_5+d_6)$, $(d_8,d_9+d_{10})$. The two sorts are independent. At $a=3$ order singleton bits $j=2,4,8$ by $(d_j,d_{1+j},d_{14-j})$. Ties can be kept. Any instance has such a representative. A universal projection in any singleton orientation finishes the instance.
3. For each remaining residue vector enumerate every inclusion-minimal support $T$ for its own union $U$. Every actual support $S$ contains some such $T$ with $\bigcup S=U$. Test $y=d+6\mathbf1_T$ by all singleton projections. The projected full-round support of $y$ includes the images of all masks of $T$ except images equal to zero. Therefore its union contains the projection of $U$, even after carries. The fitted record permits restoring every further projected round. If all projections fail, seek a direct record on any subset of $T$ with protection containing $U$.
4. For every unresolved request enumerate **all** supports $S$ containing $T$ with union $U$. Seek a direct record on a subset of $S$. Otherwise require a directed merge. On any differing mask with a full round, six occurrences already exceed the size of either group, so merge feasibility is exact from the support and residues. After a merge the three-row theorem applies.

| Check | $2+2+1+1$ | $3+1+1+1$ |
|---|---:|---:|
| Projected interval records | 233,697 | 307,537 |
| Direct interval records | 1,511 | 10,704 |
| Fully protected records | 538,818 | 102,167 |
| Nonuniversal projected residues | 3,986 | 9,779 |
| Ordered preimages before checking other projections | 47,599,422 | 13,867,196 |
| Residue vectors needing support tests | 4,732,590 | 573,942 |
| Minimal supports per vector | 82 | 76 |
| Minimal support tests | 388,072,380 | 43,619,592 |
| Requests needing direct checks | 4,986,246 | 766,677 |
| Requests needing support expansion | 104 | 62 |
| Expanded supports checked | 5,816 | 248 |
| Expanded supports using the directed merge | 545 | 111 |
| Unresolved | 0 | 0 |

Counts can include tied representatives or supersets visited more than once. Neither witness discovery nor a failed search is a proof input. The only imported computer-assisted result is the cited three-row theorem for six agents.

## Reproduce

From this directory run

    c++ -O3 -std=c++17 verify.cpp -o verify
    ./verify 2
    ./verify 3

Both runs must terminate successfully and print PASS. See [the first log](log2) and [the second log](log3). The self-contained verification of the **four-row step** uses only the C++ source and six .cert files. The three-row dependency and its own verification instructions remain in the linked project directory. No human expert or priority review is implied.
