# Independent review of the five-agent common-pair certificates

12 December 2026 · Built-in Codex review session independent2111

**Verdict.** I found no gap in the computational proof of EFX existence for five agents with a repeated cost row, arbitrary counts and a common positive pair. I independently checked the mathematical reduction and the two tables below. My checker uses only these text files as input. It classifies full rounds by presence or absence for each nonempty mask and checks all labelled residue vectors.

This review does not cover five distinct rows, efficiency, unequal ratios, arbitrary costs for a specified fifth agent, priority, other programs or a manuscript. No human specialist reviewed the result as part of this check.

| Input | SHA-256 |
|---|---|
| [projected.txt](../projected.txt) | `4e6de3d2af6f3a40e21a9b2660c0627db90e2752bb008c5e16a7db24d6659364` |
| [direct.txt](../direct.txt) | `46f3cff0d61d3a54bf8f45e9d3a24802d7291f4e84dedf781d97d4bba5bb1292` |

## Reduction

Normalize the pair to $1,r$ with $r\ge1$. Write $m=5q+s$ with $0\le s<5$. For $r\le2$, let the first $s$ agents pick once, then run $q$ complete rounds in the same order. Pick a cheapest remaining item at each turn. For two agents making the same number of picks, the earlier one pays no more for her pile than she would for the other's, by pairing corresponding turns. For the later one, each pick except the last costs no more than the preceding agent's next pick. The last costs at most two and the other agent's unmatched first pick costs at least one. Thus any deletion suffices. For an agent with an initial pick comparing herself to one without, the initial pick costs least among her own picks, and all full-round picks compare favorably. In the opposite direction, the unmatched final pick is paid for by the other's initial pick and first full-round pick. Zero full rounds cause no difficulty.

Remove all items cheap to at least four agents. To restore one item, identify four agents who see it as cheap and let each point to an owner of a cheapest pile. A cycle, including a self-loop, allows reassignment to those cheapest piles followed by appending the item to one cycle member. Removing any item there leaves a cost at most the old minimum. If there is no cycle, all paths terminate at the excluded agent. Append to that agent's pile. Keep the assignment if she accepts. If she rejects, give her a cheapest pile in the new partition. That pile is unchanged because the enlarged pile cannot be her cheapest. Follow the old path from its displaced owner to the excluded agent, giving each agent its designated pile. The last agent receives the enlarged pile whose old price was minimal for that agent. All other owners face the same collection of comparison piles except that one grew. This handles ties, empty piles and repeated insertions.

Write rows $A,A,B,C,D$ with bit values $1,2,4,8$ for $A,B,C,D$. After removal the possible cheap sets are exactly masks $0,1,2,3,4,5,6,8,9,10,12,14$. Equal rows among $B,C,D$ are allowed. Omitting any singleton leaves three projected rows with cheap masks $0$ through $6$ because at most three of the five agents find any residual item cheap.

## Witness verification

Each key consists of the inventory and a protection set $F$. For both endpoints the checker evaluates the cost after each possible actual item deletion against all five piles. For a protected row it also subtracts a hypothetical unit item. At a finite endpoint $p/q$ the low and high costs are $q,p$. At $1/0$ they are $0,1$, computing the coefficient of $r$. Every fixed comparison is affine. The checker requires the same owner assignments at both endpoints of each record and merges overlapping or touching intervals by exact cross products.

* A direct record assigns piles in order to $A,A,B,C,D$.
* For a projected record, each of the five piles in turn must be removable from the matching. The checker enumerates permutations of $A,A,B,C$ on the remaining four piles. The reserved pile is always included in comparisons. A different matching may be used for each reservation. Restore any permitted projected rounds, and realize the projected items with arbitrary consistent original labels. The omitted singleton may now choose a cheapest pile. The corresponding matching leaves all four other agents EFX.

A round of mask $j$ adds one item to each pile. Under any remaining observer all piles increase equally. If $j\subseteq F$, deletion of a newly cheap item is justified by the extra unit comparison. A new expensive deletion is at least as helpful as an old deletion. For an initially empty pile it leaves no more than the total common increment. The argument holds for any number of such rounds. For projected residues totalling at most five items with only mask-zero rounds, give at most one residual item to each pile and then add the expensive rounds.

## Coverage

For each mask write its multiplicity $d+5k$ with $0\le d<5$. The checker requires each certificate count to be at most nine, or at most four for mask zero. For the nonzero masks it records which coordinates need $k\ge1$. It insists that **every** supported coordinate be a subset of $F$, even when the record already uses a full round there. Thus eligibility is sufficient for all positive quotient magnitudes at once. Mask zero is always extendible, including when a nonzero mask projects to zero.

For each of the three singleton omissions, original masks with the same projected image merge. Their new residual is the sum of their residues modulo five. Their new quotient is positive exactly when any summand has positive quotient or the sum of residues is at least five. The checker uses both sources of positivity. It expands the two projected and six full relabellings of the singleton bits, then enumerates labelled input vectors without symmetry reduction.

| Check | Count |
|---|---:|
| Projected records / keys covering $[2,\infty)$ | 75,489 / 75,178 |
| Direct records / keys covering $[2,\infty)$ | 1,083 / 963 |
| Actual deletion tests / protected tests | 35,413,870 / 9,872,750 |
| Successful reserved-pile matchings | 377,445 |
| Projected residues admitting all 64 support choices | 77,081 / 78,125 |
| Original labelled residues with one such projection | 244,111,755 |
| Original labelled residues requiring explicit support checks | 28,870 |
| Explicit support checks resolved by projection | 59,100,182 |
| Explicit support checks resolved by direct records | 25,578 |
| Missing support classes | 0 |

Together these cover $5^{12}2^{11}=500{,}000{,}000{,}000$ labelled classes and unbounded inventories. The direct count describes how this checker distributes the proof among available records. It does not assert a lower bound on how many records are needed.

## Reproduction and adversarial checks

From this directory, with a C++17 compiler and Python 3, run

```sh
c++ -O3 -std=c++17 -Wall -Wextra -pedantic support.cpp -o support
./support ../projected.txt ../direct.txt > replay.log && cmp replay.log verified.log
python3 -B controls.py > mutations.log && cmp mutations.log controls.log
```

The [checker](support.cpp) produced [this report](verified.log). The [negative controls](controls.py) rejected malformed fields, an impossible mask, reversed endpoints, false protection and incorrect direct owners. Removing the first direct record exposed nine missing classes. Replacing that record by two closed intervals leaving a hole between $9/4$ and $5/2$ exposed the same nine missing classes. See [control output](controls.log).

