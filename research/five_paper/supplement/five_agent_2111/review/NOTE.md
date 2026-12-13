# Focused check of the five-page note and constructors

12 December 2026 · Independent built-in Codex session independent2111

**No outstanding mathematical or computational blocker found.** I read the complete source, rendered all five pages directly from the PDF, checked both examples, and reviewed the three Python files below. The table checks and negative controls in [REPORT.md](REPORT.md) apply to the unchanged tables. This follow-up covers the manuscript, primary verification, constructors and distance-one corollary. It excludes priority, bibliography, publication approval and the full packaging process.

| Artifact | SHA-256 |
|---|---|
| five.tex | `3eec456139cabbb57b2af9ba5922f8fa366c52448350b3fe9b5614b30311eb0c` |
| output/pdf/five-agent-efx.pdf | `f5ef186760f9f49f6a0ed7728be795660187177d2c46c308a622a99ff990ca2d` |
| verify.py | `3aa1bb51988523e1cdf519ab8b93794c7ef8aba8909d7aa869b4d9d42809a6a3` |
| allocate.py | `77955208fbf02ea53ce3b2245064c7d79dd81648999d611700dac4fde3c8d55e` |
| near.py | `b0646ef3b4d9630253f81b8b62dad2dc2339df625c472f8af140dfe0426a5332` |

## Page checks

1. The common positive pair, additive convention, all-removals EFX definition and explicit-input complexity agree with the implementation. The small-ratio argument covers empty piles and both orientations of an unequal-length pair of players.
2. Each minimum insertion either rotates a cycle or uses the old path to the exceptional agent. The last recipient of the enlarged pile can delete a minimum item. The strength of the Hall test comes from counting the two copies of A separately, including the reserved pile in comparisons, and choosing the reserved pile after restoring labels. The arbitrary monotone fifth-agent statement is conditional on this matching property.
3. Fixed edges pass both endpoints including slope at infinity. Protection covers the possibility that adding a round creates a newly cheap removal. The displayed 19-item record occurs verbatim in the direct table. In A's view the five expensive counts are 2, 2, 4, 3, 3. In C's view they are 2, 2, 4, 2, 3. The A and C owners have unit trims $2r+1$, at most $3r$ and at most the value of any four-item rival. B and D have unit trims 3 and 2 respectively.
4. Removing redundant positive-quotient masks preserves their union. A certificate handles any subsequent rounds in the covered union. The projection must merge the actual base counts before quotient reduction and this is what the code does. The lexicographic triples permute as units under all six singleton relabellings. I verified the five free coordinates and the two alternate projection formulas. The primary verifier reproduced [verified.json](../verified.json) byte for byte, including 6,640 remaining orbits and the split of 504,640 requests into 503,600 projected and 1,040 direct.
5. For Corollary 5, temporarily lowering the expensive observer's sole differing cost makes the two rows identical. If needed, swapping their piles therefore preserves every EFX comparison. After the swap or if no swap was needed, the observer whose price increases does not own the differing chore. Only a rival's pile grows in that view. The proof applies even if lowering the price temporarily raises the cheap-set size from three to four. Restore items removed from the original instance only after restoring true prices. In the example the five rows have distinct cheap-item index sets $12,123,246,356,45$ in one-based digit notation, and the first two differ exactly on item 3. Multiplying any of the other five columns by positive counts preserves this.

## Code and additional checks

The verifier maintains intersections of allowed edges at both endpoints, uses exact integer or rational comparisons, and requires full interval coverage. The table relabellings act on both the inventory and the protected set. The constructor searches all orientations, unpermutes the singleton piles, fixes projected labels before the choice, and considers all bijections after an insertion. Its trim update after appending a chore of cost $c$ to a nonempty pile is the maximum of the old cost and the old trim plus $c$. The separate reference wrapper near.py rescans piles on insertions and may take quadratic time. The linear arithmetic guarantee in Theorem 1 is supported by allocate.py.

I ran near.py and matched [near.json](../near.json) byte for byte. Additional tests independently checked label conservation and every deletion against every rival using integer-scaled costs.

* On all 120 row permutations of two families at six ratios, the five-bit wrapper passed 1,440 cases. These included all six possible high-support insertion masks, 480 round-robin runs, 720 unchanged assignments after price restoration and 240 swaps. The two core inventories used masks $(3,7,10,20,24,12)$ once each and masks $(3,7,26,20,24,12)$ with counts $(7,5,1,4,6,3)$. Both ratios near 2 and large rational ratios were included, specifically $1,2,(10^{28}+1)/(5\cdot10^{27}),5/2,3,(10^{40}+7)/3$. The five singleton-mask example at ratio 3 correctly triggered the unsupported-distance condition.
* On 216 structured cases, the four-bit constructor passed 72 round-robin, 72 elementary, 48 direct and 24 lifted direct runs. Another 600 seeded cases using seed 918, six singleton permutations and the four ratios above 2 included 96 projected, 492 lifted projected and 12 elementary outputs. All passed the same independent tests.

The PDF has no visible clipping or missing text. I rechecked the rebuilt version after the multiplication sign on page 4 was clarified.
