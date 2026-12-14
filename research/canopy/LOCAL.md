# Small groups and the third slot

For $j=2,3$ and $s\le n$, take a minimal proper $T$ with $M(T)>2|T|$ if one exists. By (1) its size $a$ is at most $j$. Give each member two cheap internal chores and $d$ of them a third. Hall follows since every nonempty $U\subseteq T$ touches at least $2|U|+1$ internal items. With $k=n-a$, $t=s-d$, the new missing count is $l=j+a-M(T)+d$.

* When $M(T)=a+j+1$ take $d=1$. When $M(T)=a+j$ take $d=0$. Then $l=0$ and $t\le2k$ since $n\ge5$ and $a\le2+d$ (at $n=s=4$ and $\lambda\ge s$, (1) improves by one so only $a=1,d=0$ occurs). Apply Section 12.
* The only other case is $j=3,a=1,M(T)=3$. Take $d=1$, so $l=2$, $t\le k$ and surplus is at least $t$. Proper internal counts are at most $|Z|+2$ and the full count fits three slots. Any final singleton is an originally empty item, since the triple consumed every newly empty item. Thus it costs $r\ge2$ to the returning owner.

The return comparison is as in Section 3. With no overload use Section 10. When $s>n$ remove only a two-agent group with six internal items at $j=3$ if present. Give it a cheap pair and triple, feasible by the three-slot cap on singletons. Then $l=0$ and $t=s-1\le2(n-2)$ since $s+3\le2n$.

## Three-slot compression when $s>n$, $j\le3$

Use the compression of Section 10 with the cap $M(Z)\le3|Z|$. For item-side Hall a shortage requires $q+l>3a+b$ and $l>b$. Thus $b\le2$ and $q+2l\ge3a+2b+2\ge3(a+b)$ with strict inequality unless $b=2$. At equality the union has three internal items per agent. The next section treats this case and the mandatory layers.
