# The finite lemma at fifteen visible items

**Lemma.** For six owners, fifteen visible items and (3), either there are three disjoint-mask pairs using six distinct items, some triple satisfies (4), or the twelve-item pattern of Section 11 is present. In the last case the three remaining items are unspecified in the lemma. The application uses $\lambda\ge4$ to force the five outer observers on each.

For a fixed active triple, call its complementary triple $W$. After checking (3), failure of (4) requires one of the following.

* Some nonempty subset of $W$ confines more items than its size.
* A four-set containing $W$ confines eight items.

Indeed a set containing just one active owner has size at most four. It would need at least its size plus four items. Two active owners make a violation impossible. This restricts the search to masks of size at most four.

## First proof by integer enumeration

The C++ program `probe.cpp` enumerates multisets of masks of size one and two, sorted by singleton multiplicities. It rejects excess internal counts, excessive length and three disjoint pairs. Each restriction persists upon adding items. It keeps the lexicographically largest multiplicity vector under owner permutations. The 495,092 prefixes reduce to 3,293 orbits.

Extend each prefix by masks of sizes three and four in nondecreasing order, stopping as soon as all twenty choices have failed. Every genuine obstruction survives until such a prefix. The following exact pruning rule accelerates this enumeration.

For each still feasible choice, the possible ways to destroy it are thresholds $M(Z)\ge b_Z$ as listed above. Write $d_Z=b_Z-M(Z)$ and discard thresholds exceeding the remaining item budget. Give a prospective mask $v$ weight $\max_{Z\supseteq v}1/d_Z$ for this choice, with empty maximum zero. Add weights across feasible choices. Any completion destroying them all has total weight at least the number of those choices, since each destroyed choice receives at least one. Bound later items by the largest weight still allowed by the order. All denominators divide 2,520.

Only four prefixes survive, each already of length twelve. They have exactly the form in Section 11. The program checks that structure before accepting. Section 13 gives a second derivation.
