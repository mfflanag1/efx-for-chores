# The extra edge

Assume $j\ge3$. In a multigraph on the owners let $e(A)$ count edges internal to $A$. On a selected set $P$ of size $p$ we seek degree three on two marked owners $u,v$ and degree two on the others, with no edges elsewhere. There are $p+1$ edges. Maintain
$$
                D(A)=f(A)-e(A)\ge s-1 \qquad(A\ne\varnothing). \tag{2}
$$
At $p=j$ this suffices for the long piles of Section 4. Indeed each edge contributes at most one plus its internal indicator to the endpoint count in $A$. Thus
$$
 2|A\cap P|+|A\cap\{u,v\}|\le j+1+e(A).
$$
We can fit these extra slots above the first slots, plus $s-j-2$ further slots anywhere. The demands of Section 4 have that form when $u,v$ have priority since $\min(s,hj)\ge j+2$.

## Starting with two or three owners

For nonempty $Q$ put $\rho(Q)=\min_{A\supseteq Q} f(A)$ and let $F(Q)$ be the largest minimizing set. Both $f$ and $D$ are submodular as internal edge indicators are supermodular. Minimizers containing $Q$ are closed under union and intersection. Adjoining an owner outside $F(Q)$ strictly increases $\rho$.

* If $\rho(uv)\ge s+2$, use three parallel edges on $u,v$. We abbreviate owner sets by concatenating their members.
* If $\rho(uv)=s+1$ and $\rho(uvw)\ge s+3$, use two edges on $u,v$ and one from each to $w$. A set $A$ containing $w$ and either endpoint has $f(A)\ge s$ by submodularity with $F(uv)$. Their union has surplus at least $s+3$ and their intersection at least $s-1$. This proves (2) in every case.

Sections 5 and 6 treat a successful start. Sections 7 to 14 handle its failure and justify the special matching used at $j=3$.
