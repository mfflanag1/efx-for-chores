# When disjoint pairs suffice

Suppose there are $l$ pairs of distinct visible items, all $2l$ labels different, such that no observer sees both items in any pair. Compress each pair into a temporary item seen by the union of its observers. There are eleven items after compression. Match two or three slots per owner, allowing temporary items only at first slots. Expand each temporary item and add one empty item on every unmarked pile. Each marked pile gains one high item and no rival sees the pair in full. The mixed rule applies.

**Item-side Hall.** For a test with $q$ ordinary items reaching $a$ owners and $u$ temporary items reaching $b$ further owners, a shortage requires $q+u>3a+b$. Since $q\le3a$ we get $u\ge b+1$ and hence $q+2u\ge3a+2b+2$. These original items are confined to $a+b$ owners. For a proper group this exceeds $2(a+b)+1$. For the full group, $b<u\le3$ implies $a\ge3$, so the lower bound is at least fifteen, exceeding $11+l$.

## Two mandatory slots

If testing any first slot, include its second slot too. Let $a$ owners supply both slots and $b$ others only second slots, and put $g=5-a-b$. With $a=0$, each owner sees at least $5-l\ge2$ ordinary items. At $b=3,4,5$ there are at least $11-l$ ordinary items less at most $5,3,0$ respectively, enough.

With $a>0$, let $q$ ordinary and $u$ temporary items miss the tested slots. We need $q+u\le2g+b+1$. We have $q\le2g+1$ and the $q+2u$ originals are confined to $g+b$ owners. For $g+b>0$,
$$
                 q+2u\le2(g+b)+1 .
$$
If $u\le b$ use the first bound. Otherwise subtract $u$ from the second. For $g+b=0$ nothing is missing. Thus the two mandatory slots fit. Augmentation gives the claimed covering.

**One visible mark.** At $l=1$ without a disjoint pair, if one owner sees all visible items use Section 14. Otherwise use the intersecting-mask construction at the end of Section 14.
