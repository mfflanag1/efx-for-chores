# When every mark is isolated

First finish the few-class count. For $p\ge2,d>0$ let $v$ be the least odd integer at least $p$. All but at most one of the $d+2$ required contributing components have excess at least $v$. Thus $v(d+1)+p\le2p+d+3$. For even $p$ this gives $pd\le2$, hence $p=2,d=1$. For odd $p$ we have $d(p-1)\le3$, giving $p=3,d=1$. The excess lists are $2,3,3$ and $3,3,4$ respectively, by (2) and the parity requirement.

Match within the three groups by AI Sections 10 and 11. Send quotas $1,1,2$ at $s=5$ (including three threes with no deletion) and $1,2,2$ at $s=6$, placing the last two on excess four and one excess three. Every group has size at least two by the private cap. Put a deleted item into a group it touches, giving a touched excess-three group quota two if assigned there. Avoid assigning to a size-two group of excess four, possible by the three-slot cap. For size $b$, excess $e$, quota $q$ and $c$ assigned items, this gives $b\le b+e+c-q\le2b$ and $b+e-q\ge2q-1$. Proper internal sets of size $z$ confine at most $z+e-p+c\le z+2$, with singletons capped by two. Thus the group matching and rotation apply.

## Paired assignments

Suppose all marked tests have isolated certificates and the dummy test gives a paired assignment with pair owner $w$. Call the triple owners active. The following statement applies to **every** paired assignment, even after changing active owners.

Mark $w$. Matching her two items leaves just two copies missed, so the matching is maximum. Likewise marking any active owner $x$ leaves one copy missed at $x$ and one at $w$. This also attains deficiency two. Apply saturation to the respective isolated certificates. In particular any pair or triple owner sees at most one item of any other triple. All her neighbors are deleted items, and two deleted vertices cannot pay into one component. A deleted owner cannot be paid from deleted items either.
