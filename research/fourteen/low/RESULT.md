# When every pair fails its mandatory demands

**Finite lemma.** Six agents face fourteen occurrences, at least ten with nonempty masks and at least eight distinct nonempty masks. All masks have size at most four. Assume strict surplus on every nonempty group, at least five distinct rows and no directed merge. For every pair $P$ some $S$ satisfies
$$
 |N(S)|<|S|+2|S\cap P|.
$$
Then a single complete assignment gives EFX for all independent low prices in $[0,1/2]$ with high prices one. A row is an agent's set of cheap occurrences, $N(S)$ the union for $S$. A directed merge can combine a row occurring $a$ times with a proper subset row if they differ in at most $a$ places.

## Contracting surplus-one sets

Write $s(S)=|N(S)|-|S|$. Maximal sets with $s=1$ are disjoint and have disjoint neighborhoods. Overlapping sets have surplus-one union by submodularity and strict surplus on their intersection. Disjoint sets sharing an occurrence likewise have surplus-one union. Call these maximal sets blocks, their union $L$, their complement $U$, and put $h=|U|$.

Replace each size-$b$ block's $b+1$ occurrences by one virtual item seen as cheap by every outside agent meeting these occurrences. Delete $L$. The new surplus on $I\subseteq U$ satisfies
$$
g(I)=\min_{J\subseteq L}s(I\cup J).
$$
Indeed a touched block contributes at least one to the neighborhood size less the number of included block members, by strict surplus if any members are included and the touch otherwise. Taking the whole block attains one. An untouched block contributes at least zero with equality for no members. Distinct blocks contribute separately.

Thus $g(I)\ge2$ on nonempty sets, since a set with surplus one cannot meet $U$. For each pair in $U$ there is a set containing both with contracted surplus at most three. The failed demand cannot be witnessed by a set containing just one of them, and projection can only reduce the surplus.

## Covering the domain

The [enumerator](domain.hpp) allows overlapping branches. Agent and occurrence relabelings preserve all conclusions.

**Branch 0.** If $U$ is empty take all blocks. Otherwise suppose $g(U)\le3$. Separate all blocks untouched by $U$. The remaining $d$ agents including all touched blocks have $d+1$ to $d+3$ nonempty occurrences by the minimizing rule. There must be a separate block since otherwise there are at most nine nonempty occurrences. Enumerate partitions of the separated population with $b+1$ nonempty items on each part of size $b$, and a residual group with the indicated counts or no residual group. Sort internal masks within each part. Occurrences cannot connect parts.

**Branch 1.** If $h=1$ take the blocks on the other five agents. One block allows at most six of its occurrences plus one private label, too few. For each partition into two or more blocks generate the internal projections as before. Give the last agent any subset of those occurrences respecting the mask bound, plus private copies consistent with ten to fourteen total nonempty occurrences.

**Branch 2.** Suppose $h\ge2$ and $g(U)>3$. Every agent in $U$ lies in a set with $g=2$. Otherwise fix an exception and unite the sets witnessing surplus at most three with every other agent. Each intersection contains the exception so has surplus at least three. Submodularity gives the contradiction $g(U)\le3$.

Maximal groups of contracted surplus two partition $U$ by submodularity. Two group neighborhoods share at most one item or their union has surplus at most two. Write $t$ for the number of groups. Then $g(U)\le t+1$. Start with one group and fix a member. For each other group adjoin a witness of surplus at most three containing the fixed member and one member of that group. This increases surplus by at most one. Then adjoin that whole group, which cannot increase surplus since it meets the union. Thus $t\ge3$ and $|L|\le3$.

Generate both partitions by nonincreasing part size. Start with one virtual column per block. Each group of size $b$ uses $b+2$ columns. Choose a subset of existing ones sharing at most one with each preceding group, and introduce the missing number of new ones. Assign nonempty subsets of the group to these columns. Sort only the newly introduced columns by those subsets. Every group member has contracted degree at least three. An ordinary column has at most four agents. At the end $h+4$ to $h+t+1$ columns are touched. The original nonempty count is the number of columns including untouched virtual ones plus $|L|$. For each virtual incidence choose any nonempty subset of that block's original occurrences, discarding masks exceeding size four. This includes every lift even when the projection had ties.

## Exact checks

Final filters enforce the distinct-mask threshold, degrees, row count, directed-merge rule and strict surplus. Mark each agent in a surplus-one set and each pair lying in some set of surplus at most three. Among unmarked agents require each pair to be marked. This is exactly the failed-demand condition.

The [program](check.cpp) tries two triples and four pairs or a quadruple and five pairs. Proposal search need not be exhaustive because any unsolved record fails the run. It separately verifies a disjoint partition and every deletion against all six piles including self on identical owners at integer pairs $(0,1)$ and $(1,2)$. Rescaling the second pair by one half gives the full interval by affinity in the observer's price. Records may have multiple descriptions.

| Branch | Before final filters | Assignments | Endpoint inequalities |
|---|---:|---:|---:|
| Separated | 42,043,110 | 14,257,358 | 2,395,236,144 |
| One outside agent | 8,115,220 | 327,680 | 55,050,240 |
| Contracted groups | 9,300,614 | 38,116 | 6,403,488 |

Reproduce the [transcript](verified.log) with a C++17 compiler.

~~~sh
c++ -std=c++17 -O3 check.cpp -o check
for branch in 0 1 2; do ./check "$branch" || exit 1; done
~~~

