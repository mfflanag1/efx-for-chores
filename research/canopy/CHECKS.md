# Construction and verification

The core lemma now follows. Only a long-pile exchange can leave singletons. At $\lambda\ge s$ and $s>(h-1)j$, the small cases use direct long piles or mixed piles with no omitted owner (at $j=1$ and $h\ge s+1$, the strengthened condition $s>(h-1)j$ is inactive and the AC fallback may use guarded exchange). When $s>n$ the only local removal in Section 13 leads to zero missing items. Thus the strengthened conclusion follows from $s>(h-1)j$. Section 3 proves Theorem AG.

**Computing the sets.** A minimum cut minimizes $|N(A)|-c|A|-e(A)$ for $c=1,2,3$. Give each owner source capacity $c$, each item sink capacity one, and each graph edge a source capacity of one on an auxiliary node. Large arcs force chosen owners to bring all their visible items and chosen edge nodes to bring both endpoints. Up to a constant the cut gives the objective. Multiply capacities by $n+1$ and perturb owner rewards by one for largest or smallest minimizers. Use dominating capacities for inclusion, or delete excluded owners. Complementation gives the tests on $M$. To find a minimal proper overload, force one excluded member at a time and repeat within successively smaller overloaded sets. All owner and item searches outside these cuts enumerate only bounded tuples or use polynomial matching. Each graph move selects further owners.

## Exact checks, 13 December 2026

* A verifier separate from the constructor checked 2,384 labelled profiles at $\lambda=s-1$, with $j$ from zero to nine. It enumerated all groups and evaluated 5,548,172 directed deletion comparisons across 13,004 covering intervals. Costs are affine on a fixed allocation. Two finite endpoints suffice, with the slope replacing the upper endpoint on a ray.
* For five agents and thirteen visible items, each seen by exactly three agents, all 135,710 mask multisets with minimum surplus four passed at $5/2$ and $7$. Here direct subsets replaced cuts.
* Structured tests included 181 core profiles, 594 graph states with 369,486 subset inequalities, and separate tests of 33,813 compression choices on small wide problems. The even final stall was also forced from an admissible intermediate graph. The four-owner shortcut rejected in Section 7 is recorded in the data.

These checks support the implementation. The mathematical argument has not received independent review. No Pareto efficiency or unrestricted existence claim is made.
