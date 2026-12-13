# A single cheap occurrence

**Theorem.** Defer chores cheap to at least five of six agents. If some agent sees exactly one cheap occurrence among the remaining chores, complete EFX exists for a common positive pair. This also holds when every agent's high price is one and her low price is chosen independently in $[0,1/2]$, including zero. Every deletion counts.

Use the [previous supplement](../../repair/manuscript.tex) for common ratios through two, deferral, removing uniformly high rounds and small inventories. For other common ratios normalize the high price to one. Keep at most five empty masks. Number the agents from zero. Call the special agent 5 and her unique low occurrence $g$. Put it aside. The other five agents $L$ have a matching to distinct low chores or the [deficiency result](../../six_agents/struct/README.md) applies before setting $g$ aside. Indeed any deficient nonempty set in $L$ remains deficient after adjoining agent 5 and restoring $g$. That enlarged set has at least two members.

## The terminals

On the inventory without $g$, apply the [matching reduction for five active agents](../../repair/one/RESULT.md). Briefly, when at least eleven items remain, maximize $2|R|-|N(R)|$ over subsets of $L$, taking the empty set when the maximum is zero. The complement $H=L\setminus R$ has two disjoint matchings outside $N(R)$. Reserve one and a matching on $R$. If the pool outside $N(R)$ avoiding the reserved matching has size at least six, remove the other matching of $H$, padding it to six from that pool with empty items first. Repeat. A removed batch gives each owner a minimum item in her view. It has one low slot per member of $H$ and $6-|H|$ padding slots. Every item has mask contained in $H$ and the special agent sees every removed item as high.

Exactly the earlier terminal domain suffices. The [enumerator](domain.hpp) is unchanged. It includes every multiset of length 5 through 10 matching $L$. At lengths $m\ge11$ it takes a designated $R$ of size $2\le r\le5$ with
$$
 11\le m\le9+r,\qquad m+r-10\le |N(R)|\le2r-1,
$$
a matching of $L$ and two disjoint matchings of $H$ outside $N(R)$. Permutations of the first five agents within the two groups give 23,783,132 representatives in total. For each representative, all 26 masks containing bit five and having weight at most four are possible labels for $g$. Relabeling the ordinary inventory along with $g$ is legitimate since these choices are exhaustive.

Call a solution sufficient for restoration if it is EFX and protected for $L$. Protection means that subtracting the low price, even from an all-high pile, suffices against every rival. Batches cannot increase any owner's comparison gap. The special agent only gains high items, so ordinary EFX for her suffices, even if initially empty.

The [direct program](direct.cpp) first tries giving $g$ to agent 5 and making it low to everyone. Substituting its actual label preserves her cost and can only raise other observers' valuations of her pile. This proves all 26 cases on success. Otherwise test all 26 concrete labels, retaining each case without a certificate in the [marker list](markers). Every proposed assignment is checked at both normalized endpoints, represented by the integer pairs $(0,1)$ and $(1,2)$. There are 618,361,432 representative and label combinations, of which 6,584 require the following step.

## Choosing one removed batch

Each marker records the terminal followed by $g$, adding 48 to each mask to encode it as an ASCII character. If no batch was removed, ordinary EFX follows from the small-inventory theorem up to twelve items including $g$, or an explicit assignment checked on the 506 longer markers. Let $z$ count the terminal empty masks.

* If $z>0$ and a batch was removed, every padding item in every removed batch was empty. Choose a batch with **maximum** $|H|$. Thus $|H|>z$. If $z+2(6-|H|)>5$, no second batch could have been removed because it would need at least as many empty padding items. Ordinary EFX after adding the chosen batch suffices in that case. In particular, $z=5$ permits no removal.
* If $z=0$, each of the 35 markers contains at least three private occurrences of mask 16. At each earlier removal, dropping agent 4 from a maximizing set containing her would increase the objective, since her private items were still present. Thus $4\in H$ for every removal. If always $H=\{4\}$, the [restoration program](restore.cpp) supplies ordinary EFX with protection of agent 4. Every other agent sees only high additions. Otherwise select a batch with $4\in H$ and $|H|\ge2$.

## Covering all choices

Use placeholders of mask $H$ in matched slots assigned to their designated owners whenever possible. Their replacement by actual submasks containing the designated owner cannot hurt any required comparison. The program can also exchange a proposed item in a slot with a terminal occurrence supported in $H$, low to that slot's owner when the slot is matched. A protected solution for $L$ on the changed terminal then suffices. The changed batch has the same matching, and $g$ is never exchanged because it contains bit five.

For the remaining slot choices the [recursion](restore.hpp) takes their ordered product. At a prefix with only matched slots still free it may certify all choices by placeholders. Otherwise it branches on every available mask for the next position. A cached assignment must still pass a fresh check. The weight accumulated across prefixes and leaves must equal the full product. Every complete solution is checked by the [assignment validator](proof.hpp). In a view with pile sizes $n_j$ and high counts $h_j$, set $b=1$ for a nonempty all-high own pile in an ordinary test and $b=0$ otherwise. The tests against pile $j$ are
$$
 h_i-h_j\le b,\qquad h_i-h_j+n_i-n_j\le1+b .
$$
For empty owners ordinary EFX is vacuous. For protection always take $b=0$. These are the endpoint inequalities, so affinity proves them for the entire price interval.

**Two batches together.** The first check defers 107 ordered leaves. The program requires $z=3$ and $H=L$ at each. There are at most two batches, since each uses at least one empty item. If two were removed, both have $H=L$, so either can be selected. If either choice succeeds with protection, use it and append the other. Otherwise both batches occur on the deferred list of this same terminal. Sort the six labels in each deferred batch and ignore repetitions of identical lists. Check ordinary EFX for each single batch and for every unordered pair including repeat choices. All 29 singles and 122 pairs across seven markers pass. This exhausts the possibilities.

## Reproduction

Run `python3 -B replay.py -j 4` from this directory with Python 3.10 or later and C++17. The [transcript](verified.log) records the 16 terminal jobs, exact marker regeneration and six restoration jobs. No external solver is needed. The bounded search produces witnesses only. The proof depends on the domain argument, checked assignments and exhausting the cases for which the direct witnesses were insufficient. See the [independent review](../review/LEAF_REVIEW.md) for the verification scope.
