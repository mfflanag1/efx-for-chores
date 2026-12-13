# A coupled-partition proof for five agents of at most three types

Local research result, 12 December 2026. This note and its exact certificates stand apart from the publication manuscript.

**Theorem.** Let five agents have three rows A, B and C with multiplicities (2,2,1) or (3,1,1). Every chore costs each agent either 1 or a common real r ≥ 1. A complete EFX allocation exists for any number of chores. Moreover, its partition admits an EFX matching for at least one of the two replacements C→A and C→B. For (2,2,1), C may even have any nonnegative monotone cost function. The proof also allows repeated rows, so it covers all five-agent common-pair instances with at most three rows. For two distinct rows the population splits 4+1 and 3+2 refine into 3+1+1 and 2+2+1, respectively.

The theorem leaves five agents with four or five distinct rows open. The finite tables certify only the two stated multiplicities. The reductions in Steps 1–4 apply to general (a,b,1) with a ≥ b ≥ 1 and n = a+b+1.

## 1. Simultaneous matchings and common cheap insertions

For a fixed partition, a pile is acceptable to a row if its cost after every possible single removal is at most the cost of each pile in that row. Empty piles are acceptable. A cheapest pile is acceptable by monotonicity. A partition admits EFX for both the actual population and at least one population obtained by replacing C by A or B precisely when it has an actual EFX matching whose C pile is acceptable to A or B. Indeed, change just that owner for sufficiency. Conversely, every pile in any surrogate matching is acceptable to at least one of A and B.

Project onto the A and B rows only. Write H, X, Y, D for the four respective cost pairs (r,r), (1,r), (r,1), (1,1), assigning consistent labels when r = 1. Remove every D. The following refinement of [Kobayashi, Mahara and Sakamoto, Lemma 4.2](https://arxiv.org/pdf/2305.04168#page=10) restores these chores one at a time while preserving the simultaneous property.

Suppose an actual EFX matching has a C pile acceptable to A or B. Let each agent other than C point to the current owner of one of its cheapest piles. If there is a directed cycle (including a self-loop), give each member its chosen pile and then append D to one of these agents. Removing a cheapest chore from the enlarged pile costs exactly its old cost, since D is cheap to the new owner. Every unchanged owner's inequalities only improve or stay the same. C's unchanged pile is still acceptable to its former surrogate type.

Otherwise every directed path ends at C. Append D to C's pile. At least one agent pointed to C, and the enlarged pile is acceptable to that agent by the same cheapest-pile argument. If C accepts the enlarged pile, keep the matching. If C rejects it, C has a cheapest pile elsewhere in the new partition. Give that pile to C. From its former owner follow the old directed path to C, giving each agent on this path the pile it pointed to, including the enlarged last pile. Each such agent accepts the assigned pile. C's new pile remains acceptable to its former owner, since the only modified pile grew. This establishes the invariant, allowing the surrogate type to change between insertions.

## 2. Coupling and a finite reduction

After setting D aside, consider two partitions of the same inventory. Index each from 0 through n−1. At indices 1 through a the owner is A, and at indices a+1 through n−1 the owner is B. At index 0 the owner is A in P and B in Q. Require each surrogate assignment to be EFX. In addition, require coordinatewise containment of the (X,Y,H) counts

* P[i] ≤ Q[i] for 1 ≤ i ≤ a,
* Q[i] ≤ P[i] for a < i < n.

These relations hold for the actual sets of labelled items after an appropriate choice of labels. For each projected class, give a distinct set of labels to the smaller pile at every matched index and use the same labels in its counterpart. The requested sets are disjoint and fit because their total size is bounded by the inventory in either partition. Complete the two partitions independently with the remaining labels, including position 0.

Choose a cheapest pile for C among all piles of both partitions. If it belongs to a type that occurs in surplus (A in P or B in Q), C can replace its owner. Otherwise its matched counterpart is a subset and is also cheapest by monotonicity. C can replace the counterpart's owner who belongs to the surplus type. The other owners retain their acceptable piles in the chosen partition. This proves the simultaneous property for every labelling of the inventory by C costs. It never requires a common cheapest index in the two partitions.

For an original count z of X or Y use the residual z if z < n and n + (z mod n) otherwise. Write x,y for these residuals and h for the H count modulo n. When x ≥ n, require additionally that every A owner in both partitions satisfies the **unit bound** (own cost minus 1 is at most every pile cost). Impose the analogous requirement on every B owner when y ≥ n. Each removed round can now be restored by adding one item of that class to every pile, in both partitions, before choosing labels. The vector inequalities persist. In any row receiving a cheap round, the unit bound held before the additions, hence still holds by equal cost increments. In any row receiving only expensive additions, each nonempty owner's trimmed cost increases by exactly the common increment. An initially empty owner's final trimmed cost is at most that increment. Thus EFX holds throughout, even for unbounded counts. It suffices to find these certificates over 0 ≤ h < n and 0 ≤ x,y < 2n, or solve the corresponding full inventories directly.

When a=b we may relabel A and B so x ≥ y, ordering by the residual counts. No assumption on which original count was larger is needed.

## 3. Direct marking families

If x ≥ n, h ≥ b and b+1 ≤ h+y ≤ n, solve the entire family directly as follows. Here y<n, so no Y rounds were reserved. Keep all original X, and leave only full H rounds aside. Place each of the h+y expensive items for A in its own pile as an unlabelled seed. Add all X one by one to piles cheapest for A. Every pile is A-acceptable by considering its last addition, or its single seed.

Seeded pile sizes differ by at most one. For r>1 every unseeded pile has at least the size of the largest seeded pile. Indeed, if the latter has k ≥ 1 X items, the cost immediately before its last addition was r+k−1 ≥ k. This proves that every unseeded pile has size at least k, and if r>1 integrality gives at least k+1. At r=1 the A and B rows coincide and all piles can be made simultaneously acceptable by balancing their sizes. When k=0 every unseeded pile receives an X because there are at least n of them.

For r>1 let K be the size of the (b+1)-st smallest seeded pile. There are at most b seeds in piles shorter than K, so all y seeds to be declared Y can be placed among piles of size at least K. The other seeds become H. The b+1 smallest seeded piles are B-acceptable. Each has trimmed cost at most (K−1)r, and every pile contains at least K−1 items expensive for B. Restore the H rounds evenly, which preserves both acceptance statements. Now C takes a cheapest pile, B receives b of the remaining acceptable piles, and A receives the rest. The C pile is A-acceptable. The transposed case exchanges A with B, x with y, and a with b.

## 4. Exceptional family when b = 1

For b=1 the residual h=0, x=n−1, y=n+1 means the full counts are n−1 X, n+1+kn Y and tn H, with k,t ≥ 0. At this step C has common-pair costs. Every pile below receives k additional Y and t additional H. Whenever choosing a specific pile for C, put the t cheapest H for C into it. This addition has no greater C cost there than on any other pile.

First form n−1 piles XY for A and one pile YY for B, with the uniform additions as stated. This is EFX for the surrogate. If C finds some X cheap, choose its pile and give it k+1 of C's cheapest Y items. This is a cheapest pile for C. If every X is expensive for C but some Y is expensive for C, reserve one such Y for the B pile and give one A pile k+1 cheapest remaining Y items. This A pile is again cheapest for C, since the reserved Y in B costs the same as X. In each case C can replace an A owner.

It remains that C agrees with B on every X and Y. Use A with n−2 owners and B with two, including the position for C.

* If 1 ≤ r ≤ n−1 put s = max(2,ceil(r)). Give the two B positions YY each. Give A one pile of s X items, n−1−s piles XY and s−2 single Y piles. Every A trim is at most r, and every pile costs A at least r. Each B trim is 1.
* If r > n−1 give the two B positions the n+1 Y items as evenly as possible. Give A one XX and n−3 single X piles. A trims are at most 1. The largest B trim is floor(n/2), at most both the smaller B pile's cost and r.

Add the k Y rounds and the t H rounds. B and C both hold at least one Y, so their trim removes one unit even after the H additions. The C position has no more H cost in C's view than any rival. Thus C can replace its B surrogate. This handles n ≥ 3, including n=5.

## 5. The finite certificate

For n=5 no cases remain outside the following exhaustive table and Steps 3–4. The theorem follows by Steps 1–2. Each interval is closed at its finite endpoints.

| Population | Residual triples after symmetry | Marking | Exception | Certified triples | Identical P,Q records | Distinct P,Q records |
|---|---:|---:|---:|---:|---:|---:|
| 2+2+1 | 275 | 40 | 0 | 235 | 242 | 21 |
| 3+1+1 | 500 | 85 | 1 | 414 | 459 | 59 |

Run `python3 -B verify.py` in this directory with Python 3.9 or later. It reads `pair_221.txt` and `pair_311.txt`. Its report is recorded in `verified.json`. Each row consists of a,b,h,x,y, a bitmask indicating native-round unit bounds (bit 0 A, bit 1 B), rational lower and upper endpoints as numerator-denominator pairs, then five triples for P and five for Q in the index order of Step 2. Triples are X,Y,H counts. The upper endpoint 1/0 denotes infinity.

The checker independently enumerates the required residual inventories, checks exact equality of the key sets, and verifies gapless interval coverage from 1 to infinity. It checks all pile counts, containments, every individual removal class for every owner, and all required unit bounds. For an endpoint p/q it uses prices q,p, giving integer tests for every fixed removal and comparison. At infinity this evaluates the coefficient of r. Each difference is affine, so the two endpoint tests cover the entire interval. No random tests, numerical optimizer or search completeness assumption enters this argument.

To regenerate the two tables, compile `clang++ -std=c++17 -O3 generate.cpp -o generate`, then run `./generate 2 2 > pair_221.txt` and `./generate 3 1 > pair_311.txt`. The generator first searches for identical partitions and then for pairs with the required containments. It is a witness finder. Its failure on any other population would be inconclusive.
