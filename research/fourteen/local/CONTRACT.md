# Contracted groups by hand

This replaces Branch 2 of the [lower-test reduction](../low/RESULT.md). Keep its notation through the proof that $3\le t$ and $g(U)\le t+1$. No enumeration is needed.

Let $d$ count the blocks untouched by $U$, and let $c$ count **agents** in the touched blocks. Put $D=t+d$. There are $n=6+g(U)+d=10+z$ nonempty occurrences overall. Thus
$$
0\le z\le D-3,\qquad 3\le D\le6,\qquad c\le 6-D.
$$
Indeed each touched or untouched block of size $b$ expands its virtual column into $b+1$ original items. Only touched columns are included in $g(U)+|U|$.

Choose the two smallest groups among the $t$ groups in $U$. In each choose one owner and reserve two cheap occurrences for that owner from different contracted columns outside the other chosen group's neighborhood. This is possible because every contracted degree is at least three and different groups share at most one column. No one outside the owner's group sees both occurrences as cheap, including members of blocks since the columns are different.

We will use the following claim. Among the $6+z$ remaining nonempty occurrences one can choose $z$ disjoint pairs such that the two masks in each pair are disjoint. This is automatic for $z=0$.

## Counting forbidden pairs

Suppose $z\ge1$, so $D\ge4$. Count unordered pairs of remaining nonempty occurrences seen jointly as cheap by some agent. For this upper bound count a clique on each group's entire remaining neighborhood. A group of size $b$ begins with $b+2$ contracted columns, expanded by at most $c$ more occurrences. Subtract two for a chosen group. A touched block adds no further pairs in this count because a touching group has already counted the whole expanded column. An untouched block of size $b$ contributes a clique of size $b+1$.

We show that at most twenty pairs are forbidden. Initially the $D$ groups and untouched blocks need one agent each, leaving $6-D-c$ extra agents to enlarge them. Two of the groups lose two items each. In bounding sums of binomial coefficients we may put extra agents on the largest unrestricted base size, since $\binom{v+1}2-\binom v2=v$.

* For $c=0$, the base sizes after the two deductions are $1,1$ and $D-2$ sizes at most three. With $6-D$ extra agents this gives at most $\binom{9-D}2+3(D-3)$, namely $13,12,12$ for $D=4,5,6$.
* For $c=1$ the base sizes are at most $2,2$ and $D-2$ sizes at most four. The bound is $2+\binom{9-D}2+6(D-3)$, namely $18,20$ for $D=4,5$.
* For $c=2$ one has $D=4$ and all groups and untouched blocks are singletons. If the two touched agents form separate blocks, at most one group meets both virtual columns since different groups share at most one column. Starting from sizes $2,2,4,4$ at most one size increases by one. This contributes at most $2+12+4=18$ pairs.
* If the two touched agents form one block, its virtual column expands to three items. If exactly one group meets it, start with sizes $1,1,3,3$ and increase one size by two, giving at most $13$ pairs. If at least two groups meet it, break the tie in choosing the two smallest groups in favor of two such groups. Both owners necessarily reserved their two ordinary items each since the virtual column is shared by the two chosen groups. Count the three pairs inside the expanded column once. Each remaining part adds at most seven pairs, since if touching it has at most five items including the three already counted, and if untouched it has at most three items. Thus the total is at most $17$.

For $z=1$, twenty forbidden pairs leave at least one available pair out of $\binom72=21$. For $z=2$, at least eight are available out of $\binom82=28$. Eight edges on eight vertices contain two disjoint edges since a pairwise intersecting family is a star or contained in a triangle. For $z=3$ necessarily $D=6,c=0$, so at most twelve pairs are forbidden. Choose any available pair on nine vertices. At least nine edges remain available on the other seven vertices, again giving two disjoint edges. This proves the claim.

## Filling the triples

There are $6-z$ unused nonempty items. Append one to each chosen pair. If its group is a singleton, any such item works. Otherwise take one outside its group's entire neighborhood. Here is why these choices exist.

If the second-smallest group has size at least two, there can be only three groups, since four would require at least seven agents. Their size pattern is $1,2,2$, $1,2,3$ or $2,2,2$. Thus $z\le1$ and each chosen group's expanded neighborhood has size at most five. At least $10+z-5-2-2z=3-z$ nonempty occurrences remain outside it after excluding the other chosen pair and the $z$ disjoint pairs. This permits distinct fillers.

Give the $z$ disjoint pairs to $z$ other agents. Pair each remaining nonempty occurrence with an empty one and distribute these $4-z$ pairs to the remaining agents. Every agent sees a high item in every rival pile. For normalized prices $x_i\in[0,1/2]$ and high price one, a rival pile therefore costs at least $1+x_i$. After any deletion the owner's pile costs at most $1+x_i$, since both triples contain two own cheap items. This proves simultaneous EFX. $\square$
