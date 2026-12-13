# Construction and checks

To test $\lambda\ge s-3$, require one cheap item per owner and $s-3$ extra on each possible designated owner in turn. These matchings are equivalent by Hall to the stated surplus bound. By (2) it then suffices to search proper groups of size at most four for overload. One enlargement suffices and at most three waiting singles need be chosen in the last round. There are at most two active owners in Section 8. Hence slot matchings and bounded choices give a polynomial construction. The checks on rational prices use polynomial bit length.

## A case needing two recipients

For six owners, take nine copies of mask $15$, five copies of mask $51$ and four zeros. Bit $i$ means that owner $i$ sees the item, starting at zero. Here $s=6,j=2,\lambda=3$. The first four owners confine nine items. Only owners zero and one there see the five outside items. Three transfers cannot be matched and every outside pair is seen by both. At $r=10$ the constructor gives the following piles in order, indexing the input from zero.
$$
(0,1,9),\ (2,3,10),\ (4,5,17),\ (6,7,16),\
(11,12,13,15),\ (8,14).
$$
The same piles work for every $r\ge2$. The last owner takes the unused internal item and one empty.

## Verification scope

A separate verifier checked 5,443 labelled profiles on 38,723 intervals and rays, including 3,372 profiles at the surplus threshold. It checked the hypotheses, complete partitions and 10,373,662 directed deletion comparisons including the ceiling in (1). Fixed allocations give affine inequalities, so endpoints and the slope on the final ray suffice. A further 735,176 exact comparisons tested the transfer cases and price boundaries.

An independent program for Section 6 checks the outside incidence alternatives by counting transfer patterns and testing residual Hall bounds. For five outside items in the third row, exactly 216 of the $16^5$ labelled incidence patterns need the final alternative. This is a count of patterns on the removed side. The allocation tests are samples. The programs were developed in one session. The proposed theorem awaits independent mathematical review.
