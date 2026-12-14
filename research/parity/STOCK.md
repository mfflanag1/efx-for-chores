# Private stocks and one exceptional owner

First suppose $d>0$. Keep only components with $e_i>0$. For $d\ge t$, remove from each such component the largest minimizing subset from Section 7 and all its neighbors within $B_i$. The remainder is nonempty on the owner side by positive excess. Every nonempty subset of remaining owners sees at least its size plus one remaining stock item. Otherwise adjoining that subset would contradict minimality or maximality of the removed set. The new excess is at least $e_i$. For $d<t$ the same expansion already holds without restriction by Section 8.

Call the remaining groups classes. Their stocks are disjoint. Each stock item is seen only in its own class, with the possible exception of the one deleted owner $z$ if $h=1$. Owners outside the classes are still part of the allocation.

## Removing the exception

If $h=1$, all original positive excesses were one. There are $j+2-I$ classes in the marked case and $j+3-I$ in the ordinary case. Here $I\le2$ items are private to $z$. Count how many classes have a stock item seen by $z$.

* If at least $3-I$ do, give $z$ her $I$ surviving private items and one cheap stock item from each of $3-I$ distinct such classes. This triple is cheap to her and cannot be entirely cheap to anyone else. Do not use these classes again for reservations. At least $j-1$ classes remain available.
* Otherwise at least $j$ classes have stocks unseen by $z$. Use only those classes and keep $z$ among the owners who need a cheap base.

## Reservations

With a fixed triple for $z$ reserve $j-1$ items. Otherwise reserve $j$. Normally take one from each of that many available classes. For the two exceptions below $h=0$.

* With $j-1$ positive components in Section 7, take one from each and a second from the class with original excess three.
* With three components of excess three in Section 8, take two, two and one respectively.

Choose the reserved stock items outside a matching of one private stock item to each class member. Such a matching exists by Hall's theorem. The excess supplies the required choices.
