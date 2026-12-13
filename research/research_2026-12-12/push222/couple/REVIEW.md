# Independent verification of the 2+2+2 result

12 December 2026. I found no invalid comparison, missed ratio interval, or uncovered inventory in the six-agent certificate. This review concerns **three types, two agents each**, with additive costs in the same positive pair. It relies on no bound on the number of chores and makes no priority claim.

## Replay and results

Run `python3 -B audit.py` from this directory. The checker uses only the Python standard library and reads only `../core/all.txt`. The recorded output is `audit.json`. The input SHA-256 is `1cb4049f83721fc54ad54c619327789b0069c58a2628a38742be34497f516170`.

| Quantity | Independent result |
|---|---:|
| Interval records | 69,667 |
| Distinct pairs of inventory and forced rows | 67,487 |
| Applications of all six row permutations | 418,002 |
| Labelled vectors of seven residues | 279,936 |
| Labelled inventory classes, including infinite tails | 204,073,344 |
| Classes solved directly by at most five residual chores | 792 |
| Uncovered classes | 0 |

The elementary ratio intervals have successive boundaries 2, 5/2, 3, 4, 5, 6 and infinity. Coverage was checked separately on each of these six intervals. Different records can certify the same inventory at different ratios. A record for which all three rows satisfy the unit bound need not cover the entire ratio range.

## Local checks

A record gives a three-bit force mask F, rational endpoints, and six words for owners A,A,B,B,C,C. A chore's three-bit mask specifies which rows pay one. The other rows pay r. The checker derives the entire inventory from the words. It verifies the alphabet, owner count, endpoint domain and ordering, and that the base has fewer than six copies of mask 0 and fewer than eighteen copies of each other mask.

At each finite endpoint p/q it assigns integer prices q and p. For each row it checks every individual deletion from both of that row's piles against the minimum cost of all six piles. If the row belongs to F it also checks own cost minus q against that minimum. At the endpoint 1/0 these prices test slopes. For each fixed deletion and each fixed rival, the difference is affine. Testing all comparisons at the endpoints is sufficient even when the cheapest rival changes with r.

Each of six permutations simultaneously relabels the cost rows, the owner pairs and the bits in the masks, including F. The checker explicitly verifies that each action is bijective and preserves every row's cheap/expensive incidence. It applies all six actions to each record. No canonical inventory or canonical force choice is presumed.

## Why the unbounded lift works

Add copies of any masks whose cheap bits are contained in F, one whole six-item round at a time with one item per pile. In each observer's view the increment is the same on every pile. A row in F already satisfies the unit bound, which is preserved. Every item for an unforced row is expensive, so a nonempty owner's minimum removal cost stays unchanged. Initially empty owners, if any, have final trimmed cost at most their common increment. This proves EFX after all the additions.

Write the count of each mask k from 0 to 6 as s[k] + 6q[k], with 0 ≤ s[k] < 6. Mask 0 always allows arbitrary rounds. For each of masks 1 through 6 the checker distinguishes q=0, q=1, and q≥2. Equivalently the representative count takes all values from 0 through 17. A record with the same residues starts at some quotient e in {0,1,2}. It can cover a target state j precisely under the following sufficient rule for this round construction.

* Require e ≤ j.
* If e < j, require every cheap bit of k in F.
* If j=2, require every cheap bit of k in F even for e=2. This final test certifies all larger counts in the same tail.

The checker encodes the full set of 3^6 = 729 quotient states as bits in an integer, intersecting the six coordinate restrictions for each permuted witness. For each of the 6^7 residue vectors it takes the union of witness bits separately on every elementary ratio interval and then intersects the six interval results. All 729 bits must survive. This accounts for the full labelled grid of 6 × 18^6 classes.

For quotient state (0,0,0,0,0,0) only, if the seven residues sum to less than six, give at most one item per agent and restore mask 0 rounds. No other quotient state is admitted through that shortcut. The number of such classes is the number of seven-tuples of nonnegative integers with sum at most five, namely 792.

## End cases

The original inventory may contain mask 7. Restore these globally cheap items one at a time. Point every owner to the owner of a cheapest pile in its own view. Rotate a directed cycle so its members receive those cheapest piles. Give the new item to one cycle member. Its trim equals the old cost of its new pile, and all other owners retain acceptable piles. This deals with arbitrary common-cheap multiplicity.

The certificate applies for r ≥ 2. For 1 ≤ r ≤ 2 the manuscript's small-ratio round robin applies. For completeness, give the s long agents an initial pick each and then run q full rounds in the same order with the long agents first, where the total is 6q+s with s<6. Always choose a cheapest remaining item. Within either group, against a later picker a row never pays more, and against an earlier picker its excess is at most r−1. Pair all but its last pick with the earlier picker's choices in the subsequent rounds. The unmatched last pick costs at most r and the unmatched first rival pick costs at least one. This argument includes the initial round among long agents. Against a short, a long agent can remove its initial pick, a cheapest own item. Against a long, a short agent's possible excess in the full rounds is covered by the long agent's initial pick. These comparisons imply EFX and also handle empty rounds.

The six-agent certificate thus yields the claimed unbounded-inventory result. It does not address unequal ratios or populations with more than three cost rows.
