# Choosing fixed triples

Use the classes of Section 4. An exceptional owner in $T$ touches a class if she sees any of its stock. We fix a number $F_0$ of exceptional owners with cheap triples. We use distinct classes for all the stock items given to these owners, taking just one from each. All items given are unseen by any remaining exceptional owner. Use every one of the $I$ isolated items confined to the fixed owners. For reservations exclude every used class and every class touched by an unfixed exceptional owner.

**One exceptional owner.** There are at least $j+2-I$ classes. If she touches $3-I$ or more, give her all $I$ isolated items and use $3-I$ such classes. At least $j-1$ classes remain. Otherwise exclude the touched classes and keep her in the problem. At least $j$ remain.

**Two exceptional owners.** There are $j+5-I$ classes. Offer the $I$ items and one opportunity per touched class to fill three slots per owner. An opportunity can be matched to either owner touching its class, and then realized by a stock item.

* If all six slots fit, use every isolated item. These items can be matched first since each individual has at most two private items and $I\le6$. Augment to six. Using $6-I$ classes leaves $j-1$ available.
* If the combined neighborhood has size at most five, keep both owners and exclude all touched classes. At least $j$ remain.
* Otherwise by Hall some owner $z$ sees $m$ isolated items and touches $c$ classes with $m+c\le2$. Keep $z$ and exclude these $c$ classes. The other owner can use the $I-m$ items private to her. Finish her triple with $3-I+m$ further touched classes if possible. At least $j+5-I-c-(3-I+m)\ge j$ remain. If impossible the union of the touched classes has size at most $c+2-I+m\le4-I$, and we may keep both owners.

No ordinary owner sees an entire fixed triple. After excluding classes we can reserve one item from each of $J=j-F_0$ classes, except in the $j-1$ case without exceptional owners in Section 4. There reserve two from a class with excess at least three and one from each other class. Choose reservations outside a matching of one stock item per member, possible by the stock bound and the stated excess.
