# A small counterexample theorem for bi-valued chores

12 December 2026 · Conventional proof · Scope is EFX without an efficiency condition

Every item has an arbitrary mask of agents who see cost one. All others see cost $r\ge1$. For each item in the owner's bundle, deleting that item must leave cost at most that of every other bundle, in the owner's view. Empty piles are allowed. We prove a polynomial bound for a family with one freely repeated mask, then a singly exponential bound for a general counterexample at population $n$. The conclusion is conditional on failure. No failing instance is asserted.

## A projection lemma

Fix $n\ge2$, write $x_0=0$ and let $x_1,\ldots,x_n$ be nonnegative integers with sum $z$. Let $R$ be a nonnegative integer parameter. Consider any finite collection of constraints

$$ x_i-x_j\le c_{ij}+d_{ij}R,\qquad |c_{ij}|\le C,\quad |d_{ij}|\le D $$

with integral coefficients, indices in $\{0,\ldots,n\}$, allowing parallel constraints and including the nonnegativity inequalities. Feasibility as a function of $(z,R)$ is a finite disjunction of conjunctions of tests

$$
  \sigma z\le a+bR,\quad \sigma\in\{-1,0,1\},\quad |a|\le 3n^2(C+n),\quad |b|\le 3n^2D,
$$

together with congruences $z\equiv a'+b'R\pmod k$ for $1\le k\le n$. The description is effective.

**Proof.** At a feasible pair choose a lexicographically largest integral solution. It exists since each coordinate is at most $z$. Join two vertices by an undirected edge if some constraint between them has slack strictly less than $n$. There is at most one connected component disjoint from vertex zero. Otherwise take two such components $I,J$, numbered so the smallest index in their union belongs to $I$. Raise all variables in $I$ by $|J|$ and lower all in $J$ by $|I|$. The sum stays fixed. A changed difference is a crossing constraint with slack at least $n$ and changes by at most $|I|+|J|\le n$. This includes nonnegativity. We obtain a lexicographically larger solution, a contradiction.

Take a spanning tree in each component. Guess its edges, defining directed constraints and integer slacks $0,\ldots,n-1$. Root the component of zero there. Root the possible other component at any of its vertices and call its root value $y$. The tree equations express

$$
 x_i=p_i+q_i R+\epsilon_i y,\qquad |p_i|\le n(C+n),\quad |q_i|\le nD ,
$$

where $\epsilon_i=1$ on the free component and zero elsewhere. Set $P=\sum_i p_i,\ Q=\sum_i q_i,\ k=\sum_i\epsilon_i$. If $k=0$ impose $z=P+QR$ as two inequalities. Otherwise impose $z\equiv P+QR\bmod k$ and substitute $y=(z-P-QR)/k$. Check every original inequality, multiplying by $k$ when needed. The coefficient of $z$ is $0$ or $\pm1$. For $k>0$ the constant magnitude is at most

$$
 k[C+2(n-1)(C+n)]+n^2(C+n)\le3n^2(C+n).
$$

Here each tree path in either component has at most $n-1$ edges since both components are nonempty. The same argument gives $3n^2D$ for the slope. For $k=0$ the original tree substitutions and the sum equality obey the same bounds. Conversely any passing choice reconstructs an integer solution. No maximality or exact description of the unused edges needs to be checked. The possible guesses are finite. $\square$

## The family theorem

Let $E$ contain $t$ explicitly listed items and $X$ be one fixed mask. Test every instance $E+zX$ and every common positive ratio. Write

$$
 L=\operatorname{lcm}(1,\ldots,n),\quad
 H=3n^2(2t+2+n),\quad J=3n^2t,\quad H_0=3n^2(t^2+3t+2+n),
$$
$$
 R_*=t+3+2H+2L,\qquad
 Z_*=\max(H_0,H+JR_*)+L.
$$

**Theorem.** If this family fails EFX anywhere, it fails with $0\le z\le Z_*$ and a rational ratio at most $R_*$ with denominator at most $2\max(1,t)$. For each fixed $n$ the multiplicity bound is quadratic and the ratio bound linear in $t+1$.

**Proof.** Use the picking proof through ratio two, as given in Section 8 of the [reserve paper](../ordered_extension/manuscript.tex). For $r\ge2$ fix an assignment of $E$ into piles $E_i$ and a support for the integer counts $x_i$ of $X$. Encode that support by $x_i\ge1$ on it and $x_i=0$ off it, using vertex zero. The cheapest deletion $e$ in each nonempty pile is determined by these choices. The full set of literal EFX inequalities is equivalent to

$$
 x_i-x_j\le \left\lfloor\frac{c_i(E_j)-c_i(E_i)+c_i(e)}{c_i(X)}\right\rfloor .
$$

Empty owners need no test. The expression inside a floor is $a+br$ or $a+b/r$, with integral $|a|\le t+1$ and $|b|\le t$. A deletion among the listed items cancels one term, while deleting a repeated item adds exactly one after division. A solution can choose a different assignment and support at every pair $(z,r)$.

On $[2,t+2]$, cut at all roots of $dr\in\mathbb Z$ or $d/r\in\mathbb Z$ for $1\le d\le t$, keeping both endpoints and each breakpoint separately. On each cell the floors are constant of magnitude at most $t^2+3t+2$. The lemma with $D=0$ gives comparisons with integer thresholds in $[-H_0,H_0]$ and congruences whose moduli divide $L$. For $z>H_0$, replace it by the congruent number in $[H_0+1,H_0+L]$. This preserves every test for every assignment and support, hence also failure.

For $r\ge t+2$ let $r=R+u$, $R\ge t+2$ integral, $0\le u<1$. The reciprocal floors are $a-\mathbf 1_{\{b<0\}}$. The linear ones are $a+\lfloor bu\rfloor+bR$. Cut $[0,1)$ at all roots of $du\in\mathbb Z$ for $1\le d\le t$, retaining the singleton breakpoints. In a cell use $C=2t+2$, $D=t$ in the lemma.

Take the union of all threshold lines $a+bR$ across all choices on this cell, including their negatives and zero. At any integer $R\ge R_0=t+3+2H+L$, their order is fixed. Any two with unequal slopes are more than $L$ apart because slopes are integers and intercept magnitudes at most $H$. Parallel lines keep their exact spacing. Vertical comparisons with $\sigma=0$ have fixed truth by inclusion of the zero line.

If $R\ge R_0$ replace it by the congruent $R'$ modulo $L$ in $[R_0,R_0+L-1]$. Otherwise keep it. At $R'$ choose a nonnegative $z'$ congruent to $z$ modulo $L$ in the corresponding position among the lines. When $z$ lies on a line take its new value. In a gap between parallel lines keep its distance from the left endpoint. For different slopes and a changed $R$ the new gap has more than $L$ units of width, so use the first positive offset from the left endpoint with the right residue. For unchanged $R$ a bounded gap needs no adjustment. Above all lines use the first such offset. Zero is among the lines. All endpoints have unchanged residues, so this works, preserves every test simultaneously, and gives $z'\le H+JR_*+L$.

In both price ranges each rational breakpoint has denominator at most $\max(1,t)$. Choose the breakpoint on a singleton or the mediant of the endpoints of an open interval. This also works with the excluded upper endpoint $u=1$. The denominator is at most $2\max(1,t)$ and the ratio at most $R_*$. Thus the new instance has exactly the same feasibility verdict. $\square$

## General counterexamples

The hand proof of Proposition 7 in the [reserve paper](../ordered_extension/manuscript.tex) gives this reduction. For $n\ge2$ let $p=2^n-1$, $F_0=4n^2(2n+1)$ and

$$
 F_d=n(2n+1)(4n+2p(F_{d-1}-1)),\qquad
 T=(p-1)(F_{n-1}-1).
$$

If there is a counterexample, there is one with no universally low items and at most $T$ occurrences outside a single mask. Apply the family theorem with $t\le T$. Its bounds increase with $t$.

**Corollary.** If common positive bi-valued EFX fails at population $n$, it fails with at most $T+Z_*(n,T)$ chores and a ratio whose numerator and denominator are bounded by $2\max(1,T)R_*(n,T)$. Both bounds are $2^{O(n^2)}$. Indeed each step of the recurrence multiplies the preceding term by at most $2^{O(n+\log n)}$, there are $n-1$ steps, and $L\le n!$. The case $n=1$ never fails.

This gives a finite search with a concrete size bound. With the items represented by multiplicities, there are at most $2^n$ mask counts in a candidate inventory and $n2^n$ counts in a candidate assignment. Each has $O(n^2)$ bits. Enumerating both tuples and the rational ratio and testing all deletion labels uses deterministic time $2^{2^{O(n)}}$ and space $2^{O(n)}$ as functions of the population size. Within a single family and for fixed $n$, testing the displayed grid and enumerating allocations by counts takes polynomial time in $t+1$ for explicitly listed items. This does not assert polynomial time in the bit length of binary multiplicities or a feasible enumeration at six agents.
