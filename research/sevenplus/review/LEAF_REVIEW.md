# Independent review of one cheap occurrence at six agents

12 December 2026 · Built-in Codex session sixclose

## Mathematical audit

**Verdict.** [The proof](../leaf/RESULT.md) passes for a common positive pair and for independent low prices in $[0,1/2]$ with high prices normalized to one. The latter statement includes deletion of free chores. Count the unique cheap occurrence of agent 5 after deferral. The preliminary arguments for common ratios up to two, uniform high rounds, deferred-item insertion and inventories of size at most twelve are those of the earlier supplement.

Write $g$ for the unique low item and $L$ for the other five agents. In the inventory without $g$, a deficient $D\subseteq L$ would give a deficient set $D\cup\{5\}$ when $g$ is restored. Its neighborhood grows by precisely one and its cardinality also grows by one. This invokes the earlier deficiency theorem on a set of size at least two. Thus we may assume a matching on $L$ without $g$.

In the remaining pool of $m$ items take a maximizer $R$ of $2|R|-|N(R)|$, choosing the empty set when possible. For every $D\subseteq H=L\setminus R$, comparison with $R\cup D$ gives at least $2|D|$ neighbors of $D$ outside $N(R)$. Hall for two copies per member of $H$ gives two disjoint matchings. Retain one and a matching on $R$. If fewer than six items are available outside $N(R)$ and the retained matching of $H$, then $|N(R)|\ge m+|R|-10$. At $m\ge11$ this excludes the empty maximizer, so $|N(R)|\le2|R|-1$. These are the stated terminal bounds. Otherwise remove the second matching padded to six, using empty labels first. Current and future batches add a minimum increment per owner. Agent 5 only gets high additions, so ordinary EFX for her persists, including when her pile starts empty.

The [terminal enumerator](../leaf/domain.hpp) is byte-identical to the one used for the five active rows in the earlier work. It retains a canonical representative by sorting degrees within $R,H$ and comparing mask counts under degree-preserving permutations. It tests the matching and doubled matching, with the latter only required on $H$ outside $N(R)$. It need not require exact maximality of the proposed $R$. Every canonical representative is paired with all $1+5+10+10=26$ permitted labels for $g$, so transporting $g$ by the same permutation is legitimate even if the representative has symmetries.

The virtual label 63, assigned to agent 5, gives every other observer a lower bound on the cost of that pile. Substituting $g$ preserves the owner's cost. For real labels with other recipients the sixth agent still receives every literal EFX test. Every endpoint check uses the same owners at both integer pairs $(0,1)$ and $(1,2)$. After rescaling the second pair by one half, each comparison depends affinely on the price of just one observer. Hence the endpoint proof covers the independent price range.

## Restoration audit

* For a positive terminal empty count $z$, every removed batch has all padding slots empty. Otherwise no empty item could have survived. Choosing a removed batch with largest $|H|$ ensures every other one needs at least $6-|H|$ empty items. Hence $z+2(6-|H|)>5$ permits ordinary EFX after that one batch. The inequality also explains why the choice of a largest set matters.
* The 35 zero-empty markers have four private copies of mask 16 in 30 cases and five in the other five. These copies were present at every earlier removal. Removing agent 4 from a maximizing set containing her saves at least four neighbors while losing only two in the size term. Every removed batch therefore has $4\in H$. If only agent 4 was active in each, protection for this agent suffices. Otherwise select one with $|H|\ge2$.
* The [restoration dispatcher](../leaf/restore.cpp) allows an exchange only when the terminal item is supported on $H$ and keeps the designated slot low when needed. This cannot displace $g$. A protected certificate for the changed terminal justifies every completion of the other slots. A placeholder $H$ assigned to its designated owner bounds each actual slot in exactly the same direction as the virtual label for $g$.
* In the [product recursion](../leaf/restore.hpp), padding positions go first. A prefix with as many remaining slots as live owners can therefore use designated placeholders. Other steps split on each admissible label of the next slot. The child weights divide the parent weight, and measured coverage sums to the product. Every cached assignment also passes a fresh test. Live placeholder slots are additional actual occurrences in the endpoint checks.
* All 107 postponed leaves have $z=3$ and $H=L$. Since every batch used at least one empty item, there were at most two batches. If there were two they both used a single empty item and hence both have $H=L$. Either batch can be selected. If either has a protected certificate the other can be appended. Otherwise the two sorted lists are among the postponed choices for this same marker. Repetitions of a list need only one representative but the pair test must allow a repeated batch. The program includes those pairs. No further batch remains, so the single and double tests may use ordinary EFX.

The deepest solver has space for 24 label coordinates including its extra position. Even the double-batch branch has a marker of length at most 13 with at least three zeros and twelve further items including at least two zeros. There can be at most 21 distinct labels in that branch. Other calls have at most 21 real items. All occurrence counts and subset indices fit the declared arrays. The proof only uses accepted assignments. Failure of a search path is handled by the next branch or triggers an error.

## Independent checks

I reran the earlier independent [Burnside counter](../../repair/verify/inactive_burnside.cpp). Its [output](../../repair/verify/inactive_burnside.log) counts fixed multisets via cycles of mask labels subject to Hall inequalities on each block. The count totals 23,783,132 orbits, with 1,959,562,282 labelled cases counting each fixed designation separately. I compared the current generator to this independent count on all 96 combinations of block size, length and empty count.

The [audit harness](leaf_audit.py) instruments the supplied searches in fresh temporary files. I reused their search algorithms and added a [separate endpoint implementation](leaf_literal.hpp) checking every accepted assignment item by item. It compares every actual deletion and each required hypothetical deletion to the minimum rival cost, including the owner's pile. Comparison totals count the equivalent six directed tests per minimum. Thus the verification includes every successful search, template and cached certificate used by the dispatch, while the domain and coverage arguments remain essential.

The [direct replay](leaf_direct.log) recovered the marker file in sorted order. Its 24,146,773 assignments account for 3,498,223,728 directed deletion endpoint tests and 1,734,026,256 unit tests. Its 23,768,323 virtual-label assignments and 378,450 concrete-label assignments leave exactly 6,584 of the 618,361,432 combinations for restoration. For no batch, the small-inventory case covers all but 506 markers. Ordinary assignments are verified on the longer ones.

The [restoration replay](leaf_restore.log) independently recomputes 41,447 eligible choices of $H$ and 5,739,806,275 raw ordered slot products before shortcuts. For each matched slot it counts all permitted submasks containing its owner. Each padding slot has one label for positive $z$ and all permitted submasks for zero $z$. The products include repetitions and make no assumption of disjoint masks. Templates and exchanges reduce the product mass to 34,489,661. I checked all 14,772,475 accepted restoration certificates, equivalent to 2,697,906,840 literal deletion comparisons and 811,469,880 unit comparisons. I also checked the additional 420 directed endpoint tests for the 35 sole-owner cases.

The instrumentation exported the sorted postponed batches. I verified the single empty slot and matching on all five ordinary agents independently by a subset reachability calculation. In marker order the seven resulting list sizes are $1,2,5,6,12,2,1$. They sum to 29. Counting unordered pairs with repetition within each marker gives $\sum k(k+1)/2=122$. The replay checks the corresponding combined allocations by literal deletion.

## Replay

From this directory run the following. The optional argument `-j 2` uses two processes per stage.

```sh
c++ -std=c++17 -O3 ../../repair/verify/inactive_burnside.cpp -o orbits
./orbits | cmp - ../../repair/verify/inactive_burnside.log
python3 -B leaf_audit.py direct
python3 -B leaf_audit.py restore
```

## SHA-256

```
12f6c9cfda331afa32390eabc73580da19050358174afa33aa1fdc884db9e2c2  ../../repair/verify/inactive_burnside.cpp
98c3bc3bba159b23933b2ec530e647ffaf0a02ceac31efbe7d2db762043ed9c2  ../../repair/verify/inactive_burnside.log
2af183a59337afad4e85e0740c150a3e42e3ef7d6ebaf1ae93034ed382e39697  ../leaf/RESULT.md
9942e6890c64701845312eb7f3445c1f175a9bd11bcf381a79308c99274994f6  ../leaf/direct.cpp
8c4b25629fc63f94a817e70966fb1e20df9400047f8b64ea8d73b154a1659c2c  ../leaf/proof.hpp
119c938495e33c103b79edcd1e3e914aeae848b1877527abcbefb9a238715361  ../leaf/domain.hpp
f7c82040d2b054ecb22e257ffaaf7c63f982b219db05626fb893fc57acb5969b  ../leaf/deep.hpp
9dd4e4128b743737eb9a9a535e1162c053bcb4bc9b2dcf93f33d5d528f92a7f5  ../leaf/flex.hpp
10dd35ac261eb153d9ccc02b465afe470edc3e15991304974fff3f68a972af7c  ../leaf/restore.cpp
f223ecb858116ccc5e3ba1fe980d1cc4359647f9198912869433086a1d9606b0  ../leaf/restore.hpp
8cb36a538a1ade6fc2d3cf34ad207714c2196e126106c40fdce08abc5302a7c9  ../leaf/markers
7abee2070aada6a45a7022e124db1b706aaa6591285dcdad182ec1672aef1f53  ../leaf/verified.log
3f9a5440bc73598441ca7740f80952c23c70b56bf2fa507e50e1dd491ce6773e  ../leaf/replay.py
e27e1de56604cdd867eac33b1460edfe5d6e3df618037d889e9f94befe3907af  leaf_audit.py
79643846d62169c770d80aa3a538b95a6b40c603955dcd432deb5c7da6fc9b6a  leaf_literal.hpp
97687be0289057924fd4dc77c1edef262f883fb6b86a3dad43d4358e1d81d066  leaf_direct.log
f66995c0bed7ba5da40aeb41ccb023f6d1ea4d8c4b81e4535331beeb201e9343  leaf_restore.log
```
