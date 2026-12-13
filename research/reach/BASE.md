# A last round on the remaining owners

Use the final parameters in Section 3 and let $k=n-a$. The remaining owners have
$$
 C=k+s-\delta\quad\text{visible items},\qquad k+c\quad\text{empty items},\quad c=\delta-d.
$$
Here the $u-d$ unused internal chores count as empty in $R$. Their presence causes no problem on return. Every group in $R$ retains all its original neighbors. Also $k\le C\le2k+1$, since $C-2k=s-n+j-u$ and the empty choice has $j\le0$.

**First case, $C\le2k-c$.** Match one or two cheap items per owner using all $C$. First slots fit by surplus and upper capacities by the residual cap. At least $c$ singles are available. Choose $c$.

**Second case, $2k-c<C\le3k-2c$.** Choose $c$ singles and distribute the other slots as twos and threes. There are $C-2k+c$ triples. Section 5 verifies that the slots can be filled.

## Exchange and return

Replace each chosen single by an empty item, holding aside its original item. The initial piles are EFX with deletions at most $r$. If there is a triple, all piles cost at least two to everyone. Otherwise every deletion leaves at most one. Perform singleton exchange. Now append one empty item per owner. Since the appended item is as costly as any previous item, both sides of each deletion comparison rise by $r$. This proves (1) on $R$.

Every restored internal pair or triple leaves at most two, and every residual pile has length at least two. Each internal pile costs at least $2r$ to every residual owner, proving (1) across the cut as well. If $C>3k-2c$ there is no space for this procedure. Sections 6 and 7 handle precisely these cases.
