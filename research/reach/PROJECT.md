# Removing one or two groups

Choose a smallest overloaded group $T$. If none exists and $j\le0$, use $T=\varnothing$. Let
$$
 a=|T|,\quad M(T)=2a+u,\quad \delta=a+u-j,\quad R=V\setminus T .
$$
For a nonempty choice $a,u\ge1$ and $a+u\le j+3$, so $a\le4$ and $0\le\delta\le3$. The empty choice has $u=0$ and $\delta=-j$.

Call the $2a+u$ items internal. The outside items are exactly those visible in $R$. A proper group $Z$ in $R$ confines, when observers are restricted to $R$,
$$
 M_R(Z)=M(T\cup Z)-M(T)\le |Z|+3-\delta . \tag{3}
$$
If the residual problem has an overloaded group, adjoin a smallest such group to $T$, updating all parameters. Indeed if the new group has size $b$ and confines $2b+v$ outside items, then $b+v\le3-\delta$. This increases $\delta$ by at least two. There can be no second enlargement. After enlargement $a\le3$ since the new $u\ge2$. Thus all proper residual groups satisfy the cap of twice their size.

## Internal assignment

Give each member of $T$ a cheap internal pair and give
$$
                       d=\min(a,u,\delta)
$$
distinct members a third cheap internal item. For a smallest overloaded group, any nonempty subset of $z$ members sees at least $2z+u$ internal chores by subtracting the count confined to its complement inside the group. Thus any choice of the $d$ recipients works.

For an enlargement the original group has $\delta\le1$, hence $a+u\le3$ before enlargement. The added group likewise has $b+v\le3$. Each group can receive pairs and one third item from its own stock. The updated $d$ is at most two, since $a+u\le5$ after enlargement. These stocks are disjoint. Section 6 will change the assignment in a few cases, all without enlargement.
