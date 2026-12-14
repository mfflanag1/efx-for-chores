# Completing mixed allocations

Each supplying class has a recipient holding at least one of its stock items. Indeed at least one remains after reservation, and all are matched within the class. A double supplier has at least two such recipients. Its original excess was three, and its size is at least two by the cap of three per owner, also after restriction since the remaining stock is internal. Thus three or more stock items remain and each base has size at most two.

List the reservations and recipients in the same class order with the same multiplicities. Send each reservation to the next recipient cyclically, shifting by two positions instead of one if there is a double supplier. In the latter case there are at least four positions. Hence source and destination classes always differ. The receiving pile contains stock items of two different classes, so no other agent—except possibly a fixed-triple owner $z$, whose cheap triple leaves cost $2$ against every rival pile of length at least $2$—sees all of it. When $z$ instead needs a base, all supplying classes were chosen unseen by her, so she does not see all of any receiving pile either. Add an empty item to every remaining base. Apply Section 5.

## Two separated sides when $d=0$

The two sides have sizes $a,b$ and excesses $u,v$ with $u+v=s+j$ and $t\le u,v\le t+2$. No item crosses. Choose $x$ second slots on the first side and $s-x$ on the other, requiring
$$
 0\le x\le a,\quad 0\le s-x\le b,\qquad
 0\le u-x\le b,\quad 0\le v-s+x\le a.
$$
The next section verifies feasibility for both values of $j$.
    
On each side match a first slot per owner and then augment to the specified number of second slots. A proper internal set of size $q\ge2$ on that side has at most $q+2$ internal items, by the surplus of the rest of that side. Singletons have at most two. Thus only total capacity can constrain the number matched. Send the $u-x$ and $v-s+x$ spare items to distinct owners on the opposite side. Fill the other bases with empty items. Section 5 applies.
