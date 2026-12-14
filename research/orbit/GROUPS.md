# Three or four groups

Use the list of Section 5. Assign each item of $D$ to a group it touches. With two such items assign them to different groups if possible. If both are forced into the same group, that group has size at least three by (C), since its excess is three. Write $a_i=|A_i|$ and $d_i$ for the number assigned.

With $h=0$ every size is at least $\lceil e_i/2\rceil$. For the $h=1$ exception, give the exceptional owner her two isolated items and one stock item she sees. She sees at least two stock items by surplus. If a group is a singleton take the item there, possible since at most two of its four stock items are private. Two singleton groups together with this owner would confine ten items on three agents, impossible. Let $c_i$ count the stock items used in this triple.

## Numbers to send

Take $q_i$ spares from each group's stock as follows, in excess order. With equal excesses we may permute entries.

* For $3,3,3$ and $p=2$ use $2,2,1$, placing one at a group without a deleted item. With $h=1,p=3$ use $1,2,1$, placing the first one at the group supplying the triple.
* For $3,3,4$ use $1,2,2$. For four threes use $2,2,2,1$ with one on a group without a deleted item.
* For $3,3,5$ use $2,2,2$, except with a deleted item assigned to a size-three last group. Then use $1,2,3$.
* For $5,5,5$ use $3,3,2$ with two on a group without a deleted item.

In each case the total quota equals $j-h$ and is at least twice the largest quota. Directly using the size bounds above gives
$$
 a_i\le a_i+e_i-c_i+d_i-q_i\le2a_i,\qquad
 a_i+e_i-c_i-q_i\ge2q_i-1.
$$
For example, a size-two group of excess three can take at most one deleted item and then sends two. A group of excess five has at least three members.
