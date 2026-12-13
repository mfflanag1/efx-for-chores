# A classification from nearly tight groups

Assume now that $j>0$ and there is no root. The maximal tight groups, called blocks, partition $V$. Indeed $f$ is submodular, so intersecting tight groups have tight union. For distinct blocks $B,C$,
$$
 |N(B)\cap N(C)|\le t-1,\qquad
 |N(A)\setminus N(B)|\ge |A|+1
       \quad(\varnothing\ne A\subseteq V\setminus B). \tag{3}
$$
Both follow because adjoining any outside agents to $B$ gives surplus strictly above $t$.

Say a group is low if it is nonempty and has surplus at most $t+1$. A low group meeting a block can absorb that block while staying low. This follows by submodularity on their union and intersection. Call two agents a **good pair** if no low group contains both.

## Incidence lemma

The following argument will be used twice. Work within an allowed set $W$ of agents and consider at least two blocks contained in $W$. Suppose each two of the designated blocks have a low group inside $W$ meeting both, but no low group inside $W$ meets all of them. Then each chore meeting two designated blocks meets every designated block.

**Proof.** Take as lines the inclusion-maximal low groups in $W$ meeting at least two designated blocks. Every line contains each designated block it meets, by absorption. It has surplus $t+1$ because a tight set lies in one block. Every two designated blocks lie on a line.

If two distinct lines $D,E$ share a designated block, their union has surplus at least $t+2$ by maximality. Submodularity implies
$$
 f(D\cap E)=t,\qquad f(D\cup E)=t+2,\qquad
 N(D)\cap N(E)=N(D\cap E).
$$
The last identity follows from equality in the neighborhood inequality. Their intersection is precisely the common block, by tightness and maximality of that block. Thus any two designated blocks determine a unique line.

Take an item touching two designated blocks $B,C$. For a designated block $H$ off their line, the lines through $H,B$ and $H,C$ are different. By the displayed identity the item touches $H$. Such an $H$ exists. For any further designated block on the line through $B,C$, apply the same argument to the line through $B,H$. This proves the lemma.

## Consequence for $j\ge2$

If no good pair exists, take $W=V$ and designate every block. No low group meets every block, since absorption would make $V$ low. Thus every nonempty chore is private to a single block or touches them all. If $g$ are common and $d=t-g$, block $B$ has $|B|+d$ private chores. A union of $q$ blocks has surplus $t+(q-1)d$. We have $d\ge1$ by (3). Since a line contains at least two blocks and has surplus $t+1$, we get $d=1$. The full surplus then forces exactly $j+1$ blocks.
