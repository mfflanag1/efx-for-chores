"""Initial falsification search and decider cross-checks. Uses positive witnesses and exact DFS."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json, sys
import indep_po_decider as direct
import efx_po_fixed_r as dfs

def schedule(g,h,x,y,d,r,group):
    items = (h,x,y,d)
    z = [[0]*4 for _ in range(g)]
    cost = [0]*g
    for j in (0,3-group,group,3):
        for _ in range(items[j]):
            i = min(range(g),key=cost.__getitem__)
            z[i][j] += 1
            cost[i] += r.numerator if j in (0,3-group) else r.denominator
    return [tuple(v) for v in z]

def witness(a,b,t,r):
    h,x,y,d=t
    for k in range(h+1):
        for u in range(d+1):
            A=schedule(a,k,x,0,u,r,1)
            B=schedule(b,h-k,0,y,d-u,r,2)
            if direct.efx(A,B,r): return 'separated'
    for k in range(x):
        if direct.efx(schedule(a,0,k,0,0,r,1),schedule(b,h,x-k,y,d,r,2),r):return 'A pure'
    for k in range(y):
        if direct.efx(schedule(a,h,x,y-k,d,r,1),schedule(b,0,0,k,0,r,2),r):return 'B pure'
    if dfs.find(a,b,t,r):return 'DFS'
    return 'failure'

def probe():
    stats=Counter()
    other=[]
    for n in (6,7,8):
        for b in range(2,n//2+1):
            a=n-b
            for t in product((n-2,n-1,n,2*n-1),(a-1,a+1,2*a+1,3*a+1),(b-1,b+1,2*b+1),(0,1,3)):
                for r in (F(3),F(2999,1000),F(5,2)):
                    s=witness(a,b,t,r)
                    stats[s]+=1
                    if s in ('DFS','failure'):other.append((n,b,t,str(r),s))
    print(json.dumps(dict(by_method=stats,exceptions=other),indent=1))

def windows(a):
    # Preserve the original decide() traversal over PO splits. Only prune
    # partial multisets if an owner already violates EFX against a peer.
    def ordered(v,k,c,bound=None,lo=None,hi=0):
        if k==0:
            if not any(v):yield []
            return
        for w in ([v] if k==1 else product(*(range(i+1) for i in v))):
            if bound is not None and w>bound:continue
            if w[0]*k<v[0]:continue
            p=direct.cost(c,w)
            l=p if lo is None else min(lo,p)
            u=max(hi,direct.tau(c,w))
            if u>l or u*(k-1)>direct.cost(c,v)-p:continue
            for z in ordered(tuple(x-y for x,y in zip(v,w)),k-1,c,w,l,u):yield [tuple(w)]+z
    results={}
    for r in (F(a),F(2*a+1,2),F(a+1)):
        direct.parts=lambda v,k:ordered(tuple(v),k,(r,1,r,1) if k==a else (r,r,1,1))
        results[str(r)]=direct.decide(a,2,(a,2*a+1,3,0),r)
        assert bool(results[str(r)])==(r!=a+F(1,2))
    print(json.dumps(results))

if __name__=='__main__':
    if len(sys.argv)==1:probe()
    else:windows(int(sys.argv[1]))
