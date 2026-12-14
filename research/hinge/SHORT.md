# A short intersection

Suppose all masks meet pairwise. Choose the smallest $t\in\{2,3,4\}$ for which some $t$ items have at most one common observer. Such a choice exists. Otherwise every mask has size at least five, since a mask with at most four members could be reduced to at most one by adding at most three masks, each missing a different member. Some owner then sees at least $\lceil70/6\rceil=12$ items. Groups of up to four containing that owner have surplus at least eight. Larger groups see everything, so Section 16 already applies.

Every mask has size at least $t$, by the same reduction using fewer than $t$ items. Among $t$-element masks, at most one has multiplicity $t+3$. Indeed two such sets have union of size at most $2t-1$ by intersection. For a proper union the confinement bound fails, and a full union requires $t=4$ and all fourteen items in the two masks, giving a universal observer. If such a mask exists, include one copy when selecting the $t$ items. Adjoin masks successively missing a remaining member until the intersection has size at most one. Minimality ensures this takes exactly $t$ items.

**Completion.** Give these items to the common observer if one exists. Otherwise choose an owner seeing the first $t-1$ items. For $t=2$ the intersection is nonempty and we will add a spare to her pair.

Match the $14-t$ remaining items on the other five owners. Two mandatory slots per owner fit. Groups of size $q\le5-t$ retain surplus at least $5-t$. At $q=6-t$ the complementary $t$ owners confine at most $t+2$ remaining items by the choice of the repeated mask, leaving $12-2t=2q$ neighbors. Larger groups see everything.

On the item side, a singleton now confines zero if $t\ge3$, at most four if $t=2$. A proper group of size $z\ge2$ confines at most $z+4\le3z$ after adjoining the omitted owner. Thus three slots suffice with one spare allowed at $t=2$. Augment, give that spare to the pair if needed and append one empty item to each of the five piles. This proves AN.

**Return at seven.** At $n=7$, $u\ge2$, $l_0>0$ forces $s=7,a=1,u=2$. Give the owner with five private chores a pair. AN applies to the other six with nineteen items, fourteen visible. The pair leaves one and costs $2r$ to them. This completes AL.
