# An outside block free of both line constraints

Consider a line $L$ containing $C$ and meeting $R$. Since $P\cup L$ has surplus at least $s+2$, while $f(P)=s+1$ and $f(L)=s$, equation (4) forces
$$
                     P\cap L=C,\qquad N(P)\cap N(L)=N(C).
$$
Thus $S=L\setminus C$ lies in $R$, touches exactly $|S|+1$ items of $U$ and sees nothing inside $N(P)$ except items of $N(C)$. The same statements hold with $D$ instead of $C$.

These sets $S$ are pairwise disjoint. For lines through the same block this follows from Section 18. Suppose two sets from opposite sides have nonempty intersection $I$. Surplus using only $U$ is at least one on every nonempty group in $R$. Both sets attain one, and hence so does $I$ by submodularity. Its remaining neighbors lie in $N(C)\cap N(D)$. But
$$
 |N(C)\cap N(D)|=2(s-1)-f(C\cup D)\le s-4.
$$
This would give $f(I)\le1+s-4<s-1$.

## Counting the two sides

Suppose the sets cover $R$. Let $R_C,R_D$ be the unions on the respective sides. Each side touches at most twice its number of members in items of $U$ by summing $|S|+1$. Hence the sum of the two neighborhood sizes within $U$ is at most $2|R|$.

Each of $N(C)\setminus N(D)$ and $N(D)\setminus N(C)$ contains at least four items, by the preceding intersection bound. An item of $U$ missed by $R_C$ has its whole mask on $R_D$, and is disjoint in mask from every item of $N(C)\setminus N(D)$. The analogous statement holds for an item missed by $R_D$. Thus at most one item of $U$ can be missed by either side. Two different missed items could be paired with two distinct items from the indicated differences, giving the excluded disjoint edges. Every item in $U$ is seen on at least one side under the cover assumption. The sum of the two neighborhood sizes is therefore at least
$$
                           2|U|-1=2|R|+1,
$$
a contradiction. Choose a block $E$ in $R$ outside both families. Such a whole block exists because the lines and plane are unions of blocks.

## What this gives

Choose representatives $u\in C$, $v\in D$ and $w\in E$. Any group meeting two of these blocks has surplus at least $s+1$, by absorption and the absence of a common line. A group meeting all three has surplus at least $s+2$ by maximality of $P$. Section 22 sharpens the latter bound when $x$ is omitted.
