# Review of the failed mandatory-demand branch

12 December 2026 · Built-in Codex session paperfive

**Verdict.** The [finite lemma](../low/RESULT.md) passes. A single allocation works for every independent normalized low price in $[0,1/2]$ under the lemma's assumptions. This review treats those assumptions as inputs. It does not deduce them for unrestricted inventories or test the other branches of the fourteen-chore proof.

I reviewed the contraction and coverage argument, rebuilt [the supplied program](../low/check.cpp), and reproduced its [transcript](low_supplied.log). I wrote a separate implementation of the domain and arithmetic verification. It uses the supplied program for assignment suggestions and compares the full multiset of those inputs to a separately generated one. I did not independently rediscover the assignments. I also contributed the separate hand argument for exactly nine nonempty occurrences. There is no dependency on that argument in this finite check.

## Contraction

Write $s(S)=|N(S)|-|S|$. The neighborhood size is submodular, and subtracting the cardinality preserves submodularity. Two intersecting surplus-one sets have a surplus-one union by strict surplus on their intersection. Two disjoint surplus-one sets sharing any occurrence also have union of surplus at most one. Thus distinct maximal such blocks have disjoint agent sets and disjoint neighborhoods.

For a fixed subset $I$ of outside agents, fix its neighbors outside all block neighborhoods. In each block $B$ we may add a subset $J_B$ of its agents. The contribution of the block to the resulting surplus is
$$
 |(N(I)\cap N(B))\cup N(J_B)|-|J_B|.
$$
If $I$ meets the block neighborhood, a nonempty $J_B$ gives at least one by strict surplus, the empty choice also gives at least one, and taking $J_B=B$ gives exactly one. An untouched block has minimum contribution zero at the empty choice. These choices are independent. Thus the minimum surplus after adding any subset of the blocked agents is exactly the surplus $g$ in the virtual-item system. This system is itself a neighborhood system, so $g$ is submodular.

Every nonempty outside group has contracted surplus at least two. Otherwise one of its extensions would lie in a maximal surplus-one block. Failure of the mandatory test for an outside pair cannot be witnessed by a set containing neither member or only one. Consequently every such pair lies in an outside group of contracted surplus at most three.

## Domain

With no outside agents only the blocks need enumeration. When the full contracted surplus is at most three, taking all touched blocks along with the outside agents realizes this surplus. Their nonempty items cannot meet any other block. If all agents were in that group there would be at most nine nonempty items. This proves the separation used in branch 0. In branch 1 one outside agent and a single five-agent block would allow only six block items and one further distinct nonempty label, too few.

Suppose at least two agents remain outside and the full contracted surplus exceeds three. Suppose some outside agent lies in no surplus-two set. Take a witness containing her and each other agent in turn. Each new witness intersects the accumulated union in a set containing her, hence of surplus at least three. Submodularity bounds the final union’s surplus by three. This is impossible. The maximal contracted surplus-two groups therefore cover the outside agents and are disjoint by the intersecting-union argument. Sharing two columns would give two disjoint groups a union of surplus at most two, which contradicts maximality.

Begin with any group. For each further group adjoin a witness of surplus at most three meeting both it and the starting group, then add the whole group. The intersection in each addition has surplus at least two. The first addition increases surplus by at most one, and the second cannot increase it. With $t$ groups this bounds the full surplus by $t+1$, forcing at least three groups and at most three blocked agents. In particular the largest group has at most four agents, so its neighborhood fits the six-position array in the supplied code.

Sorting the projections within a block or within new columns of a group preserves coverage. Later incidences remain free to vary separately on equal projections. A virtual incidence lifts to any nonempty subset of that block's original occurrences. Untouched virtual columns still contribute the block's original occurrences to the fourteen-item inventory. This is why the nonempty count is the total contracted column count including those columns, plus the number of blocked agents.

## Independent verification

The [independent checker](low_check.cpp) used cuts of unit sequences to generate the integer partitions. For separated components it loops over the target nonempty inventory length. For the one-agent case it chooses subsets of permissible projected columns for the extra agent and fills the remaining length by that agent's private items.

For branch 2 it first enumerates the incidence system on **groups**, before assigning individual agents. Each column meeting multiple groups gives a clique on them, and no two such cliques can use the same edge. Enumerating all packings of these cliques, then filling each group's remaining quota by private columns, gives all possible group-level multisets. The verifier chooses each virtual position from this multiset or leaves it untouched. It orders ordinary columns by their first incident group and tries every ordering of the group-level masks within each class. It then chooses individual incidences subject to the size and degree bounds and the sorted first projections. To lift a virtual mask it assigns subsets of that mask separately to the block's physical columns and requires their union to be the whole mask. This reverses the incidence choice used in the supplied lift.

The independent filters count exact distinct labels and rows, test every proper row containment at the multiplicity of the larger row, and compute all 63 nonempty neighborhoods. They start with all fifteen pairs and eliminate every pair whose mandatory slot demand exceeds a neighborhood size. Only inventories with zero surviving pairs are retained.

An [adapter](low_emit.py) exposes the fourteen original masks and the fourteen proposed owners as a 28-byte record. The verifier prices each occurrence directly at $(0,1)$ and $(1,2)$, checks nonempty piles and tests each possible deletion against every rival including the owner herself. After dividing the second endpoint by two, each comparison is affine in the observing agent's own low price. The owners are unchanged. The verifier sorts and compares all fourteen-byte inventory keys in full, preserving multiplicity and original column order within each key. Descriptions across and within branches may repeat.

| Branch | Raw descriptions | Verified records | Deletion comparisons |
|---|---:|---:|---:|
| Separated | 42,043,110 | 14,257,358 | 2,395,236,144 |
| Single outside agent | 8,115,220 | 327,680 | 55,050,240 |
| Contracted groups | 9,300,614 | 38,116 | 6,403,488 |
| Total | 59,458,944 | 14,623,154 | 2,456,689,872 |

The [independent transcript](low_check.log) agrees on all counts, including 4,726,685 descriptions before the virtual-column lifts and all five length bins in each branch.

## Replay

Use fresh output paths in this directory with a C++17 compiler, Python 3 and a shell supporting pipefail.

```sh
set -e
set -o pipefail
c++ -std=c++17 -O3 ../low/check.cpp -o low_supplied
for b in 0 1 2
do
    ./low_supplied "$b"
done | diff -u low_supplied.log -
python3 -B low_emit.py > low_emit.cpp
c++ -std=c++17 -O3 -I../low low_emit.cpp -o low_emit
c++ -std=c++17 -O3 low_check.cpp -o low_check
for b in 0 1 2
do
    ./low_emit "$b" | ./low_check "$b"
done | diff -u low_check.log -
```

## SHA-256

```
1799f978afbbf070bd795722aac6acca08cddc6836cbedcae11b9872485f2735  ../low/RESULT.md
26b782f2a9087ff909a54502f3683aebf8f6920889f4507282e946a67a80d31c  ../low/domain.hpp
d2ed4c1f36b4d1da129e6c5335041d3b19e9ca59df8b88a2382a3472c0f5b215  ../low/check.cpp
4ae717d0506617f89276af8d8f97bff99f890a89a9e05fb8522c3f8ce6b1f6cc  ../low/verified.log
c980671e4206e3c43aa880f539aefb05d2f6e9683ff0bd6de97278d7eebc3686  low_emit.py
3b788ce16073d633a5e3cc931e3b1b4ae7f42e136ac346d793bffe16d7482217  low_check.cpp
611c68edf640929f88f24addab158e72721bb34c0a6c2e73f480397701ebd297  low_check.log
4ae717d0506617f89276af8d8f97bff99f890a89a9e05fb8522c3f8ce6b1f6cc  low_supplied.log
```
