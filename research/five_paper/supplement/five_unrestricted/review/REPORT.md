# Independent proof and certificate review for five agents

12 December 2026 · Built-in Codex session independent2111

**Verdict.** I found no gap in the proposed existence proof for five additive agents with a common strictly positive cost pair, including all five rows distinct, every real ratio and arbitrarily many chores. The finite check below depends on the previously checked [distance-one corollary](../../five_agent_2111/review/NOTE.md) and its [underlying certificates](../../five_agent_2111/review/REPORT.md). The conclusion concerns EFX without any efficiency requirement. It makes no assertion about independently chosen cost pairs, more than five agents, priority or human specialist endorsement.

I wrote [audit.cpp](audit.cpp) independently from the mathematical description and file format. It reads the nine inputs listed below. It does not invoke or import a solver, generator, other checker or search library. I reviewed the argument that passes from these inputs to arbitrary instances. This report does not review a publication manuscript or the separate implementation of an allocator.

## Mathematical review

### Normalization and minimal separating families

Use the earlier small-ratio proof for $1\le r\le2$. For $r\ge2$ delete chores cheap to at least four agents and restore them last by minimum insertion. The original all-removals definition matters during insertion. If any two rows on the residual instance differ on at most one item, the earlier corollary applies. We may therefore assume pairwise distances of at least two. Remove complete rounds of five items expensive to everybody, leaving at most four such items. The removals do not affect pairwise distances. One such round adds $r$ to every pile in every view, so it preserves EFX even without a protected comparison. In particular, a newly expensive removal is as helpful as any old deletion. An initially empty pile poses no problem.

Choose an inclusion-minimal submultiset retaining distances at least two. For each included item, deleting that copy must lower some distance from two to one. Thus it distinguishes the endpoints of some edge in the graph of pairs at distance exactly two. In a spanning forest of this graph, the endpoints are joined by a path. If their bits differ on this item, some adjacent pair on the path differs on it as well. Every forest edge accounts for exactly two differing item copies, and there are at most four edges. The family has at most eight items. No item of mask zero can occur in it. The argument works with disconnected graphs and repeated items.

### Removing and restoring batches

A batch is five items. Let $U$ be the union of its cheap sets. If all members of $U$ can receive distinct cheap items, give the remaining agents the remaining items bijectively. For every observer the cost of her own assigned item is at most the cost of any item assigned in this batch. Outside $U$ all items cost $r$ to the observer. A pile with $c_i(P_i)-1\le c_i(P_j)$ for all $j$ therefore keeps this inequality after appending the batch. Because each item costs at least one, this implies all actual deletion inequalities. The same argument works successively for an arbitrary number of such batches. The increments need not be equal across piles.

After selecting the minimal family, remove any such batches from the rest until none remains. Denote the remainder by $R$. If $|R|\ge5$ and the union of its cheap sets has a matching into $R$, complete those matched items to five arbitrarily. The resulting batch has the same union and can be removed, a contradiction. Hence Hall's theorem gives a set of $k$ active agents incident to at most $k-1$ items. Remove all these incident items for the purpose of bounding $|R|$. The smaller multiset still admits no removable batch, and its active union has lost at least $k$ agents. Repeat while its size is at least five. This process must eventually leave at most four items because there were at most four mask-zero items. Each step deletes at most $k-1$ items and the sum of the $k$ is at most five. As soon as one step is needed, at most four items are deleted in total. Thus $|R|\le8$.

### Handling exceptions and permutations

First put together the minimal family and $R$. Relabel all agents jointly to put the minimal family in a listed orbit representative. The table of remainders is labelled, so the same permutation acts on $R$ without losing its entry. Equal-mask labels may be put in any consistent order. A protected witness at this stage suffices because all removed batches can be appended as above. If the entry is marked exceptional, choose the matching orbit representative in `lost` and apply its relabelling to **every** unused batch as well. If no batches remain use the terminal record. Otherwise append one unused batch to the inventory and consult the next level. Repeat the procedure with `lost2` if needed.

For level 2, only the following four prefixes and the batch `BBBBB` together are marked. Letters denote a mask by its integer offset from A. In particular B is mask one.

* `BBBBBBBGKS`
* `BBBBBBBGLT`
* `BBBBBBBGKT`
* `BBBBBBBHLT`

The unused batches are disjoint from the prefix. After the prefix has been put into representative orientation, use **any non-pure-B batch first** if one remains. That case always has a protected witness. If all remaining batches are pure B, the corresponding terminal certificate protects agent zero. Each pure B batch adds one unit to all piles for agent zero and $r$ to every pile for everyone else. The unit bound suffices for agent zero. All other agents receive only expensive additions, so ordinary EFX suffices. This covers arbitrarily many pure B batches, including none. A jointly relabelled prefix always has the same mask-zero count, and any prefix of the reordered removal list has at most four mask-zero copies in total. The skipped table entries cannot be required. Finally undo permutations, restore the expensive rounds, and reinsert the chores cheap for at least four agents.

This reasoning does not require the marked entries to be impossible. It only requires suitable coverage elsewhere for each marked entry.

## Independent finite checks

The checker derives all 26 masks by counting bits. For every nonzero-mask multiset through length eight it tracks the ten row-pair bits at distance at least one, two and three. A multiset is a minimal family exactly if every distance is at least two and each item participates in a distance-two pair. Explicit expansion by all 120 permutations of five agents identifies the 370 input orbits with precisely the 31,040 labelled minimal families, without overlaps. In all, 13,884,156 candidate multisets were examined.

For all 142,505 five-item multisets with at most four empty masks, the checker tests bijections of the five agents to the five items. Exactly 114,595 multisets admit a removable assignment. The checker generates all sorted words through length eight with at most four empty masks, pruning a prefix only if it already contains a removable batch. The newest item must belong to any newly introduced batch, so the test checks all choices of four earlier items. The resulting 98,445 labelled remainders match the input, including the empty word.

| Length | Labelled minimal families | Labelled remainders |
|---|---:|---:|
| 0 | 0 | 1 |
| 1 | 0 | 26 |
| 2 | 0 | 351 |
| 3 | 0 | 3,276 |
| 4 | 480 | 23,751 |
| 5 | 8,665 | 27,910 |
| 6 | 17,270 | 24,110 |
| 7 | 3,900 | 14,460 |
| 8 | 725 | 4,560 |

For each product domain, the checker reads exactly one little-endian word per admissible concatenation, in file order. It rejects a missing or extra record, a nonsensical owner, or nonzero padding. A marked word has every bit set. For levels 0 and 1 the verifier expands the next table by all permutations and checks membership of each marked inventory. Every listed exceptional orbit is used. For level 2 it tests the stated if-and-only-if rule for every concatenation. It also requires a terminal record valid over the whole ratio ray for each of the 190 prefixes.

| Level | Skipped due to empty masks | Records checked | Protected assignments | Marked |
|---|---:|---:|---:|---:|
| 0 | 0 | 36,424,650 | 36,424,156 | 494 |
| 1 | 10,185 | 20,960,700 | 20,960,692 | 8 |
| 2 | 19,465 | 782,700 | 782,696 | 4 |
| Total | 29,650 | 58,168,050 | 58,167,544 | 506 |

For observer $i$ and pile $j$, let $n_j$ be the number of items and $h_{ij}$ the number expensive to $i$. The cost is $n_j+(r-1)h_{ij}$. At ratio two the checker uses $n_j+h_{ij}$ and at infinity it uses the coefficient $h_{ij}$. It tests each literal removal against the minimum of all five rival quantities at each endpoint. Similarly, a protected removal subtracts one at two and zero at infinity. This proves the affine inequality separately against every rival on the entire ray, even if the cheapest rival changes with the ratio. The checker executed 1,327,505,404 actual deletion endpoint tests and 581,675,448 protected endpoint tests. All passed.

## Reproduction and scope of adversarial testing

Run these commands from the review directory.

```sh
c++ -O3 -Wall -Wextra -pedantic -std=c++17 audit.cpp -o audit
./audit .. > replay.log && cmp replay.log verified.log
python3 -B controls.py ./audit > mutations.log && cmp mutations.log controls.log
```

[Replay output](verified.log) · [Controls](controls.py) · [Control output](controls.log)

Ten negative controls reject omissions from each finite domain, missing terminal protection, a truncated record, failed ordinary EFX, failed protected EFX even for an ordinary EFX assignment, an unlisted exception, nonzero padding, and erasure of a pure B exception. The controls modify only temporary inputs.

| File | SHA-256 |
|---|---|
| seed | `5c884bd571abf7a5cc07cc9f750e3976bf52453cf00c15c7dff7a117e7698005` |
| remains | `3fa716a6b0ef6a88f9d816ce0f61db6ff45fdc9d1095c1959b326519f761895f` |
| batches.in | `314054f6bcb55d0b4d2991647763fe46136565411fbdf13eed1de0d82c93f161` |
| lost | `98ec5be83a8dd0d5bfa6bbc82f2171c3bac5386c84a47055027c9f937472cf70` |
| lost2 | `e7f3d36782c3c4d715a773d61d7b69b202ced29384ca3410d52896ef0f1df209` |
| terminal.txt | `2c751a9ac674e8d43e8b7916109827b72e85fcb7817b649adbffa769da4343dd` |
| level0.bin | `bf70ae2c1d0eef42b1e97046f805d1353164d984e6beae061747d445ee2232fe` |
| level1.bin | `286bc8f285c6da7009d0265aa41e963e71ae4f3075e2af18f7b1befcf90fb763` |
| level2.bin | `dd169670e91b130c4ed73b7ca6013503d6ca125dc89201badfc3117740a27c4b` |
| review/audit.cpp | `0699dbee11f7cd1afcdceee2f9717ab5edf45d0e9b6d8614f50543510475031f` |
