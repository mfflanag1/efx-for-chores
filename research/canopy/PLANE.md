# Two missing items and an additional block

Take $j=2$ under the remaining hypotheses of Sections 13 and 17. Every pair of agents is contained in a plane, and the graph on nonempty items with edges for disjoint masks has no two vertex-disjoint edges. At most three vertices have degree at least two. Indeed if two edges meet at one vertex, every edge avoiding that vertex must join their other endpoints. Thus the edges form a star or a triangle, allowing isolated vertices.

## Revisiting the count

Fix $C$ as in Section 18 and suppose again that each second-kind class $D$ satisfies $f(C\cup D)\le s+1$. Every item outside $N(C)$ except possibly three meets all but at most one other nonempty mask. Such an item $z$ cannot be confined to one or two classes.

To see this, any group containing its whole mask sees at least $n+s+1$ items. Such a group has surplus at least $s+2$, whether or not it is proper. This rules out a single class, since adjoining that class to $C$ gives surplus at most $s+1$. Two second-kind classes cannot suffice either. Their blocks lie together in a plane by the pair property and absorption. For two classes, at least one coming from a line, adjoin $C$ to each class. These two groups have surpluses at most $s$ and $s+1$. They intersect in $C$ and share $z$ outside its neighborhood. By (4) the union has surplus at most
$$
                      s+(s+1)-(s-1)-1=s+1,
$$
another contradiction.

The $k+3$ items outside $N(C)$ would therefore give at least $3(k+3)-6>3k$ incidences, impossible. We obtain blocks $C,D$ in no common line with $f(C\cup D)>s+1$.

## The smallest and largest minimizers

The minimum surplus over groups containing both blocks equals $s+1$ by the pair property and absence of a common line. Let $K,P$ be the smallest and largest such minimizers. They exist by intersection and union, and $P$ is a plane. Choose $x\in K\setminus(C\cup D)$ and let $H$ denote her block. Since $P$ absorbs any block it meets, $H\subseteq P$.

Write $R=V\setminus P$ and $U=N(V)\setminus N(P)$. Then $R$ is nonempty, $|U|=|R|+1$ and every nonempty subset $S\subseteq R$ touches at least $|S|+1$ items of $U$. This follows by adjoining $S$ to $P$ and using maximality. We next find a block in $R$ sharing no line with either $C$ or $D$.
