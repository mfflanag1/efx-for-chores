# Assigning the stocks after an ordinary failure

**Three threes.** Put the deleted item in a group seeing it. Send two stock items from that group, one each from the others. Every group has size $b\ge2$. We need $b+2$ matched items locally, including the assigned item if present. Stock alone gives first slots by surplus three. Every proper subset of size $z$ confines at most $z+1$ items, by applying stock expansion to the complement. Thus two slots suffice with the allowed spares. Keep the assigned item and all first slots matched as in AI Section 11, then augment. More explicitly, start with the assigned item at a first slot, extend first slots from stock and augment while retaining previously covered vertices. In the sending group with quota two at least $b+1$ stock items remain matched, reaching two owners. Exchange one item each way between this group and each other group. Use distinct recipients with stock in their bases. Complete other piles with empties.

## Many classes

At $p=1$ each component is a class with its own stock. For $d\ge\tau$ trim the positive components as in AI Section 4. On stock neighbors alone the minimum surplus including the empty set is zero in each. Otherwise combining its minimizing set with the negative components gives surplus below $\tau$ since $\alpha=0$. Remove a largest minimizer and its neighbors from that stock. The remaining class is nonempty by positive excess, with at least one extra stock neighbor on every nonempty subset by maximality. Removed items and owners remain in the problem.

If $h=1$, give the deleted owner her $I$ private items and one item from each of $3-I$ different classes she sees, if possible. Set those classes aside. Otherwise keep her and exclude all touched classes from supplying. The count in Section 5 leaves at least $j$ available classes. A fixed triple is missed in part by every other owner.

With $a=0$ or $1$ fixed triples reserve one item in each of $j-a$ available classes, outside a matching of one stock item per member. Every supplier has a stock item left. We next match the pool of $(n-a)+(s-a)$ remaining visible items.
