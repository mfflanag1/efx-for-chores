# A matching for all the long piles

**Upper inventory lemma.** Reuse $n,s,j$ for the remaining problem, with $5\le s\le n$. Put $t=s-1$. Assume $t\le j\le n$, $\lambda\ge t$ and
$$
             M(Z)\le\min(3|Z|,2|Z|+s)\quad(Z\subseteq V).
$$
Then EFX exists with nonempty piles and every deletion costing at most $2r$.

If an owner has three private items, give her all three. Apply AC to the others with $b=s-1$, $l=j-1$. Surplus and room suffice, and subtracting three from the caps on $Z$ enlarged by that owner gives both residual caps. No new empty item was left behind. Here $l\ge3$. Any final singleton is an original empty item, as seen in AC's exchange step. Thus the returning owner leaves two against every other pile, and her pile costs $3r$ to others. We may henceforth assume $M(\{i\})\le2$ for every $i$.

## The graph

Create one vertex per visible chore. Each ordinary owner has three copies, each joined to all her visible items, with an edge between the last two copies. Thus a perfect matching gives her either one or three cheap chores.

* **Marked case, $j=t$.** Pick an arbitrary owner $w$. Replace her three copies by four copies without internal edges. A perfect matching gives her four cheap chores. Exactly $s-2$ others get cheap triples by the total count. The remaining $n-j$ owners each have one cheap chore.
* **Ordinary case, $j\ge s$.** Use ordinary copies for everyone. Add $j-s$ dummy vertices adjacent to every item. A perfect matching gives exactly $s$ cheap triples and singles elsewhere, leaving the items matched to dummies available for Section 5.

The graph has even order in both cases. A perfect matching does not have to exist. Section 6 turns its failure into a different allocation.
