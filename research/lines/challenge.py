"""Independent cuts by direct subset enumeration, on four agents without a root."""
from itertools import combinations_with_replacement
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from audit import verify,surplus,require
import allocate as alg


@lru_cache(maxsize=64)
def table(n,x):
    return surplus(n,x)


def scan(n,x,c=1,force=None,root=None,edges=(),largest=True):
    V=set(range(n))
    must={force} if isinstance(force,int) else set(force or ())
    best=10**9
    family=[]
    for m,f in enumerate(table(n,tuple(x))):
        A={i for i in V if m>>i&1}
        if not must<=A:continue
        value=f-(c-1)*len(A)-int(root in A)-sum(u in A and w in A for u,w in edges)
        if value<best:
            best=value
            family=[A]
        elif value==best:family.append(A)
    A=set.union(*family) if largest else set.intersection(*family)
    require(A in family,'submodular extrema')
    return best,frozenset(A)


def rootless4():
    for s in range(1,5):
        for j in (1,2):
            L=4+s+j
            # Both proper groups and single agents must meet the surplus bound.
            for x in combinations_with_replacement(range(1,16),L):
                if any(sum(bool(m&v) for v in x)<=s for m in (1,2,4,8)):continue
                f=surplus(4,x)
                if min(f[1:])!=s:continue
                U=15
                for a in range(1,15):
                    if f[a]==s:U&=~a
                if not U:yield s,j,x+(0,)*(4-j)


def run():
    alg.cut=scan
    cnt=Counter()
    events=Counter()
    checks=0
    for s,j,x in rootless4():
        cnt[(s,j)]+=1
        # The exchange order can change even within the high-price regime.
        for h in range(2,len(x)+2):
            trace=[]
            B=alg.allocate(4,x,Fraction(2*h+1,2),trace=trace)
            events.update(trace)
            checks+=verify(4,x,B,h,1)
            slopes=[sum(1-(x[z]>>i&1) for z in P) for i,P in enumerate(B)]
            stable=all(slopes[i]-int(all(not x[z]>>i&1 for z in P))<=min(
                       sum(1-(x[z]>>i&1) for z in Q) for Q in B) for i,P in enumerate(B))
            if stable:
                checks+=verify(4,x,B,1,0)
                break
            checks+=verify(4,x,B,h+1,1)
        else:raise ValueError(('ray not reached',x))
    print('sorted eligible inputs',sum(cnt.values()),dict(sorted(cnt.items())))
    print('directed endpoint checks',checks)
    print('events',dict(sorted(events.items())))
    print('PASS')

if __name__=='__main__':run()
