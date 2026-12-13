# Independent mathematical review of the thirteen-chore theorem

12 December 2026 · Built-in Codex session sixclose

**Verdict.** [The proof](PROOF.md) passes. Six agents with one common positive cost pair admit complete EFX whenever at most thirteen chores remain after deferring chores cheap for at least five agents. I checked the new hand argument and its use of the stated earlier inputs. This review does not independently regenerate those earlier computer-assisted results.

## Reduction and Hall argument

A merge leaves the item count unchanged and strictly reduces the number of distinct rows. Deferral decreases the item count and cannot create extra row distinctions. Thus the reductions terminate and lift in reverse order. In a remaining failure, the earlier theorems give the stated bounds on masks, rows and neighborhood sizes, including the singleton bound. The common ratio is above two.

For intersecting surplus-one sets, submodularity and the lower bound one on both union and intersection force surplus one on both. Distinct maximal such sets are disjoint. Even a single shared occurrence between disjoint blocks would make their union another surplus-one set. Disjointness of their neighborhoods is essential for the later pairing argument.

The slot construction has exactly thirteen slots. An item assigned to a second slot but high for its recipient must be high for the designated agent as well. Discarding these assignments preserves all required cheap items. A Hall violator without a second slot is impossible because every set containing the designated agent has surplus at least two. A second slot and any slot of the designated agent together cover all items. Any remaining violator on agent support $A$ has precisely the stated neighborhood, even for agents represented only by their second slots. Its complement therefore certifies the lower bound $2|T|+2$.

For a block cut by $T$, every counted item meeting the block avoids its part outside $T$. Subtraction loses at most $|B\cap T|$ occurrences. For a fully contained block the loss is at most $|B|+1\le2|B|$, including equality for a singleton. The designated agent survives these removals. In the greedy union argument, the next agent was absent from every previous witness set. None of the newly counted items could have been counted before. Each is a neighbor of the target set even when the witnessing set extends beyond it. This proves (1). After deleting any one item the remaining bound $2|S|+1$ meets every demand of two copies per agent and one extra copy for a single specified agent.

## Adversarial case checks

* The bound for all six agents in $H$ would require fourteen items, so $L$ is nonempty. With several blocks and nonempty $H$, the cheap triple on $H$ leaves exactly $2k$ items. Any block supplies at most $k$ of them. Pairing positions at distance $k$ separates each block even at equality. Items outside all block neighborhoods impose no restriction.
* A degree-two owner can take both her cheap items since the pairs for $H$ use neither. At most one other block can supply $k$ remaining items, and then it supplies the filler. Otherwise there is a filler outside her block neighborhood because it has size at most $k+1<2k+1$. Every other member of $L$ sees a high item in her triple. Its owner has remaining cost at most $r+1\le2r$ after deletion and all rival pairs cost her $2r$. For $k=1$ there are no residual pairs to form on $L$.
* With minimum degree three, blocks have size at least two. If $H$ is empty, a size-two block uses three copies of a single mask. The remaining four agents contribute at most six distinct masks, contradicting the lower bound eight. A sole block of six is excluded as well, leaving only $3+3$. A sole block of five with nonempty $H$ gives at most six masks from the block and one outside.
* In a block of size three or four, a repeated maximal row uses the only possible duplication among six agents with at least five distinct rows. Any properly contained row lacks at most two items of this repeated row and permits a directed merge into the cheaper pair. Hence a different maximal row exists and has multiplicity one. At most three witnesses are needed, and repeated witnesses can be combined before padding the cheap triple. In the $3+3$ case the other block contributes four items to five residual pairs, which respects the pairing bound.
* In the lone two-member block the three cheap items are exactly the cheap set of each member. Of the other ten items at least one misses a member of $H$, or those ten would supply only one mask. The chosen singleton is therefore high for both triple owners. Their remaining cost after deletion is two. Each cheap pair owner needs only a nonempty rival pile, and the singleton owner needs no additional argument.

The final comparison in each case is an EFX comparison. The proof needs neither efficiency nor a common allocation across ratios. The conclusion concerns the stated common-pair regime.

## SHA-256

```
7616e05bc18074c9559267f0c113f3e5ee9a1f67ad355cfec5138c8d7fd3902d  PROOF.md
```
