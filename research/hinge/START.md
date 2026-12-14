# Assignments before adding the empty chores

For $1\le r<2$ use the picking order of AH Section 2. The first $s$ owners pick once, then everyone picks twice in two rounds in order. Each takes a cheapest remaining item. Among equal lengths the earlier owner wins termwise. The later owner compares all but her last pick with the next picks of the earlier one, leaving a difference of at most $r-1\le1$ before deletion. A long owner deletes her first, cheapest pick to compare termwise with a short owner. In reverse use the two full rounds. Lengths at most three give (1).

Assume $r\ge2$. We will first treat the three-slot cap $M(Z)\le3|Z|$. In this part include the auxiliary case $s=4,j=2,\lambda\ge3$. Write
$$
 \tau=\max(3,s-2),\qquad L=n+2\tau+c,\qquad
 c=2\text{ for }s\ge5,\quad c=0\text{ for }s=4 .
$$

**Mixed completion.** Suppose $j$ visible piles of size two or three have at most one item high to their holder and every rival misses at least one item on each such pile. All remaining piles are cheap singles or pairs. Give one empty item to each remaining pile. Every deletion costs at most $r+1$ and all rival piles cost at least $r+1$. One can also count separate fixed cheap triples among the $j$ piles provided each other owner misses at least one item on them. Fixed owners leave only two.

**Singleton exchange.** In partial EFX each waiting owner holds a singleton with a distinct cheap item reserved. She trades her singleton for a minimum pile in her view, possibly her own, then adds her reserved item. Her worst deletion leaves the previous minimum, at most $r$. A displaced owner now has a singleton. Other comparisons are preserved under the permutation and one increase. The other waiting owners retain singletons.

## Proof order

Sections 3 to 11 assume at most two private items per owner, where a private item is visible only to that owner. Section 12 removes this assumption under the cap. Sections 13 to 17 give the projection for larger internal counts.
