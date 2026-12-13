# Personalized prices with a fixed gap

12 December 2026 · Further hand proof following [the finite test](manuscript.tex)

**Theorem.** Fix a positive integer $c$. For each agent, normalize the high cost to one and allow the low cost to be chosen independently in $[0,c/(c+1)]$, including zero. If there is any $n$-agent failure of EFX, there is one with at most $2^{O_c(n^2)}$ items and positive rational prices of $O_c(n^2)$ bits per agent. Thus universal existence at each input population within this price range is decidable. For one fixed inventory of $t$ items plus an arbitrary number of copies of one mask, the same conclusion about decidability holds over the entire independent price range $[0,1]$, with polynomial bounds in $t+1$ for fixed $n$.

All deletions count, including deleting a free item. An identically zero agent or a row with equal positive prices can also be allowed in the first claim. Replace such a row by an all-high row of price one. EFX in the modified instance implies EFX for that row when restored, since it needed either no comparison or just the same comparison by pile lengths. The converse for the universal question follows by subclass inclusion.

The first claim does not give a uniform bound over all $c$. The full personalized question for unbounded inventories remains open here.

## Reducing the inventory

At fixed masks and counts, the set of price vectors admitting EFX is a finite union of closed sets, one per allocation and each described by the literal deletion inequalities. A failure therefore persists in a neighborhood within the price box. We can take all low prices positive, then rescale each row to $\{1,r_i\}$ with $r_i\ge 1+1/c$. In the unrestricted one-mask family take instead $r_i\ge1$. These normalizations do not change any EFX comparison.

Use minimum insertion from Section 8 to defer the universally low column. The proof applies separately to the costs of every observer. The next step uses [the aggregate reserve](AGGREGATE.md). To protect a row at both endpoints $0,c/(c+1)$ it suffices to have excess high count $D\le0$ and length excess $d$ with
$$
 D+cd\le c.
$$
This follows by evaluating the affine protection inequality at those prices.

In the aggregate lemma replace $K$ by $(2n+2)p+(c+1)h$. Within the mixed set, $D\le0$ and $d\le1$ suffice as before. Against a constant rival a mixed agent now has $D\le -K+2n+1+h\le -ch-1$ and $d\le h$. Constant observers are still envy-free. Here $m$ is the size of the mixed set and $h=\lceil(t+n-1)/m\rceil$ for $t$ exceptional items as in the aggregate lemma.

Put $B_c=32(c+1)n^2p$, $p=2^n-1$. In the test of Proposition 7 of the finite test draft, replace the right side by
$$
 B_c+\big(1+2n(c+1)/m\big)S_d .
$$
Here $d$ is the number of designated constant agents, $m=n-d$. If $d>0$ the lower bound on each sum of capacities is at least
$$
 \big((16(c+1)-4)n-3\big)p+(c+1)S_d/m
 \ \ge\ (2n+2)p+(c+1)h .
$$
We use $h\le S_d/m+n$. Thus the aggregate reserve applies.

For $d=0$ select masks with multiplicity at least $8(c+1)n^2$. Every row sees both labels among them. The three-or-more profile argument covers the full cube. With two profiles use two opposite columns as in Section 7. To see the required change, let the group sizes be $a,b$ and set $K'=(c+1)\max(a,b)+1$. Reserve $nK'$ of each opposite mask. Give each agent in the first group $K'-(c+1)b-s_i$ high items from the reserve, and in the second $K'-(c+1)a-s_i$. The added cross terms cancel in the two group totals because $a(c+1)b=b(c+1)a$. Hence all size offsets $\delta_i$ are unchanged from Proposition 6. The low quotas are nonnegative, being $K'+(c+1)b+\delta_i-z_i+s_i$ on the first group and its symmetric expression on the second. Against an opposite rival $j$, the owner's high advantage is at least
$$
 (c+1)n+\delta_j-z_j+2s_j\ge(c+1)n-2\ge cn.
$$
Size excess is at most $n+1$. This proves both endpoint tests. The stock fits the selection threshold.

Thus a reduced failure satisfies
$$
 S_{d+1}+B_c < (2+2n(c+1)/m)(S_d+B_c)
$$
for every $d<n$. As in Section 9, outside one mask there are at most
$$
 T_{n,c}=B_c\,2^n\binom{(c+2)n}{n}=2^{O_c(n)}
$$
items. This argument needs no picking reduction and the ratios may differ.

## Compressing several prices simultaneously

For a list of $t$ other items and a repeated mask $X$, fix their assignment and the support of the repeated counts. In (9) of the finite test each observer now has her own ratio $r_i$. Independently for each observer cut the bounded and unbounded price ranges as in Theorem 9, beginning at $1+1/c$ or, for the unrestricted family, at one. Include the starting endpoint, and use singletons for all cut points. A cheapest deletion is determined by the labels even at ties. For an unbounded row write $r_i=R_i+u_i$ with $R_i\ge t+2$ integral and $u_i$ in its chosen cell. Each difference constraint has constant magnitude at most $C=t^2+3t+2$ and each component of the slope vector has magnitude at most $t$. In the tail this uses $2t+2\le C$. 

Lemma 8 applies component by component to the vector of integer parameters. The proof uses only addition along paths, substitution of the total and division by a component size. Thus every assignment and support has a feasibility test composed of integer linear inequalities and congruences in
$$
 y=(z,(R_i)_{i\text{ in the tail}}),\qquad k=\dim y\le n+1.
$$
All moduli divide $L=\operatorname{lcm}(1,\ldots,n)$. In all inequalities, variable coefficients and constants have magnitude at most $3n^2(C+n)$. We must keep the verdict for every assignment, including those that fail.

Suppose an integer $y$ in the indicated domains yields failure. Keep its residues modulo $L$ and simultaneously impose the truth value of every inequality for every assignment, support and forest choice. A false inequality $a\cdot y\le b$ becomes $-a\cdot y\le-b-1$. Include nonnegativity and all tail lower bounds. This gives a finite system with bounded coefficients, admitting the original point. All congruences are preserved by the residues. The following elementary bound avoids any dependence on the number of inequalities.

**Integer point lemma.** Let $k\ge1$, $M\ge1$. Suppose a system of integral inequalities $a\cdot y\le b$ with all coefficients and constants of magnitude at most $M$ includes $y\ge0$ and has an integer solution with prescribed residues modulo $L\ge1$. Put
$$
 V=(k-1)!\,M^{k-1},\qquad U=kMLV+1.
$$
There is such a solution with every coordinate at most $k! M^{k-1}(M+U)$.

**Proof.** Choose the lexicographically least nonnegative solution with those residues. The rows of slack less than $U$ span dimension $k$. Otherwise choose $h<k$ independent rows spanning them and an invertible $h$-column minor. One further column gives a nonzero integer null vector $v$ by the signed $h$-minors on these $h+1$ columns, extended by zero. For $h=0$ take a unit vector. Every coordinate has magnitude at most $h!M^h\le V$. Choose the sign to make the first nonzero entry negative. Adding $Lv$ preserves the low-slack rows and changes every other left side by at most $kMLV<U$. This contradicts minimality, including the nonnegativity rows. Now solve any $k$ independent low-slack rows with right sides equal to their true values. These have magnitude at most $M+U$. Cramer's rule and the nonzero integer determinant give the claimed bound. $\square$

Use $M=3n^2(C+n)+1$. The new point still fails for every assignment and support. Choose a rational in each price cell by the mediant or the singleton itself. The denominators of the ratios $r_i$ before inverting back to low prices are at most $2\max(1,c,t)$, or $2\max(1,t)$ without the gap. For fixed $n,c$ the resulting count and ratio bounds are polynomial in $t+1$. In the population problem $t\le T_{n,c}$ gives $\log M=O_c(n)$ and $\log L=O(n)$. Thus the point bound and all ratio numerators have $O_c(n^2)$ bits. Enumerate the resulting finite domain to decide the universal question at this population and fixed gap. This proves both claims.
