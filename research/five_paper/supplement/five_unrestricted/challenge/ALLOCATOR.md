# Independent check of the five-agent constructor

12 December 2026 · Built-in Codex session proofchallenge

**Verdict.** I found no outstanding error in the reviewed constructor. This review covers the labelled construction for common rational ratios and the separated extension with independent rational cheap prices in $[0,1/2]$. The independent proof of coverage of the large tables is a separate check. I did not review priority, manuscript presentation or publication eligibility here.

| Artifact | SHA-256 |
|---|---|
| five.py | `d0b75dd3dd4e93f945d9a38d9ee91f626bcb9f973f03b3e6b36c7daf6c178c50` |
| Companion allocate.py | `77955208fbf02ea53ce3b2245064c7d79dd81648999d611700dac4fde3c8d55e` |
| allocator_check.py | `59e5f9fda6c301fb8f6d2cc79e6e2932de59c6987e21e846526ac1b72b285e6f` |
| allocator.log | `43cb021530ead7056c4b03c69a151fec5e41cba766c4b79caafb89bcdbcfb446` |

## Code review

1. The common small-ratio picker uses a partial initial round in the same order as the subsequent rounds. Above two the constructor removes items cheap for at least four and complete rounds of uniformly expensive items. Its near-row path merges by taking the union of the two cheap bits. The inverse order sends both piles back to the indicated pair. The high-cost member ends without the differing item, even if a swap is required. The repeated-row allocator also handles items that become cheap for four during this merge.
2. A held seed item distinguishes a pair already at distance two. No later removal can reduce that distance. The nine-item window suffices for a batch, and the search tests all subcollections when fewer than nine items remain. Sorting uses transformed masks, with the same transformation on both parts of a table key. Assignment inverts the renaming, after which remaining batches can be matched using original labels.
3. For each special terminal core, one fixed transformation determines whether the remaining batches are pure. If any is mixed with respect to the exceptional bit, it can be used first. The search for one such batch scans the remaining batches at most once. Every ordinary pop from the short window moves only a bounded number of labels. The final near-row routine calls the companion allocator directly and has no need to sort all labels.
4. Reinsertion maintains physical piles with their row totals and minimum costs. It updates summaries only on a successful trial and can change ownership after every insertion. An empty pile has a zero trim. A free item also has deletion cost zero, which correctly forces envy-freeness. A final bijection need only be applied once. The constant number of views, insertion positions and permutations is compatible with linear arithmetic work at fixed tables.

## Tests

Run `python3 -B challenge/allocator_check.py` in the working directory after table generation. The [script](allocator_check.py) requires only the standard library, the constructor's input files and its companion sibling directory. A fresh temporary copy containing just those files, the test, and the sibling's allocate.py, direct.txt and projected.txt reproduced the [report](allocator.log) byte for byte.

All 26,530 trials passed label conservation and literal exact deletion tests against all five piles, including 67,834 free deletions. The trials comprise 9,740 common and 16,790 personalized calls to the constructor. In 262 of these the public entry point was called again for comparison. All six invalid or unsupported inputs were rejected.

* Every one of the 190 terminal words was run under all 120 row permutations. Additional cases tested the 370 seed representatives, pure all-expensive rounds, every high-support insertion mask, empty piles, common ratios just above two and large rational prices. On each of the 370 reduced test cases, the two opposite price corners returned identical labelled allocations.
* All four special suffixes and 120 permutations were exercised in each of two families. One used only repeated B batches. The other used the prefix $B^7 C^5 B^{5q+5}$ followed by the suffix. I checked that the first nonpure batch occurred after $q$ or $q-1$ pure batches and that the last two batches were pure. The mixed inputs reached the last table and the pure inputs took the repeating branch. The longest initial run contained 4,000 pure batches. The longest input contained 20,020 items.
* Another 480 cases tested a unique disagreement whose cheap set grows from three agents to four on merging the two rows. The six possible high-support insertions and two complete all-expensive rounds were also present. All near-row branches, all three table levels, both terminal paths, the repeat path and the round-robin path were exercised.
