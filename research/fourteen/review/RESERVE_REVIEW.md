# Independent mathematical review of the fixed-allocation reserve

**Verdict.** The theorem passes for the stated fixed allocation, unrestricted future masks and price box containing zero in every coordinate. I checked the characterization, greatest vector, running time and simultaneous prefix guarantee. This review concerns the mathematics only.

## Necessity and sufficiency

For each nonempty pile the maximum cost after deleting an item is the maximum of the sums over all one-item deletions. Each summand is nondecreasing in every own cost, including when a cheap item is free. Thus raising a future own cost cannot improve the adverse comparison, even if it changes the worst deletion. Rival costs enter with the opposite sign. A single admissible mask profile realizes the extremes for all observers at once by making each future item high to its designated owner and low to everyone else. Conversely every future mask profile is bounded by these comparisons.

At that extreme the maximum remaining own cost for a nonempty augmented pile is
$$
(1-x)(h_{ii}+k_i-d_i)+x(a_i+k_i-1).
$$
If an original cheap item exists, deleting one is worst, even at zero. Otherwise a high item is deleted, including the case of a formerly empty pile receiving its first item. At $x=1$ all deletions tie. Subtracting $(1-x)h_{ij}+x(a_j+k_j)$ gives exactly the stated affine difference. With no own items at all the displayed own expression equals $-1$, so the vacuous comparison imposes no restriction. An empty rival has cost zero, which needs no convention. Self-comparisons are automatic by nonnegativity. The two endpoint tests therefore include $\lambda_i=0$ and $\lambda_i=1$ without division or a missing limit case.

## Greatest counts and complexity

Original EFX makes zero feasible, hence the initial integer caps are nonnegative. If the current vector dominates a feasible vector $v$, then every proposed replacement at $i$ is at least $v_i$ by monotonicity in $k_j$ and integrality of $v_i$. This invariant prevents negative counts and proves that any terminating order yields the same coordinatewise greatest vector. The sum of the initial caps is at most $m+n$ because $d_i-h_{ii}\le1$ and the average of $h_{ij}$ over rivals is at most $(m-a_i)/(n-1)$. A strict update lowers the sum by at least one. There are at most $m+n$ updates, each found by at most a full scan of the ordered pairs.

For $\lambda_i=p_i/q_i$ the second cap before flooring has numerator $(q_i-p_i)A_{ij}+p_i(a_j+k_j-a_i+1)$ and denominator $q_i>0$. Its bit length is bounded by the endpoint bit length plus $O(\log(m+n+1))$. Intermediate counts are integers and no rational denominators accumulate. Counting the input, scanning for updates and constructing the list all take polynomial time for explicit inventories and listed endpoints. The output length itself is bounded by $m+n$.

## Prefixes and stress cases

Removing from a longest augmented pile among positive recipients decreases the owner's left sides. Only comparisons against this pile can worsen. For another positive recipient both terms of the adverse comparison are individually nonpositive after removal by the first cap and the maximal-length choice. Ties give weak inequalities. A zero recipient keeps the original own pile and faces rival piles containing all their original items, so original EFX applies even to an empty owner. The argument also covers the last positive recipient. Reversal provides one fixed list because every retained vector is feasible for every realization, independent of future masks.

Two boundary checks illustrate why the details matter.

* With $m=0$, all initial caps equal one and the all-ones vector works for every box. A second item for any agent is ruled out at zero. This tests the vacuous convention and attains the length bound.
* Take two agents with both endpoints one. Start with two items cheap only to the first agent on her pile and one cheap only to the second on his. The starting allocation is EFX throughout. The vector $(1,1)$ is feasible, but $(1,0)$ fails at price one because the first pile would have length three against one. Thus arbitrary removals need not preserve feasibility. The prescribed rule removes the first owner's addition from $(1,1)$ and avoids the failure.

## Reviewed source

```
9c7473523a7ab4c1c246c2542a0b1bbcab3507d19334879929878f2e1e4ff9d1  ../reserve/RESULT.md
```
