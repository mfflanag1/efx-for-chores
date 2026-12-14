# A sequence of changes cannot repeat an owner

Link two positions. The donor offers two distinct items that occur together in some reachable triple of that position. We seek a change at the receiving position so it can send one of its own items onward and replace it with one offered item. Require that no rival sees the resulting pile in full.

Fix any current receiving triple. Designate two of its items $p,k_0$. Hold $p$ fixed. At step $i$ the current holder $x_i$ has $p,k_i$ and a third item. If one offer together with $p,k_i$ works, send the third item onward. Otherwise each offered item has a blocking rival seeing it and both retained items.

The current holder sees at most one offer, by Sections 6 and 7. Choose an offer she misses and a blocking rival $x_{i+1}$ seeing it. The rival must be a single, since pair and triple owners cannot see both retained items. Give her $p,k_i$. Her old single becomes $k_{i+1}$. The previous holder keeps the third item.

## The obstruction to a return

Keep the donor in the joint state throughout this argument. Each new holder sees exactly one offer and consecutive holders see different offers whenever both see one.

Suppose $x_j$ is the first repeated holder, equal to $x_i$ for $i<j$. Consecutive holders are distinct. The owner $x_{i+1}$ now holds $k_i$ as a single, having passed $p,k_{i+1}$ onward. Mark $x_j$. The deleted items in her isolated certificate include $k_i$ because she saw it at step $i$. They also include the offer she sees. That offer is assigned to the donor triple.

The other offer is not deleted, by saturation on the donor. It is seen by $x_{i+1}$ and connects her to the donor in the surviving incidence graph. Neither can be a deleted owner, since each holds a deleted item. But then $k_i$ and the first offer pay twice into this same component. This contradicts saturation.

There are at most $n-1$ changes. At termination all other participants are singles with cheap items. The receiving pile has at least two cheap items and every rival misses at least one item on it.
