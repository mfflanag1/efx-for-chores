# One active owner

Finish the bounded price construction by allowing a second slot for each inactive owner. All visible items fit by the proper group cap and total capacity $2n+j(p-1)\ge n+s+j$. Append an empty item to each inactive pile. Active piles leave $p\le r+1$ against piles costing at least $r+1$. Every inactive owner leaves at most $r+1$ against the same minimum.

For the rest of the proof take $j=1,n=6$ or $7$. Call an owner full if all groups containing her have surplus at least $s+1$. If one exists, require $\min(s+2,p+1)$ cheap items for her and one or two per other owner. These demands fit by the same Hall tests using fullness. If $p\le s+1$ finish as above. Otherwise every other owner holds one item. Replace these singles by empties and perform singleton exchange. The long pile initially leaves $s+1\le r$ and all singles cost $r$ in its owner's view.

## Protecting a pair

Suppose no owner is full and no masks are disjoint. Thus every owner misses the stock of some group $Z$ with $M(Z)>|Z|$, by complementation. There is no singleton mask, since its owner would see everything.

Call a proper group saturated if $M(Z)=2|Z|$. By (2) its size is at most four. Suppose two items share exactly one observer $v$ and removing these items breaks saturation of every saturated group containing $v$. Give $v$ those items.

Match the others one or two cheap items apiece leaving one spare. First slots fit since $\lambda\ge2$. A group of $z$ remaining owners can confine at most $2z+1$ remaining items, by adjoining $v$ and using the broken saturation. For the entire remainder use $n+s-1\le2(n-1)+1$. Thus the upper capacities suffice with one spare. Give the spare to $v$, and an empty item to each other pile. As in Section 8 this proves (1).

The next two sections find the protected pair. The argument for a mask of size two works for arbitrary $n$ under the same hypotheses.
