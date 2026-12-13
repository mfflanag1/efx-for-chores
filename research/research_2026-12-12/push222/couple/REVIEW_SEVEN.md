# Independent check for seven agents of types 3+2+2

12 December 2026. I checked the complete seven-agent table independently of the witness generator. The result is positive for all additive common-pair instances with this split and arbitrarily many chores. The table covers ratios at least 2. For lower ratios the small-ratio round robin applies as proved in [the six-agent review](REVIEW.md).

Run the commands below in this directory. The only proof input is `../seven/all.txt`.

```sh
shasum -a 256 ../seven/all.txt
clang++ -std=c++17 -O3 -Wall -Wextra check_grid.cpp -o check_grid
./check_grid 3 2 2 ../seven/all.txt
```

The input SHA-256 is `b8bb51a0ba045b07da45c29a0ac9e35997163f76c35b435346f793b8826789c5`. The output is recorded in [seven.txt](seven.txt).

| Check | Result |
|---|---:|
| Interval records | 532,350 |
| Distinct inventory and forced-row keys | 519,177 |
| Largest base multiplicity of one mask | 17 |
| Permuted records | 1,064,700 |
| Labelled residue vectors | 823,543 |
| Labelled inventory classes including infinite tails | 600,362,847 |
| Small classes discharged directly | 1,716 |
| Uncovered classes | 0 |

The interval endpoints are 2, 7/3, 5/2, 3, 7/2, 4, 5, 6 and infinity. All eight elementary intervals passed. For each record the checker verifies each deletion at both endpoints and the unit bound for every marked owner. Direct integer prices at finite endpoints and slope comparisons at infinity apply because each comparison with a fixed rival after a fixed deletion is affine.

The argument for the finite grid and its unbounded lift is the same as in [REVIEW.md](REVIEW.md) with the following substitutions.

* The words are ordered A,A,A,B,B,C,C. Only the identity and exchange of B and C preserve these population sizes. The checker constructs the actions from the supplied multiplicities, checks the cost incidence of every mask, and permutes both counts and marked rows. It uses all labelled residues and never presumes a canonical order of the keys.
* A round consists of seven copies of one mask. Seven mask-0 chores can always be restored as an expensive round. For each mask 1 to 6 the representative count ranges over 0 through 20, with 14 through 20 representing unlimited tails of the matching residue. Even for the first inventory of an infinite tail the checker requires the row marks for that mask. Direct addition of one round per selected mask preserves EFX by equal increments and the certified unit bounds.
* The finite grid has 7 × 21^6 classes. All 7^7 labelled residue vectors are checked at every interval using one bit per vector of six quotient states (0, 1, at least 2). The only small classes receiving a separate direct proof have zero quotients for masks 1 through 6 and at most six items before mask-0 rounds. There are 1,716 such classes. Common-cheap chores are restored by the cycle argument in [REVIEW.md](REVIEW.md).

The C++ checker also reproduced the independent six-agent Python counts in [six.txt](six.txt) using `./check_grid 2 2 2 ../core/all.txt`. Its general interface is `./check_grid a b c filename`, with all A-owned words first, then B then C. The contingent eight-agent interfaces are `4 2 2` and `2 3 3`. This seven-agent review does not claim those split tables have passed.
