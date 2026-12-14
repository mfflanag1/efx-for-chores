# Moving a triple to a new owner

Each initial triple gives a position. A change there lets a single take two items she sees from the current triple and retain her single. The displaced holder keeps the third item as a single. In the five case $x$ stays fixed.

The sets of owners reachable at distinct positions are disjoint. Otherwise take two paths to a common holder minimizing total length. An initial active owner cannot be reached by another position moving alone. The prefixes before the final steps use disjoint owners and original items, so both can be run together. The common single sees two items on both triples. Promoting her at one contradicts Section 9 at the other. Thus local states from different positions can always be realized together.

## Receiving one of two offers

A preceding position offers two items occurring together in a reachable cheap triple. At the receiving triple retain $p,k_0$ and offer its third item onward if either incoming item gives a pile no rival fully sees. Throughout, ignore $x$ as a rival in the five case. If both choices are blocked, take an offer missed by the current holder $v_i$. A rival seeing that offer and $p,k_i$ must be a single by Section 9. Change to that holder $v_{i+1}$, taking her old single as $k_{i+1}$. Repeat with $p$ fixed.

Suppose $v_j=v_i$ is the first repeat. Consecutive holders see different offers when both see one. Owner $v_{i+1}$ now holds $k_i$ as a single, having passed $p,k_{i+1}$ onward. In the joint state with the donor triple, use the isolated certificate for $v_j$. Both $k_i$ and the offer she sees are deleted. The other offer survives by saturation on the donor. It connects $v_{i+1}$ to the donor, since both survive as recipients of deleted items. Two deleted vertices then pay into one component, impossible. In the five case $v_{i+1}$ cannot be the auxiliary $w$ since she has been active. This proves termination within $n-1$ changes.

To pass on two options, save the first plan, then restart at the cheap triple just before its replacement, fixing its outgoing item as $p$. The next outgoing item is different. Both occur together in that last cheap triple, as required. Each plan records which incoming choice it used.
