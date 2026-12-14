# Fitting disjoint pairs into distinct piles

Suppose $M(Z)\le2|Z|$ for all proper $Z$. Take $j$ pairs of visible items, all $2j$ items distinct and with disjoint masks within each pair. Replace each by a temporary item whose mask is their union. Offer two cheap slots per owner if $s\le n$, three otherwise. Only first slots accept temporary items. Fill all but the last layer of slots mandatorily, then augment to cover the $n+s$ items. Expand each temporary item on its pile. Exactly one member is cheap to the owner. Add an empty item to every unmarked pile. The mixed comparison applies.

## The case $s\le n$

First slots fit since every group loses at most $j$ neighbors. For item-side Hall, let $q$ ordinary items touch exactly $A$, of size $a$, and $l$ temporary items reach $b$ additional owners in $B$. A shortage requires $q+l\ge2a+b+1$. Necessarily $a<n$, so $q\le2a$ and $l>b$. The $q+2l$ original items violate the proper bound on $A\cup B$, so $a+b=n$. Also $b>0$ and
$$
 q+2l\ge2n+2 .
$$
Every member of $B$ sees at least $s$ items, none of the $q$ ordinary ones. She must therefore see at least $n-j+2\ge4$ of the $2l$ paired originals. This already rules out shortage when $j\le3$. For larger $j$ use Section 11.

## The case $s>n$

Here suppose each agent sees at most four paired originals. Test the first two layers, including both slots when the first is tested. With $a>0$ such owners and $b$ further second slots only, put $g=n-a-b$. Missing ordinary items number at most $2g$. Together with $l$ missing temporary items their original number is at most $2(g+b)$, so their compressed count is at most $2g+b$. This suffices for $2a+b$ slots. For second slots alone, a single agent sees at least $s-4\ge n-3$ ordinary items. Larger groups miss at most $2g$ of $n+s-j$ ordinary items with $g\le2$, which suffices. Item-side Hall follows as above for proper unions. At a full union a shortage gives $l>b>0$ and $q+2l\ge3n-b+2$. A member of $B$ must see at least $2n-j-b+2\ge5$ paired originals since $b<j<n$.
