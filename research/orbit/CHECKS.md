# Verification and limits

**Labelled interval certificates.** A separate standard-library verifier checked 2,778 distinct profiles on 8,591 intervals and final rays, including 765 profiles at $\lambda=s-2$ and 1,148 with six agents and seventeen chores. It enumerated nonempty agent subsets, checked the partition and tested every own deletion against the minimum rival cost and $2r$. This represents 2,458,930 directed comparisons. Each inequality is affine at fixed piles, so two finite endpoints suffice. At infinity we test the slope with cheap and high prices zero and one.

**Matching tests.** On 1,980 eligible profiles with at most eight owners, direct Hall tests over candidate sets of triple owners agreed with the graph on 1,948 perfect matchings and 32 failures. A separate bit-set computation checked each exhibited graph deletion. Another test supplied 263 deletion patterns, including 12 repairs of a singleton shortage and 12 repairs of a pair shortage. The matching algorithm need not choose these deletions.

**Four-owner census.** A separate C++ program enumerated all nondecreasing words of length ten or eleven on masks 1 through 15, keeping the owner labels fixed. It filtered by the residual surplus and three-slot cap. With a universal observer it checked the prescribed demands directly. Otherwise it looked for a visible triple with at least two items cheap to its owner and at least one missed by every rival. The remaining visible items must fit two or three slots per other owner. It tested both sides of Hall on all subsets. All retained cases without a universal observer admitted such a triple.
$$
\begin{array}{rrrrr}
 \text{Visible}&\text{Words}&\text{Retained}&\text{Universal}&\text{Triple}\\\hline
 10&1,961,256&833,197&29,649&803,548\\
 11&4,457,400&1,202,635&33,611&1,169,024
\end{array}
$$

The archive includes notes AC, AG, AH and the five-agent manuscript. The prior five-agent tables are a separate dependency and were not regenerated here. All new checks were developed in the same session. Independent mathematical review is pending.

At $j<s$ the lowered threshold is open in general. Section 12 can send an instance there even if it started with $j\ge s$. No unrestricted six-agent, general common-pair or Pareto claim follows.
