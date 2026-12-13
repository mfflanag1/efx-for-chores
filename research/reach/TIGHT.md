# Breaking saturation

For two intersecting saturated groups with proper union, both intersection and union are saturated by supermodularity of $M$.

**A two-element mask $\{v,w\}$.** Choose a second item missing $w$, hence seen by $v$. If some saturated group contains $v$ but excludes $w$, choose the second item confined to the intersection of all such groups. This intersection is saturated since every union in the calculation excludes $w$. Its items must all meet the two-element mask. The first item breaks saturation for groups containing both owners, and the second does so for all others through $v$.

Now all masks have at least three observers. Every owner misses at least four items, since every witness $Z$ with $M(Z)>|Z|$ has at least three members. If two intersecting saturated groups have full union and intersection size $i$, that intersection confines at least $2i-1$ items since $L\le2n+1$. But $1\le i\le8-n\le2$, impossible. Consequently if $D$ is a smallest nonempty saturated group, every saturated group meeting it must contain it.

## A smallest saturated group

Suppose no item confined to $D$ meets any mask in just one observer. Then each meets every mask in at least two.

For $|D|=3$ there are six copies of $D$. Its members must miss at least twelve items in total, yet together miss at most $L-6\le9$. For $|D|=4$, eight copies of the full mask would similarly allow at most $2(L-8)\le14$ misses against sixteen required.

Otherwise there is a triple mask $X$ inside the four-set $D$. No triple mask inside $D$ can have four copies, since its members would together miss at most $L-4\le11$. Nor can a triple outside $D$ have four copies. It must meet $X$ in at least two owners, so the union with $D$ has size at most five and confines twelve, violating (2). Thus every owner misses at least five. The members of $X$ together miss at least fifteen, but at most $L-1\le14$.

Hence whenever saturation occurs we can choose a pair with unique observer using an item from $D$. This suffices by the containment property.
