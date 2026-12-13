# Second review of thirteen chores for six agents

12 December 2026 · Built-in Codex session sixstruct

**Verdict.** The [thirteen-chore theorem](PROOF.md) passes. Its new argument is by hand and uses earlier computer-assisted results. The reviewed SHA-256 is `7616e05bc18074c9559267f0c113f3e5ee9a1f67ad355cfec5138c8d7fd3902d`.

**Scope.** I independently checked the reduction, Hall witnesses, case split and directed comparisons. I contributed to earlier six-agent results and reviewed their synthesis. I took the stated inputs as given and did not repeat their computations. The conclusion concerns a common positive pair with at most thirteen chores remaining after deferral.

## Hall witnesses

Overlapping surplus-one sets have surplus-one union by submodularity and the lower bound on their nonempty intersection. Disjoint maximal blocks cannot share a neighbor, since then their union would have surplus at most one. Every set containing an agent outside the blocks therefore has surplus at least two.

There are exactly thirteen slots. In a perfect matching any second-slot item high to its recipient is high to the designated agent, so discarding it preserves the required coverage. A deficient slot family must use a second slot, since the first slots and the designated triple satisfy Hall on every support. It cannot use even one designated slot as well, since together those two slots already see all items. For support $A$ the neighborhood has size at most $2|A|-1$ and includes all items high to the designated agent and all neighbors of $A$. Taking complements gives at least $14-2|A|=2|T|+2$ required occurrences.

A partially touched block costs at most $|B\cap T|$ witnesses, by subtracting the neighbors of $B\setminus T$ which cannot have masks contained in $T$. A whole block costs $|B|+1\le2|B|$. The designated agent survives these removals. In the union argument the new designated agent belongs to every new witness mask and no earlier one. Thus the counted occurrences are distinct even if witness sets of agents overlap. Every such occurrence touches $S$ and avoids $L$. After losing one specified item the lower bound is still $2|S|+1$, enough for every subset of the doubled slots and one possible third slot. Taking $H$ to be all six agents would require fourteen items.

## Cases and comparisons

Opposite-position pairing works because a run of at most $t$ positions cannot contain two positions distance $t$ apart. Each resulting pair has a high item in every view in $L$. With several blocks and nonempty $H$, the cheap triple and pairs for $H$ leave exactly $2k$ items, at most $k$ from any block.

For a degree-two agent the selected lows exhaust her cheap set. There is always a third item outside her block. A different block supplying $k$ items occupies all but her position in $L$, so only one other block can require attention. After taking the filler the cap is $k-1$. Her triple costs at most $r+1$ after deletion against each rival cost $2r$. Her blockmates see the filler high and members of other blocks see her first two items high.

At minimum degree three there are no singleton blocks. When $H$ is empty, one block yields at most seven labels. A two-agent block contributes one mask and the remaining four agents in blocks of size at least two contribute at most six. This leaves $3+3$. With $H$ nonempty a lone five-agent block yields at most six masks inside its neighborhood and one outside.

For three or four members the needed maximal row has multiplicity one. Several incomparable maxima may exist, as the revised wording allows. If a maximal row repeats, there is only one duplicate pair among the six agents. A proper subrow in its block differs in at most two places, allowing the prohibited merge. Hence another maximal row occurs once. Choosing any such row supplies at most three witnesses and enough cheap items to pad to three. Afterward its block contributes at most $k-2$ items. In the $3+3$ split the other block contributes four against capacity five.

In the lone two-member case the ten outside items cannot all have mask $H$. Select one high to a member of $H$. The deletion form of Hall gives the other nine as a triple and three pairs for $H$. The singleton is high to both triple owners. Every cheap pair and singleton satisfies EFX, completing the case split.
