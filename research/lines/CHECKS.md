# Computation and verification

**Cuts.** Minimize $|N(A)|-c|A|$ with optional deductions of one for including the root and one for each internal edge. Give each agent source capacity $c$, increased by one on the root if used. Add a node with source capacity one for each directed edge. Put large arcs from an edge node to its two endpoints and from every agent to her cheap items. Each item has a unit arc to the sink. For fixed source-side agents, an optimal cut takes all available edge rewards and exactly the forced chores. Subtracting the total source rewards gives the stated objective.

On $k$ agents scale finite capacities by $k+1$ and add one to each agent reward to prefer a largest minimizer, or subtract one for a smallest one. Capacities larger than the sum of finite costs enforce implications and membership restrictions. To forbid an agent simply omit her. Minimize on complements in Section 2. Force each agent in turn to find the blocks or a root. Test one member per block for pair queries by absorption, omitting a fixed representative when required in (5). All loops, cuts and bipartite matchings take polynomial time in the explicit input size. Arithmetic on the price uses polynomial bit length.

## Exact experiments

A separate standard-library checker computed all group surpluses directly. For each labelled allocation it checked the partition and every own deletion against every rival via the minimum rival cost. It also checked the $2r$ bound. These inequalities are affine in $r$. The two finite endpoints suffice on a closed interval. On the final ray test the left endpoint and the slope, the latter by setting prices to zero and one.

* There are 9,446 distinct labelled inputs on 20,370 intervals with 1,373,392 directed endpoint comparisons. They include all 8,597 sorted qualifying three-agent inputs, 5,488 inputs overall at exact equality and 869 without a root. The largest $n$ and $s$ tested were 16.
* A second traversal replaced the cut routine by explicit subset minimization. It tested all 16,652 sorted four-agent inputs with $\lambda=s$, no root and $j=1,2$, for the full range $r\ge2$. It made 1,484,340 directed comparisons at endpoints or slopes.
* Among 1,800 further randomized tests, 1,317 checked cycle growth with varying initial pairs and orders. They included 97 final alternating cuts and 810,124 explicit group checks of (4). A further 120 projected cases forced both restricted slots of Section 10.

* The supplement in Sections 12 and 13 was tested on 450 more labelled inputs at surplus four over 5,400 intervals. Its four branches made 918,000 directed endpoint comparisons in total.

**A price breakpoint.** With masks $1,1,1,8,12,14,14,14,0,0$, using bit zero for the first agent, a witness chosen at $r=3$ failed at $r=5$. The allocator then changes the exchange. The checker requires a slope test even after the distinguished pile sizes have stabilized.

The proofs are by hand. The construction and verification code were written in the same session. Independent mathematical review remains pending. The theorem does not cover arbitrary smaller surplus or arbitrary larger inventories.
