# A singly exponential bound outside one mask

12 December 2026 · Hand proof

Use the [reserve note](../ordered_extension/manuscript.tex) for the binary potential lemma (Section 2), the all-mixed and opposite cases (Sections 3–7), and the two elementary preliminary reductions (Section 8). We count occurrences, allowing any multiplicity on each mask.

## An aggregate reserve

The high cost is normalized to one and the low cost is independently $x_i\in[0,1/2]$. Write $H_i(P)$ for the high count. Protection of an owner against a rival requires her own cost minus $x_i$ to be at most her cost for the rival. This suffices for all deletions including free ones. With $D$ the excess in high counts and $d$ the excess in lengths, the endpoint tests are $D\le0$ and $D+d\le1$.

Designate a nonempty proper set of agents as constant and choose a label for each. An exceptional occurrence is one not respecting every designated label. Let $t$ count the exceptions. Let $M$ be the other $m$ agents, $1\le m<n$, and $p=2^n-1$. Assume at most $p$ masks, as after deleting the universally low mask. Select every ordinary mask $u$ with multiplicity $N_u\ge8n^2$. Put
$$
 w_u=\left\lfloor N_u/(2n)\right\rfloor-2,\quad
 \ell=2n+2,\quad h=\lceil(t+n-1)/m\rceil,\quad K=\ell p+2h.
$$

**Lemma.** Suppose for every $i\in M$, each of the two labels has $\sum w_u\ge K$ on the selected masks carrying that label for $i$. Then a single protected allocation works throughout the independent price range above.

**Proof.** Begin every reserve pile with $w_u+2$ copies of each selected mask $u$. For each $i\in M$ independently, choose integers $b_{iu}$ between $\ell$ and $w_u$ with sum $K$ over her low masks and also sum $K$ over her high masks. This is possible since $w_u\ge4n-2\ge\ell$, the lower sums are at most $\ell p$, and the upper sums suffice by hypothesis. Add $b_{iu}$ copies to her initial count on each low mask and subtract that many on each high mask. This specifies how much stock to set aside, and every pile still has the same length. Each entry is at least two, and at most $2(w_u+2)$, so the aggregate stock is available.

In observer $i$'s view, her own high count has fallen by $K$ from the common starting pile. A constant rival has not changed. Any other mixed rival $j$ also removed $K$ high items in her own view and added $K$ low items. Compared to $i$'s new high count, $j$'s pile contains exactly
$$
 \sum_{u:\ i,j\ \mathrm{disagree}} b_{ju}
$$
additional high items in $i$'s view, counting only selected masks. Indeed any removal outside $i$'s high set or addition inside it contributes its magnitude. This margin is at least $\ell$ if their restricted rows differ.

Use the binary potential lemma on the largest multiple of $n$ ordinary items remaining, shared among all agents, then on the rest, including all exceptions, shared among $M$. Each mixed agent receives at most $h$ items in the second allocation. The lemma yields binary numbers in each allocation such that each directed high-count excess is at most the difference of the two owners' numbers. For $i\in M$ let $s_i\in\{0,1,2\}$ be the sum of her two numbers.

Choose one constant agent as donor. For each mixed agent $i$ swap $s_i$ original high items of her reserve for $s_i$ items from the donor that are low for $i$. Both labels exist. Two copies per entry suffice on the requester side. The donor starts with at least $4n$ copies per column and gives away at most $2m$ items in total. All outgoing items may therefore be marked in advance. Every constant observer sees identical labels on all exchanged items.

Within each identical mixed profile the high difference changes by $s_j-s_i$ and cancels the potential difference. For two different mixed profiles the rival's reserve changes by at most two, so the final excess is at most $-\ell+2+2\le0$. Lengths on $M$ differ by at most one. Against a constant rival a mixed owner has
$$
 D\le-K+2n+1+h,\qquad d\le h,
$$
using the donor's possible changes, the first potential difference and the entire extra load. These bounds give both endpoint tests. Constant agents see equal sizes and identical labels on the reserves and the ordinary full rounds. They get no extras themselves, so they are envy-free. $\square$

## A cumulative bound

In the common positive problem defer universally low items and handle $r\le2$ by picking. For $r\ge2$ normalize high cost to one. For each agent let $f_i$ count her less frequent label among the remaining items. Order them as $f_1\le\cdots\le f_n$, breaking ties arbitrarily. Write $S_d=\sum_{i\le d} f_i$, $S_0=0$, and $B=32n^2p$.

**Proposition.** If for some $0\le d<n$ and $m=n-d$,
$$
 f_{d+1}\ge B+(1+4n/m)S_d,
$$
then EFX exists.

**Proof.** For $d>0$ designate the first $d$ agents constant with their more frequent label. The number of exceptions $t$ is at most $S_d$. Each label of each other agent remains on at least $f_{d+1}-S_d-8n^2p$ selected occurrences after excluding exceptions and infrequent masks. Thus its sum of capacities is at least
$$
 (f_{d+1}-S_d-8n^2p)/(2n)-3p
 \ \ge\ (12n-3)p+2S_d/m
 \ \ge\ (2n+2)p+2h .
$$
The last inequality uses $h\le S_d/m+n$ and $n\ge2$. The lemma applies.

When $d=0$, keep every mask occurring at least $8n^2$ times. Each agent sees both labels on the selected masks, since fewer than $8n^2p$ occurrences could have been discarded. A single common mixed profile would require a universally low mask. For at least three profiles use the $7n^2$ reserve theorem. With just two, each must be low somewhere, so in the absence of a universally low mask there are two opposite columns. The stock $n(\max(a,b)+1)$ for the opposite construction is at most $n^2$. In every case restore the deferred items by minimum insertion. $\square$

**Corollary.** Any common positive counterexample at population $n\ge2$ implies one with at most
$$
 T_n=32n^2(2^n-1)\prod_{m=1}^n(2+4n/m)
$$
items outside a single mask. In particular $T_n=2^{O(n)}$.

**Proof.** In a reduced failure every test fails, so $S_{d+1}<B+(2+4n/m)S_d$. Adding $B$ to both sides gives $S_{d+1}+B<(2+4n/m)(S_d+B)$ since the factor is at least two. Iteration gives $S_n<T_n$. Except on at most $S_n$ occurrences every agent has her more frequent label. This specifies the single mask. If it does not occur, take any other available mask, as the inventory already has fewer than $T_n$ items. The product is bounded by $(6n)^n/n!\le(6e)^n$ and in fact equals $2^n\binom{3n}{n}$. $\square$

## A bound on the entire counterexample

Apply the family theorem of [the projection proof](SMALL_MODEL.md) with $t\le T_n$. In its formulas $L=\operatorname{lcm}(1,\ldots,n)$ is also $2^{O(n)}$. To see this, let $j=\lceil n/2\rceil$. Then $L_n$ divides $L_j\binom nj$. Every missing prime power $p^a$ in $(j,n]$ needs only one more factor of $p$ beyond $L_j$. The factorial expansion of the binomial coefficient has a contribution of one to the valuation from $p^a$ and nonnegative contributions from all other powers. Iterating the inequality $L_n\le2^n L_j$ proves the claim by the geometric sum of the successive rounded halves.

Consequently if failure occurs for any common pair at population $n$, there is a counterexample with **at most $2^{O(n)}$ chores and a rational ratio with $O(n)$ bits in total**. In explicit terms take $T_n+Z_*(n,T_n)$ chores and bound both numerator and denominator by $2T_n R_*(n,T_n)$. The assertion concerns the existence of a small failing example if there is any failure. It does not decide six-agent existence by a feasible computation.
