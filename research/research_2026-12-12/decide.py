"""Polynomial-time EFX+fPO decision for two positive bi-valued cost rows.
Explicit-agent, explicit-item model. Reference implementation, not optimized.
"""
from fractions import Fraction
from itertools import product
from collections import Counter
import json

def solve(a,b,V,u,v):
    u,v=Fraction(u),Fraction(v)
    assert min(a,b)>0 and min(u,v)>=1 and len(V)==4 and min(V)>=0
    ca,cb=(u,1,u,1),(v,v,1,1)
    ratio=[Fraction(x)/Fraction(y) for x,y in zip(ca,cb)]
    costs={}
    for P in product(*(range(i+1) for i in V)):
        totals=[]
        for row in [ca,cb]:
            val=sum(i*j for i,j in zip(row,P))
            low=min((i for i,j in zip(row,P) if j),default=0)
            totals.extend([val,val-low])
        costs[P]=totals
    # For each price cut and pair of minimum costs, retain reachable totals.
    for cut in sorted(set(ratio)):
        allowed=[[P for P in costs if all((r<=cut if t==0 else r>=cut)
                                          for r,z in zip(ratio,P) if z)] for t in (0,1)]
        for ma,mb in product(sorted({c[0] for c in costs.values()},reverse=True),
                             sorted({c[2] for c in costs.values()},reverse=True)):
            if (a+b)*ma>costs[V][0] or (a+b)*mb>costs[V][2]: continue
            menus=[[P for P in allowed[t] if costs[P][0]>=ma and costs[P][2]>=mb
                    and costs[P][2*t+1]<=(ma,mb)[t]] for t in (0,1)]
            if not all(menus):continue
            L=[{(0,)*4:None}]
            for i in range(a+b):
                step={}
                for R in L[-1]:
                    for P in menus[int(i>=a)]:
                        S=tuple(x+y for x,y in zip(R,P))
                        if all(x<=y for x,y in zip(S,V)):step[S]=(R,P)
                L.append(step)
                if not step:break
            if V in L[-1]:
                z=[]
                S=V
                for step in reversed(L[1:]):
                    S,P=step[S]
                    z.append(P)
                z.reverse()
                return z[:a],z[a:]
    return None

if __name__=='__main__':
    from phase import profiles,weights,efx,fpo
    assert __debug__
    tally=Counter()
    def compare(a,b,V,u,v):
        u,v=Fraction(u),Fraction(v)
        got=solve(a,b,V,u,v)
        c=weights(u,v)
        if got:
            A,B=got
            assert len(A)==a and len(B)==b and tuple(map(sum,zip(*(A+B))))==V
            assert efx(A,B,c) and fpo(A,B,c)
        # Independent direct enumeration of every labelled assignment.
        items=[i for i,k in enumerate(V) for _ in range(k)]
        for assignment in product(range(a+b),repeat=len(items)):
            z=[[0]*4 for _ in range(a+b)]
            for j,i in zip(items,assignment):z[i][j]+=1
            if efx(z[:a],z[a:],c) and fpo(z[:a],z[a:],c):
                assert got is not None
                tally['yes']+=1
                return
        assert got is None
        tally['no']+=1
    for n in (2,3):
        for a in range(1,n):
            for m in range(7):
                for V in profiles(m):
                    for u,v in ((1,1),(3,3),(3,4),(4,1),(Fraction(19,10),Fraction(9,5))):
                        compare(a,n-a,V,u,v)
    for r in (3,4):
        z=solve(2,2,(3,3,3,0),r,r)
        assert bool(z)==(r==3)
    print(json.dumps(dict(brute_comparisons=tally,diagonal_controls=2,failures=0),indent=2))
