# Checks, dependencies and scope

**Exact interval certificates.** The file `examples.jsonl` records 2,838 distinct labelled profiles and allocations covering all ratios on 26,306 intervals and rays. Of these profiles, 2,642 have $j\ge s-1$ and 1,818 have $\lambda=s-1$. A standard-library verifier enumerated agent subsets, checked labelled partitions and tested 10,457,498 directed deletion comparisons. Each comparison for a fixed allocation is affine in $r$. Finite intervals use both endpoints. On a ray, the slope test uses prices zero and one. It also checked the $2r$ bound.

**Direct demand tests.** For 1,941 eligible profiles with at most eight agents we compared perfect matching against direct Hall inequalities for all choices of the triple owners, stopping at a feasible choice. In the marked case we tested every possible mark. There were 5,480 successes and 91 obstructions. The decisions agreed on all 5,571 tests. For the obstructions a separate bit-set computation checked the odd-component count in the original graph after deletion. We verified the resulting allocations directly.

**Constructed barriers.** We separately supplied 151 admissible deletion patterns with deficiency at least two, exercising both exceptional-owner exchange routines, one and two double suppliers, and zero and negative local minima. Of these 151 patterns, 106 are maximizing deletions (91 at deficiency two and 15 at deficiency four), while the 45 `special few` patterns have supplied deficiency two against true maximum deficiency four (testing the `avoid special` exchange path directly rather than asserting reachability under a maximizing deletion). In 31 cases with $s=5$ we also asked the matching solver to recover an obstruction. It need not choose the supplied one.

**Adversarial regression checks.** Following an independent Codex adversarial audit that exposed a false one-owner Hall claim in the earlier AG §15 draft, the bundled repaired AG module and this constructor were verified on the five-agent direct counterexample ($n=5, s=5, j=1, \lambda=5$) and six-agent projected counterexamples ($n=6, s=5, j=4, \lambda=4$ and $n=6, s=6, j=4, \lambda=5$) across all price regimes ($r \in \{2, 5/2, 3, 4, 5, 6, 7, 10, 10^{10}\}$).

## Dependencies

The archive contains the exact earlier proofs and implementations used in Sections 2 to 4.

* AC, *Chore EFX at the surplus boundary*, Section 2 for the core statement and Sections 3 to 8 for the completion rules.
* AG, *Chore EFX with a variable number of high chores*, Section 2 for the core statement and Sections 4 to 23 for its proof.
* For the general matching theorem see Michel X. Goemans, [Lecture notes on non-bipartite matching](https://math.mit.edu/~goemans/18433S15/matching-nonbip-notes.pdf), MIT 18.433, Theorem 2.1 and the matching algorithm.

This is a local research draft. Its proof uses the earlier mathematical arguments. The computations test implementations and provide examples. They were produced in the same research session. Independent mathematical review remains pending. No efficiency guarantee in the Pareto sense or unrestricted existence claim follows.
