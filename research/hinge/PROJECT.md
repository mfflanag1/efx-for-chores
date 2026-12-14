# Concentrations beyond three slots

Let $u>0$ and take a largest maximizer $T$ in Theorem AL, of size $a$. Write $k=n-a$ and
$$
 l_0=j+a-M(T)=s-2-2a-u .
$$
The complementary owners see $k+s+l_0$ items with unchanged surplus, so $l_0\ge-2$. The complement is nonempty since $L<3n$. Its internal counts obey $M'(Z)=M(T\cup Z)-M(T)<3|Z|$ on nonempty sets by the tie rule. Each subset of $T$ touches at least three times its size in internal items by maximality.

**If $l_0\le0$**, give each member of $T$ a cheap pair and $d=\min(a,-l_0)$ of them a third. Put $b=s+l_0$. There are $k+b$ visible items and $k-l_0-d$ empty items in the residual problem. For $b\le k$ match one or two cheap slots per owner. Every proper group of size $z$ confines at most $z+b-\tau\le z+2$ items and singletons at most two. For $b>k$ match two or three cheap slots. Every proper nonempty group has size at most $s-2$ so sees at least twice its size. In both cases the totals fit and augmentation applies.

When there is one extra empty item, $a=1,l_0=-2,b=s-2<k$. Replace one cheap single with it and use singleton exchange. Append the final $k$ empty items one per pile. Balanced cheap bases give (1) directly. After exchange the old comparisons all increase by $r$, with old deletion costs at most $r$. Returning owners leave at most two and face no singletons.

**If $l_0>0$ and $u=1$**, proceed as follows. Give three cheap items to each owner in $T$, then augment to assign the last internal item to a fourth slot. Write $b=s-a-1$ for the new increment and $l=b-1$ for the index. We have $b\ge4$, $b<k$ and surplus at least $b$. The AC core hypotheses hold by $M'(Z)\le z+l$ on proper sets and the full count. We need each residual pile to cost at least three to the owner returning with four.
