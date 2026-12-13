# Integer-strip checks

12 December 2026. Run here with assertions enabled.

```sh
c++ -O3 -std=c++17 integer_check.cpp -o integer_check
./integer_check > integer_check.log
```

The harness reuses the independent audit.cpp oracle. It tests actual per-item EFX and absence of strict two-owner inversions, using exact integer rows. The oracle enumerates bundles up to permutations of identical owners and prunes conflicts. To handle equality exactly, the harness uses $p=\lfloor(d-1)/(ud-z)\rfloor$ for $v=z/d$.

* Fourteen predicted negative inventories were infeasible. Five boundary controls were feasible. In particular, at $u=5$, $v=23/5$, $b=3$ and $K=2$ the specified family failed for $a=8,9$ and succeeded for $a=10$.
* Seven selected parameter settings in the predicted compatible region passed 6,230 inventories, covering all D,H,Y triples of total at most 18 for three settings and at most 13 for four others. X was zero. The exact profiles, search-node counts and results appear in integer_check.log.
* The negative proof in lines 18–30 of the initial INTEGER.md is sound. The three intervals for the number of H in A exhaust the possibilities. In the no-H branch B may receive D, and the proof correctly includes the remaining D in its upper bound for available units.

The positive construction should allow changing the number of H in B after the greedy scan. For example at $a=13,b=9,u=14,v=25/2$ and $(H,X,Y,D)=(28,0,19,12)$, B can use two HH, six HY, and one pile with 13 Y. A can use five HH, four HD and four HDD. This explains why the greedy failure with nine H in B does not refute the theorem. The tests above provide finite evidence only.

## Complete proof review

I reviewed the 82-line integer-strip proof with SHA-256 `f3dda69115505af1c99818eda9d967529731bab83b3c165c8fde81f9941daa51`. I found no unresolved mathematical error in the obstruction or in the corrected positive construction. This is a hand review. The independent search checked feasibility and does not implement the proof algorithm.

* Lines 34–40 use a bare seed only when the new trim exceeds $vK$. The seed is available by the extension's counting argument before any population-dependent hypothesis is used. A nonseed with $t$ units already has load at least that of the bare seed, so tie-breaking justifies the sharper upper bound also for integral $v$.
* Lines 44–49 change the A minimum by at most $u$ across at most $a$ H transfers with fixed units. When $y\ge3b$, the average excess numerator is $t+c-1+(b-c-1)(t-v)\le t+b-2$. For $2b\le y<3b$, even one nonseed forces the required sum for trim above $vK+1$ to be at least $2b+t-1>3b$.
* Lines 51–57 handle A's possible excess on pure high piles. For $s>b$, the smallest value of $a+u(s-b)-2s$ occurs at $s=b+1$ and is at least one by $a\ge b+1$ and $u\ge b+2$. For $s>a$ the required fill is $2a+u(s-a)$, and $u(a-b)\ge a$. In the remaining branch $s+x\le t-2\le a$ guarantees that the additional H move is possible. The B counts sum to $bK+x$ H and $t+b-x-2=y$ Y. Its exceptional pile has trim $(K-1)v+t-1\le Kv$ and minimum cost at least $Kv$. The A unit counts differ by at most one on the lower piles and do not exceed two. If a lower pile receives two, every lower pile receives at least one, so internal EFX holds.
* Lines 61–70 treat the old count $N$ separately from $N-1$. The strict old rejection forces the extra unit at $L\ge a+1$. In the rollback branch, $N-(K+1)\le(a-1)K$ and the remaining $L-u$ units fit singly on the other piles. Reusing the old B schedule is valid because the A schedule changed.
* Lines 72–82 handle the endpoints $u-v=1$ and $K(u-v)=1$ by weak inequalities as required. When $N\le K\le p$, every pile in the proposed A construction needs at least one unit, so X can cover the piles lacking an extra unit if enough X exist. Otherwise fewer than $a$ units are X, and $w\ge auK+u-y$ ensures the needed D when $y<u$. The last B construction has exactly $bK+N-1$ H, and its mixed pile has trim $(K-1)v+u-1\le Kv$ because $u=t$. The cut is valid in each repair.
