# How many completely unknown chores can a fixed allocation absorb?

12 December 2026 · Hand result for any population of at least two

There are $n\ge2$ agents and $m$ indivisible chores with fixed cheap masks. High costs are one. Low costs $x_i$ range independently over $[0,\lambda_i]$, with $0\le\lambda_i\le1$. Fix a complete allocation $P$ of these chores that is EFX throughout this box, including deletion of free items. Owners of the existing items cannot change. Additional chores may have **any** masks. Their owners must be fixed before those masks or the prices are known. There is no adaptation or reassignment.

**Theorem.** There is a coordinatewise greatest feasible vector of additional counts. Its sum is the maximum possible number of unknown chores. A single ordered list of that many owners works simultaneously for every prefix, every choice of new masks and every price in the box. With rational endpoints one can compute the list in polynomial time for explicit inventories.

## Exact inequalities

Write $a_j=|P_j|$, $h_{ij}$ for the number of items in $P_j$ high to agent $i$, and $d_i=1$ if every item in $P_i$ is high to $i$, including when $P_i$ is empty. Otherwise $d_i=0$. For each ordered pair $i\ne j$ set
$$
A_{ij}=h_{ij}-h_{ii}+d_i.
$$
A nonnegative integer vector $k$ of additional counts is feasible exactly when
$$
k_i\le A_{ij},\qquad
k_i\le (1-\lambda_i) A_{ij}+\lambda_i(a_j+k_j-a_i+1)
\qquad (i\ne j).
$$

For observer $i$, the most adverse added items are high in her own pile and low in every rival pile. Raising an own cost cannot decrease the maximum cost remaining after a deletion. Both extremes are jointly attainable under unrestricted masks. In that profile the worst deletion removes a high item exactly when $d_i=1$, with ties harmless. The difference between the resulting cost and the rival cost at $x=x_i$ is
$$
(1-x)(k_i-A_{ij})+x(a_i+k_i-1-a_j-k_j).
$$
When the owner still has an empty pile this formula subtracts a fictitious high item, giving an automatically satisfied inequality just as required by vacuous EFX. Otherwise the formula is exact. It is affine, so the endpoint tests are necessary and sufficient. The adversarial choice need only realize a single violated comparison.

## Greatest vector and ordering

Initialize $k_i=\min_{j\ne i} A_{ij}$. Repeatedly lower any coordinate violating a second bound to the floor of that bound. The right sides are nondecreasing in the other coordinates. Thus each step retains an upper bound on every feasible vector, including zero by hypothesis. Termination gives the greatest feasible vector. There are at most $m+n$ unit decreases since
$$
\sum_i k_i^{\rm initial}
\le\sum_i\left(1+\frac{m-a_i}{n-1}\right)=m+n.
$$
Only comparisons, integer operations and floors of expressions with the original rational endpoints are required.

From any nonzero feasible vector take an index $j$ maximizing $a_j+k_j$ among the indices with $k_j>0$. Remove one addition there. This relaxes $j$'s own constraints. For any other recipient $i$ with positive count,
$$
a_i+k_i-1\le a_j+k_j-1,
$$
where the right side is the new length of $j$'s pile. The length term of the adverse comparison is therefore nonpositive, as is its first term. Observers with zero additions are safe by original EFX and nonnegative additions to rival piles. No other inequality worsens. Repeated removal to zero followed by reversal gives the promised list.

This is an optimum for the specified starting allocation and price box. An algorithm allowed to inspect incoming masks, change old ownership or tailor the assignment to actual prices can have different guarantees.

