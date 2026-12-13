# Audit of the one-inactive-agent reduction

12 December 2026 · Built-in Codex session sixstruct

**Verdict.** I found no outstanding gap in the one-inactive-agent reduction, [the terminal-domain generator](../one/domain.hpp), the supplied endpoint validation or the exceptional-terminal restoration logic. A separate fixed-point count gives 23,783,132 orbits and 1,959,562,282 labelled cases summed over the 16 parameter pairs. Here the designated group occupies specified bits. Counts do not multiply by the number of alternative designations of that group. The verified reduction uses protection on active agents where the proof requires it. It does not imply that arbitrary ordinary EFX allocations can be extended by a batch.

**Role.** I wrote the independent orbit count, exercised the supplied generator, compared literal deletions with the endpoint validator and checked the production code and logs. I did not independently regenerate the full allocation searches. I contributed to the earlier Hall-deficiency theorem used to reduce the input cases. Its separate review covers that earlier theorem.

## Terminal reduction

Let $L$ be the five active agents and $N(S)$ their incident low occurrences. After deferring items low to at least five agents, the masks are $0,1,\ldots,30$ on $L$. The sixth agent is high on all remaining items. If $L$ cannot be matched to low occurrences, the earlier theorem on Hall-deficient groups of size at least two applies, since each member of $L$ is active. Removing six empty masks at a time preserves the matching and is reversible by one high item per pile. The remaining inventory has at least five items and at most five empty masks.

For $m\ge11$ maximize $2|R|-|N(R)|$ on $R\subseteq L$, taking the empty set if the maximum is zero. Put $H=L\setminus R$, $r=|R|$, $e=|N(R)|-r$. For each $D\subseteq H$ compare $R$ with $R\cup D$ to obtain
$$
|N(D)\setminus N(R)|\ge2|D|.
$$
Hall's condition for two copies of every member of $H$ holds outside $N(R)$. A subset of the copies has size at most twice the size of its support and the same neighborhood. Keep one such matching and reserve the second for removal. Match $R$ into $N(R)$ using a restriction of the existing matching. The reserved items are disjoint.

Outside $N(R)$ and the retained matching of $H$ there are $m-5-e$ items. If $e\le m-11$, at least six are available. Use the second matching and fill to six, taking empty masks first. This batch is low only to agents in $H$, each of whom receives a low item. Every owner receives an increment no costlier in her own view than any rival increment. Thus if the smaller instance protects the five active owners under hypothetical unit deletion and gives ordinary EFX to the inactive owner, those properties persist. The latter owner sees all items high, including new items. Each step keeps a matching on $L$.

If this removal cannot proceed, then $e\ge m-10$. The maximizing set must be nonempty and have positive deficit, whence
$$
m+r-10\le |N(R)|\le2r-1,\qquad 11\le m\le9+r.
$$
Thus $r=2,3,4,5$. The generator keeps the two matching conditions and these size bounds. It need not test maximality of $R$ because including other admissible lists only enlarges the checked domain. All sizes five through ten are handled by the $r=0$ convention with an ordinary matching on $L$.

Every removed batch has at least one padding slot. If the terminal empty count $z$ is positive and a batch was removed immediately before reaching that terminal, all $6-|H|$ padding slots were filled with empty masks, so $z+6-|H|\le5$. In particular $z=5$ cannot occur after removal. For $z=0$ any padding masks must be supported on $H$. A member of an earlier maximizing $R$ cannot have three or more private occurrences in the terminal, since dropping that member from $R$ in the preceding instance would strictly increase the objective.

## Domain and orbits

Use the low $r$ bits for $R$ and the remaining bits for $H$. For each fixed $r,m$, first list the occurrences touching $R$, then the others, sorting masks within each block. In the supplied generator the second block starts at zero and increments by $2^r$, exactly the masks disjoint from $R$. The first block excludes those masks. Its loop over block sizes is precisely the terminal interval above. The special $r=0$ branch lists all masks 0 through 30. The maximum depth is fourteen. The bit for subset $S$ of $L$ in the matching array denotes the possibility of matching $S$. The update from the old word keeps old matches and adds any one eligible new member. Every shift uses the old word, so one item cannot participate twice. At a leaf the code independently tests Hall's doubled requirement on $H$ for $r>0$. When $r=5$ that requirement is vacuous.

The permutation group preserves $R$ and $H$ separately. Sorting degrees in each block makes the degree vector unique. The remaining allowed relabellings stabilize that vector. The lexicographically maximal count tuple on masks 1 through 30 in each stabilizer orbit is unique as an inventory, even with automorphisms. The empty count is invariant. Thus each checked labelled orbit contributes one representative.

I wrote [a separate C++17 counter](inactive_burnside.cpp) with no dependency on the generator. For $r>0$, partition nonempty labels according to whether they touch $R$. The first part must match $R$ once, the second must match $H$ twice. These demands are sufficient because the two parts are disjoint. For $r=0$ use one group of five with demand one.

For a group permutation, a fixed multiset has equal counts on every cycle of labels. I enumerated multisets of whole cycles while maintaining deficits of the Hall inequalities for all nonempty subsets of each target group. A demand $d$ on a group subset $S$ requires $d|S|$ incident occurrences. A deficit exceeding the remaining item budget is impossible. Once every inequality holds, the suffix counts follow from multiplying the geometric series $1/(1-x^j)$ for each still-available cycle of size $j$. This includes repetitions of the most recently taken cycle. The two polynomials for the two disjoint label families combine by convolution at the specified size ranges. Empty multiplicity $z$ is supplied separately.

Permutations with the same cycle shapes in the two groups are conjugate within the group product and give identical fixed counts. The identity gives the labelled count. Averaging the fixed counts over all permutations gives the number of orbits by Burnside's lemma. The [independent output](inactive_burnside.log) records the parameter pair $r,m$ followed by six orbit counts indexed by $z=0,\ldots,5$. I used [a second harness](inactive_domain.cpp) to tally the supplied generator without running its allocation search.

The [generator transcript](inactive_domain.log) matches all 96 orbit counts exactly.

## Assignment validation

I inspected [the terminal dispatch](../one/direct.cpp) and [the endpoint validator](../one/proof.hpp). At low and high costs $(0,1)$ and $(1,2)$ the pile costs are the high count $D$ and high count plus length $D+n$, respectively. For an owner with any low item, the cheapest deletion subtracts zero and one respectively. If a nonempty pile is all high, the corresponding deletions subtract one and two. The code's extra allowance of one in both tests is therefore correct for precisely those ordinary comparisons. Empty owners need no deletion. Unit protection always uses the first pair of allowances, including when the owner holds no low items. Interpolation after normalization to high cost one works independently for every observer up to low cost one half.

I compared the implementation with [a literal-deletion test](inactive_endpoints.cpp). It checks all lists of zero to two masks in the reduced alphabet and every ownership vector, with and without unit protection. It also varies every active set and live subset, including virtual mask 31, using a fixed seed and both cyclic and random owners. The [test log](inactive_endpoints.log) records 46,112 agreements on acceptance and 130,860 agreements on rejection, with no discrepancy.

The terminal logs contain 23,783,132 keys. Of these 2,080 were marked after the search for active protection. The 45 marked lists of length at least 13 have direct ordinary certificates. For shorter marked lists ordinary existence without a batch follows from the at-most-twelve theorem used in the earlier Hall reduction. Ordinary EFX alone suffices to restore identical all-high rounds. The terminal logs give 23,781,097 checked certificates, 3,166,528,488 endpoint deletion comparisons counted by occurrence and 1,426,863,120 endpoint unit comparisons.

## Repair of exceptional terminals

I compared the sorted marker outputs of the 16 terminal jobs to the list used for repair. All 1,903 entries with $z<5$ agree. The [independent count](inactive_markers.py) gives the histogram $15,15,15,1221,637$ for $z=0,1,2,3,4$. The [marker log](inactive_markers.log) records 8,818 active-set cases comprising 1,878,374,775 raw products of ordered slot labels before any restoration shortcuts.

* For $z>0$ consider any one removed batch. Since the empty count never increases during removal, its padding consists entirely of empty masks, and $|H|>z$. If the selected batch restores the empty count to five, no other batch could have been removed. Each would have required at least one further empty item. This is the only situation where ordinary EFX can replace active protection in the joint slot search.
* For $z=0$ each of the 15 marked lists has at least three occurrences of the private label 16. Every earlier inventory contained these same occurrences. Any maximizing $R$ must exclude agent 4 because removing her would save at least three neighbors at a loss of just two in the objective. Thus every removed batch has active set containing agent 4. If all such sets are exactly $\{4\}$, ordinary EFX with unit protection for agent 4 is sufficient. The implementation directly checks those endpoint prices for agent 4. Otherwise choose any removed batch with another active member. It has at least two active slots and at most four empty slots. Active protection on the repaired instance suffices to restore all the others, in any order.
* Each chosen batch has one position for every $i\in H$, with a label containing $i$ and contained in $H$. Remaining positions permit any subset of $H$ in the $z=0$ case, subject to the reduced alphabet. The positions are ordered and independent. This overcounts batches but preserves coverage. An active position can be replaced in a certificate by the full label $H$, possibly the virtual label 31, if the placeholder goes to the designated agent. The actual label then keeps that owner's price and weakly increases every comparison cost to the other observers.
* A successful single-item exchange certifies every choice of the other slots. Put the incoming item in the terminal list and put the displaced terminal item into its batch slot. Its mask is contained in $H$ and it is low to the designated agent if the slot was active. Thus the modified batch remains a valid extension of the protected modified terminal. If all labels for one slot are eliminated, no joint choice remains untreated.
* The remaining product is traversed with padding positions first. At a prefix with only designated positions left, there is one pending slot for each bit of the live set. The full-mask placeholder test therefore applies to all refinements of that prefix. Otherwise fixing any next label partitions the product into disjoint children of equal size. The recursion checks divisibility and total weight, and at individual leaves the weight is one.

I compared the earlier pilot logic with [the production dispatcher](../one/restore.cpp) and [its recursive search](../one/restore.hpp). The ordinary shortcut is now applied to an entire subtree only when $z>0$ and $z+6-|H|=5$, which is sound because the padding is then fixed. The assignment cache is cleared for each product and populated only by complete assignments. A cache hit must pass the endpoint validator anew on the actual items, as must every fresh assignment. The production implementation rejects any unresolved leaf. The pilot printed failures and by itself could not certify success through its exit status.

The deep solver uses up to 18 coordinates. For $m\le10$, even six new positions give at most 16 distinct masks. At a longer terminal the initial distinct count is at most $(2r-1)+2^{5-r}\le11$, counting every possible mask outside $N(R)$ including zero. Adding six slots uses at most 17 distinct masks. Thus there is room for the reserved extra coordinate in both cases. Integer ranges also suffice for all lengths, costs, masks and products. The direct endpoint tests and coverage are decisive. The search heuristics need no proof of completeness.

## Production cross-check

The four [final production summaries](inactive_restore.log) cover 476, 476, 476 and 475 marked entries. I independently derived the number of eligible sets $H$ on each shard. All four counts agree. The 8,818 cases include 8,348 solved at once by a full placeholder assignment and 47 with a whole slot eliminated by exchanges. The remaining 423 products contain 25,065,371 choices after exchanges, covered by 375,213 prefix certificates and 11,774,836 individual leaves. The ordinary shortcut covers 8,173,328 choices. Of the individual leaves, 32,333 required a fresh assignment. In aggregate, templates, successful exchanges, prefix assignments, leaves and singleton-set checks account for exactly $8{,}348+10{,}672+375{,}213+11{,}774{,}836+15=12{,}169{,}084$ validations. All four production standard-output files were empty as required. I compared the generated [markers](../one/markers) byte for byte with the sorted terminal outputs.

## Reproduction

From this directory with a C++17 compiler and Python 3, run the following. The alphabet count and endpoint comparison are self-contained apart from the included sources. The marker script reads the stored four production summaries by default. Four paths to fresh restore logs may be appended in shard order.

    c++ -std=c++17 -O3 inactive_burnside.cpp -o inactive_burnside
    ./inactive_burnside | cmp - inactive_burnside.log
    c++ -std=c++17 -O3 inactive_domain.cpp -o inactive_domain
    ./inactive_domain | cmp - inactive_domain.log
    sed '$d' inactive_burnside.log | cmp - inactive_domain.log
    c++ -std=c++17 -O3 inactive_endpoints.cpp -o inactive_endpoints
    ./inactive_endpoints | cmp - inactive_endpoints.log
    python3 -B inactive_markers.py ../one/markers | cmp - inactive_markers.log

## Reviewed SHA-256 values

```
119c938495e33c103b79edcd1e3e914aeae848b1877527abcbefb9a238715361  ../one/domain.hpp
6935857003b74af92c35c464215a6097f9e202bd23d804c392c25b9b1590aa2e  ../one/direct.cpp
701264cdf1dea2efba5dc46980df672f52d7ddc360aa80694d43ddf5d8062eb6  ../one/proof.hpp
946231fcbc4c79c99d63cb03cc63176a5d2a735cf0de6cad5aeed3bf4e38628d  ../one/restore.cpp
f002f008510d5a68f6a3f01a134a696bde5d955833a17d7d67918ef924cf0f3e  ../one/restore.hpp
e8fb70e0219184f3b1772cfe54538711bcc9548ca89c3a030d51816f37301528  ../one/deep.hpp
9dd4e4128b743737eb9a9a535e1162c053bcb4bc9b2dcf93f33d5d528f92a7f5  ../one/flex.hpp
12cce084de76efaa89b1a87a9f881313f59a3dac999b580e6183783b05233f7d  ../one/markers
12f6c9cfda331afa32390eabc73580da19050358174afa33aa1fdc884db9e2c2  inactive_burnside.cpp
5d05f2636e428d3de83859fbd47712e58ab10a3679b8678962991db072cceb1a  inactive_domain.cpp
df3e0ba2a7e4d4803a8f777034a4e5af4e6b28ceef8364302e77e5efd92b00b5  inactive_endpoints.cpp
f3aae7ac413bd797121dd364cacc3fbec00ed573741766efd6ce5a96c70e48f9  inactive_markers.py
98c3bc3bba159b23933b2ec530e647ffaf0a02ceac31efbe7d2db762043ed9c2  inactive_burnside.log
4483aa67853503ded5548e193dad17a501da0bccae91ffa4170c2ac7abb26328  inactive_domain.log
af408e5fa981093a02eb7ce77c2cbba8fce5a2da0bc6e729d7d1d7136bd16d2e  inactive_endpoints.log
6a1d95fda7fc4aeb2031ec5d93093acae73ca24a9eabf9ea8f6e902e28e3aaca  inactive_markers.log
b67531df45b3895a4ed7bc475200b56d7879f147bdce719acfa3cce39142c957  inactive_restore.log
```
