# Independent review of fixed populations above two

**Verdict, 12 December 2026.** I find the claimed results in `../phase_audit/EXTENSION.md` correct, read with the scan in `../PHASE_NOTE.md`. The three necessary conditions in the explicitly open strip do **not** suffice. The following additional obstruction excludes every nonintegral higher ratio there.

## Further obstruction

Suppose $u>v>2$, $t=\lceil v\rceil$, $2\le b<t-1$, $t\le u\le a+1$, and $u$ is not integral. Set $k=\lfloor u\rfloor$ and $s=a-k+1$. Then $b+2\le t\le k\le a$, $s\ge1$, and $v>b+1$. Use the inventory
$$
H=k+b-2,\qquad X=0,\qquad Y=b+1,\qquad D=a+sk+1.
$$
The identities $a-s=k-1$ and $(s+1)(k+1)=D+1$ are crucial.

With no H in A, all Y are in B by the efficiency cut. Put $L=1+\lfloor(k-2)/b\rfloor\ge2$. At least $Lb$ H are in B. Either a pile has $L+1$ or more H, or all piles have $L$ H and one also has Y. Both imply $T_B\ge Lv>L(b+1)\ge k+1$ since $Lb\ge k-1$. Some A pile costs B at most $\lfloor D/a\rfloor\le k$, as $D=a(k+1)-k(k-1)+1$.

With between one and $k-2$ H in A, all D are in A and B has all Y and at least $b$ H. Every B pile contains H, as an H-free pile costs B at most $b+1<v$ whereas another pile would have at least two H. Hence $T_B\ge v+1$ by pigeonholing Y. In A a solitary H is too cheap for this bound. Some A pile has an H plus another item, so $T_A\ge u$. At least $a-k+2=s+1$ A piles have only D. Each needs at least $k+1$ D, exceeding the entire inventory by one.

With at least $k-1$ H in A, all D are in A and B has at most $b-1$ H and $b+1$ Y. Some B pile has size at most one. Otherwise all are pairs, with one YY and an H-bearing pair contradicting internal EFX since $v>2$. Thus $T_A\le u$. A pure D pile holds at most $k+1$ D and a pile with an expensive chore holds at most one D. With at most $s$ pure D piles the capacity is at most $a+sk=D-1$. With more, at most $k-2$ piles hold all $k-1$ or more H, forcing a double H. Then $T_A\ge u$ and the $s+1$ pure piles again require at least $D+1$ chores D.

This proves the obstruction. Combined with the author's obstructions, **only integral $u\in[t,a+1]$ can work universally over inventories in the strip**. This is a necessary condition. The audit does not claim sufficiency.

## Exact cross-checks

For $(a,b,u,v)=(4,2,9/2,31/10)$ the new obstruction gives $(H,X,Y,D)=(4,0,3,9)$. At $(5,2,9/2,31/10)$ it gives $(4,0,3,14)$. Running the author's existing enumeration binary in `phase_audit` with `./audit search 4 2 9 2 31 10 16` and `./audit search 5 2 9 2 31 10 21` found these exact failures at profiles 606 and 1,391 respectively. The analytic argument above is independent of this binary.

## Checks on the original proof

* All three stated counterexamples respect strict inequalities at the indicated ranges. The second uses $a+1<v$. The third uses $b+1<v$ and $a+1<u$ in different views. The cut forbids A holding Y while B holds H and forces all D into A once any H enters A.
* The D and X steps remain valid after a non-greedy B replacement. For X the sum before adding X is at most $bm_B+(b-1)v$ because one pile attains $m_B$. The added cost $v$ still permits a new minimum at most $m_B+v$ when recomputed greedily. This is the missing intermediate inequality in a compressed average argument.
* At the A-side deficit step the low and high excess bounds are respectively $t-a-1$ and $t-a-1$, both nonpositive even at $a=t-1$. In the high case $L\ge1$ and $\lfloor u\rfloor\ge t$ give $tL+\lfloor u\rfloor\le L\lfloor u\rfloor+t$. The stronger minimum bound also holds at $u=t$.
* For B the changed nonseed in the $Q\ge1$ case can save at most $g+Q-\lfloor vQ\rfloor\le1$ units. The shortest old seed alone needs at least two more. At $Q=0$ the lower bound in (2) is strict by one since a new seed with one Y or a nonseed with $g+1$ Y trims to at most $vK$. The repair with a doubled H gives the stated trim and minimum, including integral $v$ where $g=t$. In the partial repair the extra Y count is between zero and $c-2$ so the singly occupied seeds suffice.
* The earlier-state argument needs $c\le t-3$ and $b\ge t-1$. These imply $(b-c-1)(t-1)\ge b$. A preceding replacement at $qb$ would require $y\le b+g-1\le2b$, excluding it. At $q=0$ this state is simply the end of the Y stage. Across $c+1\le a$ removals the sorted A counts shift by at most one expensive chore before the unit placements. After a full replacement the wrap case $c=b-1$ has excess requirement $1+(b-1)(g+1)-(b+g-1)=1+(b-2)g>0$. The other case requires more Y than the old upper bound by $cg+1$.

## Independent finite test of the new obstruction

An additional exact enumeration in Python tested the ten profile/ratio combinations below and returned false for existence in all ten. It orders bundles within each homogeneous group to avoid permutations, enforces the cut once A is complete, and checks both EFX bounds incrementally. Arithmetic uses the integer rows $(2k+1,2,2k+1)$ and $(p,q,q)$ in H,D,Y order. The following self-contained replay uses the same recurrence.

```python
from itertools import product
def exact(a,b,k,p,q):
    s=a-k+1
    H=k+b-2
    Y=b+1
    D=a+s*k+1
    def valid(rem,side,first,loads,trim):
        if side==a+b: return sum(rem)==0
        if side==a:first=(0,0,0)
        c=0 if side<a else 1
        hmax,dmax,ymax=rem
        for h,d,z in product(range(first[0],hmax+1),range(dmax+1),range(ymax+1)):
            if (h,d,z)<first:continue
            if side==a+b-1 and (h,d,z)!=rem:continue
            ca=(2*k+1)*(h+z)+2*d
            cb=p*h+q*(d+z)
            floor=min(loads[0],ca),min(loads[1],cb)
            if max(trim[0]-floor[0],trim[1]-floor[1])>0:continue
            r=(ca-(2 if d else 2*k+1)) if not c else cb-(q if d+z else p)
            if r>floor[c]:continue
            if side==a-1 and ((H>hmax-h and dmax>d) or
                              (Y>ymax-z and hmax+dmax>h+d)):continue
            t=list(trim)
            t[c]=max(t[c],r)
            if valid((hmax-h,dmax-d,ymax-z),side+1,(h,d,z),floor,t):return True
        return False
    return valid((H,D,Y),0,(0,0,0),(9999,9999),(0,0))
for a,b,k in [(4,2,4),(5,2,4),(5,2,5),(5,3,5),(6,3,5)]:
    for p,q in [(10*b+11,10),(k,1)]:
        assert not exact(a,b,k,p,q)
```
