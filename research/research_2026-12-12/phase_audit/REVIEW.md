# Independent audit of the unequal-ratio note

12 December 2026. The target is the 92-line version of PHASE_NOTE.md with SHA-256 `06e591fbaa1b9ccf81a3ace758ad613fb4abf5c764572e53b0b094557d7d03e9`. I found **no blocking proof or implementation error** in its unequal-ratio universal criterion, stated fixed-population obstruction, or explicit-input decision and reconstruction result. This review excludes literature priority and the common-ratio manuscript. EXTENSION.md contains new work by the reviewer and requires its own independent review.

## Adversarial read

* Lines 7–15. The quantifiers allow nonnegative inventories, ties and either population order. The two-agent numerical example works with strict inequalities. At $v=1$ the interval always contains an admissible point. At $v=2$ it contains 2.
* Lines 19–21. For an inverted pair $i$ in A and $j$ in B, exchange $\epsilon$ of $i$ for $\epsilon c_A(i)/c_A(j)$ of $j$. A's cost stays fixed and B's decreases. A small enough positive fraction suffices. The converse uses positive weights for every individual and works with empty sides and ties. It concerns fractional efficiency only.
* Lines 23–29. The open bands exhaust all intervals missing the stated points. The fixed-split capacity argument survives empty bundles and multiple H per owner. A pure-D pile uses $ku<k+1+1/(k-1)\le k+2$. A mixed pile has at most $(k-1)u+1<k+1$ units. The integer loss of two places suffices.
* Lines 33–37. The last addition to each pile is cheapest, yielding internal EFX. Rank-ordered expensive start vectors change coordinatewise by at most one expensive chore. Incrementing the least entry and sorting is order preserving on sorted vectors and commutes with constant shifts. For D retain deterministic ties so the earlier placements do not change, as the supplied script does.
* Lines 39–45. The Y lower bound on size holds even at $K=0$. At D all unchanged trims are bounded by the old minimum below $Q$. At X the old pile worth less than $Q$ to A has at most $Q-1$ items each worth at most $v$ to B. This remains valid at $v=1$.
* Line 47. Removing complete H rounds preserves greedy unit placements. When a unit could enter a size-$k+1$ unseeded pile, the shortest seed's current cost is at most its final cost $v+k-1\le k+1$. Prioritizing seeds in a tie is essential to this argument. The implementation's earliest-index tie rule works because the incomplete H round occupies the earliest indices. The old total is at most $b(K+1)-1$. Exceeding trim $vK$ after transfer would force all new sizes to be exactly $K+1$, impossible for that trim.
* Lines 49–59. For $N>aK$ the new count is at least $aK$. Otherwise the high and low counts still hold with only one old high pile. The strict old minimum forces a unit on every pile. Trim above $uK$ forces the extra unit in (1).
* Lines 61–67. Writing $L=qj+r$ with $0\le r<j$ gives $\lceil(L+1)/j\rceil=q+1$. Thus the key ceiling identity includes the endpoints. Internal EFX bounds the other low piles by $E$ and the high piles by $C$, and the deficient low pile itself uses at most $C$ units.
* Lines 69–74. A deficient high pile forces $L\ge1$ and $a-s-2\ge0$. The integer estimate at $u\ge2$ follows from $(L-1)(\lfloor u\rfloor-2)\ge0$. Pairing with an available low pile removes the one-unit slack. No monotonicity of the stop predicate is needed.
* Lines 78–82. Each observer may attain its minimum on a different pile. Guessing both lower bounds suffices. Any gap cut can be moved to an endpoint, so at most four choices suffice. The minimum-pair count, state count and menu size each contribute at most $(m+1)^4$. The total-cost pruning in decide.py is necessary for feasible minima and safe. For the general fixed-type extension retain explicit inputs and rational costs. For a region computation include both unit-price edges and all lower-dimensional cells.
* Lines 84–92. Finite checks have the appropriate scope. I did not import the author's scripts. The fresh decision tally matches the reported one. The priority question is outside this proof audit.

## Reproduction

Run here with assertions enabled.

```sh
c++ -O3 -std=c++17 -Wall -Wextra audit.cpp -o audit
./audit > audit.log
python3 -B decision_check.py > decision_check.log
```

The C++ checker uses scaled integers, explicit removal of each occupied class and direct inversion tests in D,H,X,Y order. Its oracle builds weak compositions into bundles, orders interchangeable owners and prunes witnessed conflicts. The scheduler uses a different tie order. Results follow.

* 203,840 positive base profiles cover all $1\le a,b\le4$ and at most 12 items at seven ratio pairs. Another 54 open-band obstructions were exhaustively checked.
* 330,312 proposed-extension runs include 12,000 seeded random cases. Another 30,024 direct transition probes exercise the B schedule. Branch counters aggregate probes and full runs and can overlap. The oracle found no allocation for 80 same-floor, 56 small-A and 36 small-B predicted obstructions.
* The Python checker uses an independent top-down DP, explicit removal and fully labelled assignments for two or three agents and up to six chores. The source grid gave 3,139 feasible and 11 infeasible. Four extra pairs including reversed and equal ratios gave 2,490 feasible and 30 infeasible. On the additional four-agent diagonal controls with three H, three X, three Y and split $(2,2)$, both procedures found feasibility at ratio 3 and infeasibility at 4.

The optional C++ `search a b u_num u_den v_num v_den max_items` mode scans only D,H,Y inventories with positive D,H. The exploratory logs are preliminary searches in that restricted family. The C++ integer bounds are sized for the included tests. The remaining fixed-split strip in EXTENSION.md is unresolved.
