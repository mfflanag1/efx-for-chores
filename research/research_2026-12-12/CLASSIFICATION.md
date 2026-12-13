# Two different ratios, fixed population sizes

Local theorem and proof map, 12 December 2026. Each of a agents of type A has costs $(u,1,u,1)$ on $(H,X,Y,D)$. Each of b agents of type B has costs $(v,v,1,1)$. Relabel so $u>v\ge1$. There is **no size ordering**. Call a split compatible if **every** choice of nonnegative integer item counts admits an allocation that is both EFX and fractionally Pareto optimal. For an individual instance the answer can still be yes even if the split is incompatible.

## The classification

For $v\le2$, let $j=\lceil 1/(u-1)\rceil$. Compatibility is equivalent to
$$
v\le 1+1/j.
$$
Indeed this is the largest member of $\{1+1/i:i\in\mathbb Z_{>0}\}$ at most u. The [first proof](PHASE_NOTE.md) proves both directions for every split, with the negative inventory in the fixed-split paragraph. For $u\ge2$ and $v\le2$ the test always passes.

For $v>2$ put $t=\lceil v\rceil$. In every row of the table require **both** $a\ge t-1$ and $u\ge t$. The additional conditions are necessary and sufficient together with those two.

| Size of the lower-ratio group | Additional conditions |
|---|---|
| $b=1$ or $b\ge t-1$ | None |
| $2\le b\le t-2$ | u is an integer, $u\le a+1$, $b\ge p+1$ and $a\ge(p+1)u-b-2$, with $p=\lceil 1/(u-v)\rceil-1$ |

In the last row p counts the positive integers K satisfying $K(u-v)<1$. Strictness matters at the boundary. With $(a,b)=(4,2)$ and $u=4$, compatibility holds at $v=7/2$ and fails at $v=351/100$. For the latter, $K=2$ gives the explicit inventory $(H,X,Y,D)=(5,0,3,29)$. With $u=5,v=23/5,b=3$, the first compatible a is 10. With $v>2$ no ratio pair works over **all** splits, because $a=1$ violates the first condition.

## Proof dependencies

1. The cut characterization, the $v\le2$ cases, the general transfer scan and the polynomial decision procedure are in [PHASE_NOTE.md](PHASE_NOTE.md). [Independent review](phase_audit/REVIEW.md).
2. The [first extension](phase_audit/EXTENSION.md) proves both universal necessary conditions above two, sufficiency in the first row and failure when $u>a+1$ in the second row. [Independent review](zero/REVIEW_EXTENSION.md).
3. In the second row the [noninteger obstruction](zero/REVIEW_EXTENSION.md) covers the remaining noninteger u. With $k=\lfloor u\rfloor$ it uses $H=k+b-2, X=0, Y=b+1, D=a+(a-k+1)k+1$. The pure-D count forces a one-unit discrepancy whichever side takes the critical H. The proof was rechecked against all three possible H ranges in this synthesis.
4. The [integer proof](strip/INTEGER.md) handles the remaining row, including endpoints. Its scan may change the number of H assigned to B after the first crossing. [Independent hand and oracle checks](phase_audit/integer_check.md).

Each proof is read with the hypotheses of its own region. The earlier notes' statements that later cases were open describe their scope when written. The results here concern **distinct** ratios. For a common ratio the efficiency cut permits splitting H and D simultaneously. The separate manuscript's common-ratio guarantees and counterexamples stand. A complete per-split classification on that diagonal is still open in this work.

## Executable checks

Run `python3 -B criterion.py` for 26 oriented formula controls. In Python, `criterion.classify(a,b,u,v)` accepts rational inputs and returns the universal verdict and, on failure, an explicit counterexample in the input order H,X,Y,D. The separate function `decide.solve(a,b,inventory,u,v)` solves an individual explicit instance including equal ratios. The latter is a reference implementation with high polynomial running time.

The integer scan's [construction test](strip/constructive.cpp) uses the [audit scheduler and direct checker](phase_audit/audit.cpp). It generates critical H steps satisfying necessary earlier rejections, and also tests boundary values with $K(u-v)=1$. Of 224,735 input probes, 87,201 reached the allocation checker. They include 21 cases moving additional H, 40,256 returning to the preceding B allocation, 1,044 moving D across the cut, 1,416 placing X strategically and 372 redistributing H within B. These are branch executions, which can include repeats. The checker validates the final inventory, literal EFX comparisons and absence of strict ratio inversions. All passed. An independent feasibility search checked 14 predicted failures, five controls, and 6,230 small D,H,Y inventories in compatible regimes. These finite checks support the arguments. They do not prove the classification for unbounded counts.

For scope, [Aziz et al.](https://arxiv.org/pdf/2211.00879) already exhibit failures of EFX with fractional efficiency. The new local claim concerns the exact positive and negative regions under the specific quantifiers above. No priority or publication-readiness claim is made.
