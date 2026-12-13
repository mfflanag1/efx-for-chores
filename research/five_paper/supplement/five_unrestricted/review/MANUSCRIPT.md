# Final manuscript versus evidence check

12 December 2026 · Independent built-in Codex session independent2111

**Verdict.** No outstanding mathematical or numerical discrepancy found for either theorem. I read the eight-page manuscript, inspected every rendered page, rechecked the revised third page and confirmed that the two edits on that page account for the source change. I checked the tables and displayed examples against the underlying evidence. This review does not assess publication priority, bibliographic accuracy, the separate packaging wrapper or human endorsement.

| File | SHA-256 |
|---|---|
| manuscript.tex | `e9009a8629a36e3fba1b2fe00a7663af0248b54d8b4514a1ed8b8bd31bf436b2` |
| output/pdf/efx-five-agents.pdf | `7c388578223ccdf797d05754d50b0ff701fe850b71600a1621d2c9f0aac48e4c` |

The nine proof inputs match the SHA-256 digests recorded in [the independent finite audit](REPORT.md). Both close-row inputs match the earlier [independent certificate review](../../five_agent_2111/review/REPORT.md). The [companion manuscript check](../../five_agent_2111/review/NOTE.md) addresses that earlier presentation. I checked its adaptation in Sections 6 and 7 of the present draft separately.

## Quantifiers and reduction

* **Pages 1–2.** Theorem 1 concerns exactly five agents and one common strictly positive pair. Theorem 2 concerns fixed cheap sets with all ten pairwise distances at least two on the reduced inventory. Its price-independent allocation is guaranteed on that reduced inventory. The subsequent minimum insertion may depend on prices and may reassign piles. This distinction is preserved in the draft. For $r\le2$ the round-robin comparison covers both orientations of a long and short pair and permits empty piles. At zero price, appending a minimum-cost item to a minimum-cost pile leaves its value unchanged. Any deletion therefore works, including deletion of a free item. The excluded agent in the acyclic case may reject the augmented pile, but her new minimum must then be elsewhere, so the path proof applies.
* **Page 3.** For each seed item the separating pair at distance two is joined by a path in the spanning forest. The differing bit must change somewhere along that path. Two differences per forest edge give the stated bound including repeated occurrences. In Lemma 5 the induction after discarding at most $k-1$ items leaves at least $n+u-k$ items with at most $u-k$ active agents. This meets the induction threshold even at $u=k$. Thus any nine items suffice to find a batch for five agents. Relabelling and extraction depend on the masks alone. A batch adds at most as much to the owner's cost as to any comparison pile in that owner's view, which preserves protection for every allowed price.
* **Example on page 3.** The masks spell AABGKN. The seed BGKN and two empty masks form an admissible first-level input. The displayed assignment 012344 matches the first ordinary terminal record. The first four owners hold singletons. Agent 4 sees only high prices and holds two items, so deleting one leaves cost one. Adding one mask $\{4\}$ per pile and removing agent 4's new item leaves cost two against $1+x_4<2$. This shows why ordinary EFX alone need not survive appending a batch to fixed piles.

## Endpoint calculation and repetition

At $x_i=0$ the cost is $h_{ij}$. At $x_i=1/2$ twice the cost is $s_j+h_{ij}$. These are exactly the slope and ratio-two checks in the independent verifier after rescaling. A protected deletion subtracts zero and one respectively in those scaled comparisons. For an actual deletion the two subtractions are the item's expensive indicator and one plus that indicator. For each fixed observer and rival, the inequality is affine in that observer's price alone. The allocation at both endpoints is identical, so it works simultaneously for the whole product $[0,1/2]^5$. In particular, a zero-price removal cannot conceal envy.

The 370 seed orbits expand to 31,040 labelled seeds. There are 98,445 remainders and 114,595 batches among 142,505 admissible five-item multisets. The row counts on page 4 match the [independent log](verified.log).

| Level | Positions | Protected | Marked |
|---|---:|---:|---:|
| 0 | 36,424,650 | 36,424,156 | 494 |
| 1 | 20,960,700 | 20,960,692 | 8 |
| 2 | 782,700 | 782,696 | 4 |
| Total | 58,168,050 | 58,167,544 | 506 |

The first two marked sets require 183 and 7 representatives respectively. All 190 have ordinary witnesses on the full interval. The four final markers all use five copies of B. At each marker the same permutation acts on the entire unused inventory. Once at level 2, any remaining batch other than five B items can be used first, so a protected assignment handles all remaining batches. Otherwise the special prefix and any number of pure B batches are covered by the agent-zero protection and the expensive-round argument for the other four agents. All stages on the reduced inventory allow choices independent of numerical prices. Empty-mask rounds also preserve every fixed-price comparison under an identical assignment.

I extracted the owner digits directly from the four displayed rows on page 5 and matched them to terminal.txt.

| Suffix | Owners of seven B items | Owners of suffix |
|---|---|---|
| GKS | 0002233 | 114 |
| GLT | 0003344 | 211 |
| GKT | 0002244 | 131 |
| HLT | 0011234 | 234 |

I independently tested these assignments after 0, 1 and 3 additional pure B batches, all 120 agent permutations and all 32 extreme price profiles with independently chosen low prices 0 or $1/2$. The 46,080 assignments passed 3,840,000 literal deletion comparisons and 230,400 protected comparisons against individual rivals. For the GKS example, agent 1 has two cheap items and values pile 4 at $x_1$. The other non-singleton agents besides agent 0 have at least one high item in every comparison pile. The explanation on page 5 is accurate.

## Close rows and computation

* **Pages 6–7.** The strengthened Hall condition allows every reservation, includes the reserved pile in comparisons and treats the two equal agents as separate vertices. Labels are fixed before the omitted agent chooses. Reducing to inclusion-minimal families handles every quotient magnitude because all extra masks lie in the protected union. Merging before reducing retains carries. Counts of 75,178 and 963 keys, 75,489 and 1,083 intervals, and largest bases 30 and 29 agree with [the primary report](../../five_agent_2111/verified.json). Its 1,044 unresolved projected residues and 6,640 full orbits lead to 503,600 projected and 1,040 direct cases. The support checker covers all $5^{12}\cdot 2^{11}$ labelled classes. For distance one, the agent whose true price increases can be kept from holding that item by a swap of identical modified rows. Only her cost of a comparison pile then increases. Insertion restores the items outside the original reduced inventory.
* **Page 8.** A single scan can maintain ten distances while deleting redundant seed items. Any retained item remains essential. Batch tests on at most nine items and permutations of five owners take constant work at fixed population. Bounded lookups, a scan to reorder batches and constant-size cost summaries during reinsertion give the stated linear arithmetic and space bounds for an explicit list with fixed certificates. Exact rational totals have polynomial bit lengths. The stated 120 relabellings of the repeating families are also recorded by the [separate challenge check](../challenge/check.log). This report reviews the mathematical construction and manuscript, distinct from the [separate implementation review](../challenge/ALLOCATOR.md).
