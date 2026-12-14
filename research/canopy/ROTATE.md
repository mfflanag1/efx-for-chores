# Sending a private chore around the classes

Set aside one private item in each of the $j$ classes of Section 8. Give everyone a cheap slot and distribute $s$ more as evenly as possible. Arrange at least one increment in $T$, one in $B$ and another in $W$, in $W\setminus B$ if nonempty. This is possible since $s\ge j+2$, $a\le j$ and $s\le2n$. If $W$ is a singleton, $n=a+1$ and $s\ge n+1$, so give that owner two increments.

**Hall check.** On a nonempty subset of $T$, after setting the items aside, each member still has one private item and there is one shared item. Any member sees at least $s-3$ other chores since singleton degree is at least $s$. This gives surplus at least $s-2$. Such a group misses both increments in $W$.

On a nonempty subset of $W$ meeting $B$, count the original neighbors of its part in $B$. Each additional class touched supplies at least its participating size in private items after the reservation. This gives surplus at least $s-1$. A nonempty subset of $W$ avoiding $B$ can start from any class it meets, losing at most one item there. It has surplus at least $s-2$. These groups miss an increment in $T$, and in the latter case also one in $B$.

Adding nonempty participation from $T$ to either kind of outside subset supplies at least its size plus one new internal item. This gives surplus $s$ for a mixed group meeting $B$ and at least $s-1$ for one missing $B$. Thus the cheap slots fit.

**Completion.** The matched slots use every remaining visible chore. Some owner in each class received a private item of that class, since at least one such item remained. Pick one such owner per class. Send each reserved item to the chosen owner of the next class in cyclic order. Every recipient now has items from two disjoint classes, so nobody sees the full pile. Add one empty chore to every other pile and apply the mixed comparison of Section 4.
