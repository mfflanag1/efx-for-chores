# A cheap triple and a sparse complement at fourteen chores

**Lemma.** Let six agents divide fourteen additive chores. The high price is one and each low price is independently in $[0,1/2]$. Partition the agents into nonempty groups $H,L$ with $|L|=k\le5$. Suppose $H$ can take disjoint piles cheap to their respective owners, one triple and the rest pairs, consisting entirely of items high for all of $L$. Write $N(L)$ for the set of occurrences cheap for at least one member of $L$. Assume

* $k+1\le |N(L)|\le k+3$ and each member of $L$ has at least two cheap occurrences,
* the $k$ cheap rows on $L$ include at least $k-1$ distinct rows,
* if a row repeated twice on $L$ is cheap on all of $N(L)$, every other row on $L$ misses at least three occurrences of $N(L)$.

Then a single complete EFX allocation works for these prices, including free deletions. Common prices $1,r$ with $r\ge2$ are covered by rescaling. In particular the assumptions on $L$ hold in a reduced instance under strict surplus, at least five distinct rows overall and no directed merge whenever $|N(L)|\le k+3$. Indeed a repeated row cheap on the whole neighborhood could absorb a row missing only one or two of these items.

The constructions adapt the [five-empty-item lemma](../tiny/RESULT.md) to the projected inventory. The last case uses a circular ordering to find two disjoint triples.

## Available items and comparisons

Project masks onto $L$, calling an item empty if it is high to every member of $L$. Put $s=|N(L)|-k$. After setting aside the piles of $H$ we have $2k+1$ items, of which $k+s$ are nonempty. We may shorten the triple in $H$ to a cheap pair, releasing one further empty item for $L$. These are the only two choices needed.

Each pile constructed for $L$ has size at least two and costs its owner at most two after any deletion. Thus agents of $L$ can compare to every pile of $H$, and each member of $H$ can compare to every pile of size at least two. It remains to check internal comparisons in $L$.

Write $x$ for the observer's low price. Any pair costs at most one after deletion. A triple with at least two own cheap items costs at most $1+x$ after deletion. A cheap quadruple costs $3x\le1+x$ after deletion. Any pile of length at least two containing a high item in the observer's view costs at least $1+x$. A cheap triple also compares successfully against any pair, since deletion leaves $2x$.

## One or two extra nonempty occurrences

If $s=1$, keep the triple in $H$. Give one member of $L$ two cheap items and an empty item. Pair each of the remaining $k-1$ nonempty items with one empty item. Every pile in $L$ contains a high item for every observer there.

For $s\ge2$ and $k\ge2$ there are two rows supporting disjoint cheap pairs. Otherwise every two rows have union of size at most three, by Hall applied to two copies of each row. Fixing a row of size $a$ then gives $a\in\{2,3\}$ and union size at most $a+(k-1)(3-a)\le k+1$, a contradiction. For $k=1$ only $s=1,2$ are possible and in the second case we keep the triple in $H$ and assign the remaining three cheap items to the sole member of $L$.

If $s=2$ and $k\ge2$, release one item from the triple in $H$. Give the two owners their disjoint cheap pairs, each with an empty item added. Pair the remaining $k-2$ nonempty items individually with the remaining empties.

## Three extra nonempty occurrences

Here $k\ge2$. Except for one stated case, release one item from the triple in $H$. This leaves $k+3$ nonempty items and $k-1$ empties. Rows below are sets of cheap occurrences.

**A maximal row of size at least four occurring once.** Choose such a row under inclusion. For each other agent in $L$ select one occurrence in this row but absent from that agent's row. The union of the choices has size at most $k-1\le4$. Pad it within the chosen row to four items and assign them to its owner. Pair the remaining $k-1$ nonempty items individually with the empty items. Every pair owner sees a high item in the quadruple, so the comparison bounds apply.

**All rows of size at most three.** Take two disjoint cheap pairs for owners $p,q$ as above. Add an empty item to the pair of $p$. For $q$ add one of the $k-1$ unused nonempty items so that every other agent of $L$ sees a high item in this triple. Each other row can rule out at most one addition, and $p$ rules out none since her row contains her own disjoint pair and has size at most three. At most $k-2$ choices are ruled out. Pair the remaining $k-2$ nonempty items with the remaining empties.

**A repeated maximal row $T$ of size at least four.** The preceding cases leave exactly two copies of $T$. Every row containing an occurrence outside $T$ has size at most three. A larger such row would extend to a different maximal row of size at least four, necessarily occurring once.

If an occurrence outside $T$ exists among the nonempty items, choose it for an agent $q$ finding it cheap, along with one more cheap item for her. For $p$ use a copy of $T$, which has at least two items remaining for a disjoint cheap pair. Use the previous triple construction. Only agents with the chosen outside occurrence can rule out an addition to the pair of $q$. Their rows have size at most three and neither copy of $T$ can rule out an addition.

Finally suppose $T$ contains all $k+3$ nonempty occurrences. For $k=2$ keep the triple in $H$ and give the two members of $L$ a cheap pair and a cheap triple. Otherwise $3\le k\le5$. The other $k-2$ rows each have size at most $k$ by the last hypothesis. Of the triples of nonempty items, at least
$$
\binom{k+3}{3}-(k-2)\binom{k}{3}
$$
contain a high item for every one of these other rows. For $k=3,4,5$ these lower bounds are respectively $19,27,26$, exceeding $\binom{k+2}{2}=10,15,21$.

Any such family larger than $\binom{k+2}{2}$ contains two disjoint triples. To see this, if all triples intersect pairwise, at most three appear consecutively in any circular ordering of the $k+3\ge6$ occurrences. Fix one such interval if present. All other starts are at offsets $-2,-1,1,2$, and the intervals starting at $-2,1$ are disjoint, as are those starting at $-1,2$. Averaging over circular orders gives the bound $3\binom{k+3}{3}/(k+3)=\binom{k+2}{2}$.

Give the two disjoint triples to the two owners of $T$. Pair each of the $k-3$ remaining nonempty items with an empty item, and pair the last two empty items together. Give these pairs to the other $k-2$ members of $L$. Each such agent sees a high item in each rival pile. This proves the lemma. $\square$

The proof needs no exhaustive search. Its only use of the directed-merge hypothesis is for the repeated row covering the entire neighborhood in the last case.

## Optional exact cross-check

The [checker](check.cpp) independently enumerates the projected mask multisets satisfying the lemma. It orders agents by nondecreasing cheap count and retains tied orders. It first searches partitions into pairs and one triple. After shortening the triple in $H$, the alternative partitions are pairs with one quadruple or two triples. For each solution it checks every actual deletion against every local pile and the outside lower bound of two high items at the integer price pairs $(0,1)$ and $(1,2)$. The comparisons hold for all intermediate normalized prices by linearity.

The [transcript](verified.log) reports 1,948,786 admissible records with 213,853,864 local comparisons. The checker kept the original triple on 1,946,860 records and shortened it on 1,926. All passed. For replay from this folder run

```sh
c++ -O3 -std=c++17 check.cpp -o check
./check
```
