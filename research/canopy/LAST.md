# Three distinguished owners

Let $A\subseteq V\setminus\{x\}$ contain $u,v$. Absorb $C,D$ into $A$ to obtain $A'$ still missing $x$. Then $A'\cap K$ contains $C,D$ but misses a member of the smallest minimizer $K$. Consequently $f(A'\cap K)\ge s+2$. Also $f(A'\cup K)\ge s+1$, improved to $s+2$ if $w\in A$ because this union then extends outside $P$. Apply (4) and $f(K)=s+1$ to obtain
$$
 f(A)\ge f(A')\ge
 \begin{cases}
 s+3 & w\in A,\\
 s+2 & w\notin A.
 \end{cases}                                                     \tag{6}
$$
In particular $V\setminus\{x\}$ still sees every nonempty item.

Start $x$ with two empty chores. Use Section 4 with $p=3$ and distinguished owners $u,v,w$ in that order, favoring earlier owners for larger piles. Each of these three takes at least two extra slots beyond her first one. Thus groups missing at least two need at most $s-1$ extras. Those missing just one need at most $s+1$ and meet the bound from Section 21. Groups with all three use (6).

## The exchange case

Restrict one slot per distinguished owner to items outside $N(H)$. As in Section 19, take $A$ to be those owners with unrestricted slots present in a Hall test. Include their full demands. There are no ordinary increments in this price range.

* **No distinguished owner in $A$.** If $A$ is nonempty, surplus covers three additional restrictions. For the restrictions alone, $u$ and $v$ each have at least two choices by (3), and $w$ sees at least two items in $U$ by Section 20. Those items are missed by $C,D,H$.
* **One distinguished owner in $A$.** Including two restrictions, there are at most $3+\lceil s/3\rceil$ extras. This is at most $s-1$ for $s\ge6$. At $s=5$ a shortage requires a tight $A$ containing $u$ or $v$, since $w$ takes just two extra slots. Then $A$ lies inside $C$ or $D$ and the restriction on $w$ reaches outside $N(A)$, covering the possible shortage of one.
* **Two distinguished owners in $A$.** If the missing owner takes at least three extras, including her restriction raises the requirement to at most $s+1$. Otherwise $s=5$ and the missing owner is $w$, so (6) supplies the required $s+2$.
* **All three.** Apply (6) directly.

This proves Hall and hence supplies the construction of Section 4. This completes the small-inventory cases.
