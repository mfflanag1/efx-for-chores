# Protecting the returning four

Apply the core lemma of AC, Section 2, with $b\ge4$ and $l=b-1$. Its room condition $b-(\lfloor r\rfloor-1)l\le k$ holds. In the root, cycle and two-side long assignments the $l$ distinguished piles have lengths three and four. At $2\le r<3$ every ordinary pile contains an empty item and a cheap one. At $r\ge3$ exchange starts with empty singletons. Each pile costs at least three to the returning owner throughout. Here every residual empty item is originally empty because $T$ consumed all its internal items.

**The remaining AC case.** When both a root and a good pair are absent, AC Sections 5 and 6 give $l+1=b$ disjoint blocks partitioning the residual owners. There are $b-1$ common chores, each seen somewhere in every block. A block of size $g$ has $g+1$ additional visible chores seen only within it. Every nonempty subset of the block sees at least its size plus one of these, by surplus $b$.

Reserve one such local item per block except the last. In each sending block match the remaining local stock one per owner. Assign a distinct common item to one owner seeing it in each sending block. Rotate the reserved items among these same owners, shifting by one block. In the last block use all local items, giving one owner a second item. Append one empty item to every pile outside the rotation. The crossed piles are now triples, each with a local item and a foreign item. No residual rival sees both. Section 2 gives (1) in the residual problem, and each pile costs at least three to any returning owner.

Returning owners with triples leave two and the owner with four leaves three. Their own piles cost at least $3r$ to every residual owner and at least three to each other. Sections 15 to 17 treat $l_0>0$ and $u\ge2$.

## Computation

Use maximum matching and vertex deletions as in AH Section 12 to find a maximizing deletion. Minimizing $|N(A)|-3|A|$ by a flow cut, breaking ties toward smaller $A$, gives $V\setminus T$. Each walk and its two saved plans take polynomial space and time with back pointers. All earlier core algorithms used here are polynomial.
