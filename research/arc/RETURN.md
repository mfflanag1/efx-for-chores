# Boundary cases for AJ

If $n=s$, the $3n-1$ visible items fit three cheap slots each by item-side Hall. This gives triples and one pair. If the pair owner sees two items of one triple, transfer both to her for a marked success. Otherwise append the empty item to her pair. She leaves $r+1$ and sees every triple at cost at least $2r+1$. The other owners leave two.

**Private triple.** If three items are private to one owner, give her all three. The residual parameters are $n-1,b=s-1,l=b-1$. No new item becomes empty. The three-slot cap persists by adjoining this owner to every test set, and the surplus is at least $b-1$. The other cap $M(Z)\le2|Z|+b$ follows on proper nonempty sets by complementation, which gives $M(Z)\le|Z|+b$, and on the full set by population size. For $b\ge5$ apply the upper lemma of AH. Its only possible final singletons are original empty items. The returning owner leaves two and costs $3r$ to every other owner.

## Four increments

The remaining case has $b=4,l=3,\lambda\ge3$. With a further private triple remove it as above and use the AC core with three increments, index two and surplus at least three. Again any singleton is originally empty. Equal population and increment was covered above.

Otherwise redo (2) with excess sum $7+h-d-I$. For $d\ge3$ take threshold three. Equation (3) has constant one in place of three, and positive excess sum $4+h-I-\alpha$. For a nonisolated test only four unit classes with $h=0$ are possible. For $p=3-d>0$ the right side of (4) becomes one. Thus $h=0$, with at least four classes at $p=1$, no case at $p=2$, or two sides of excesses three and four at $p=3$. Three single reservations suffice in the many-class cases since the remaining surplus is at least two and private counts are at most two. The two sides use Section 5.

In the isolated paired case $h+\alpha+F=1$, so each component has at most $2-h$ of the $3-h$ unfixed triples. Sections 7 to 9 apply unchanged. All matching and cut computations are polynomial by AH Section 12.
