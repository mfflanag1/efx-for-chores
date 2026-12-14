# Delivering the reservations and handling two sides

After the augmentation choose in each supplying class a recipient with a stock item in her base. Choose two distinct recipients for a double supplier. This works because every remaining stock item of that class is matched there, and three items need at least two owners. If Section 8 changed a reservation, send the new spare to the recipient in $C$. Among owners in $K$, no one sees both this spare and that recipient's stock item.

List other reservations and recipients in the same class order, repeated according to multiplicity. Shift destinations cyclically by the maximum multiplicity. There are at least twice that many positions, even after removing $C$, so source and destination classes differ. Each such pile contains stock from two classes. Add an empty item to every unmarked base, exhausting the $n-j$ empties. Section 2 proves EFX.

## Two separated components of Section 5

Here $j=s$, $d=h=0$. Let the two sizes be $a_i$ and excesses $e_i$. We have $s-2\le e_i\le s+2$, $e_1+e_2=2s$, and $2a_i\ge e_i$, so $a_i\ge2$. First suppose both $e_i\le n$. Send $u_i$ spare items to distinct owners on the opposite side, where $u_1+u_2=s$ and
$$
 \max(0,e_i-a_i,e_i-s)\le u_i\le\min(e_i,n-a_i).
$$
Each interval is nonempty by the displayed bounds and $n\ge s$. The upper endpoints sum to at least $s$ since even one untruncated excess contributes at least $s-2$ and the other side contributes at least two. With both truncated use $n$. The lower endpoints without $e_i-s$ sum to at most $s$ by $2a_i\ge e_i$. If $e_i-s$ raises a bound it is at most two and the other lower bound is at most $(s-1)/2$.

On each side match one cheap slot per owner and augment to $e_i-u_i$ second slots. A proper set of size $q$ confines at most $q+e_i-t$ items by surplus on its complement. Singletons confine at most two, so the excess over $2q$ is at most $\max(0,e_i-s)$ for all proper sets. This proves the matching by allowing $u_i$ unused items. Send these across and fill other bases with empties.
