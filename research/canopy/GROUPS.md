# When every increase is one

Work first on any universe $W$ of owners. Interpret $\rho,F$ within $W$. Let $F=F(Q)$ and $d=\rho(Q)$. Suppose every $y\in W\setminus F$ satisfies $\rho(Q\cup\{y\})=d+1$. Then the outside owners partition into $f(W)-d$ groups $C$. Each has a stock of $|C|+1$ items outside $N(F)$ seen only within $C$ among the members of $W$. These stocks partition $N(W)\setminus N(F)$. Every nonempty $A\subseteq C$ sees at least $|A|+1$ of its stock.

**Proof.** Each largest minimizer $H_y=F(Q\cup\{y\})$ contains $F$ by submodularity and maximality. Distinct $H_y,H_z$ have union of surplus at least $d+2$, since neither can contain the other. The intersection contains $F$ and has surplus at least $d$. Equality follows, so the intersection is exactly $F$. Furthermore
$$
 f(A)+f(B)-f(A\cap B)-f(A\cup B)
   =|(N(A)\cap N(B))\setminus N(A\cap B)|.
$$
Thus the neighborhoods of distinct minimizers intersect exactly in $N(F)$. Take the distinct $H_y\setminus F$ as groups. Subtraction gives their stock sizes, and summing gives the number of groups. For the last assertion apply $f(F\cup A)\ge d+1$.

## How the partition arises

Suppose $j\ge3$ and neither start of Section 5 exists. Every pair has rank at most $s+1$, and every pair of rank $s+1$ has only unit increases outside its largest minimizer. This gives $j-1$ groups. A singleton has rank at most $s$, since otherwise adjoining an outsider would give a stronger pair. A singleton of rank $s$ gives $j$ groups. If no pair has rank $s+1$, any singleton gives at least $j$ groups by the same reasoning.

**Example.** With $n=s=6$, take four common chores, two private to each of four agents, four private to the last two jointly and two empty. Here $j=4$. A pair of rank seven can extend to ranks eight and nine. Four owners need rank ten for five internal edges. Treating two unit increases as sufficient would fail on this instance.
