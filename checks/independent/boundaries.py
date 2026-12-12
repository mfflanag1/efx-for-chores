"""Independent boundary and negative-control checks."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
import json

def distributions(n,k):
    if k==1:
        yield (n,)
    else:
        for v in range(n+1):
            for rest in distributions(n-v,k-1):
                yield (v,)+rest

def negative():
    # Every ordered assignment of the three class counts to four agents.
    count=0
    for z in product(distributions(3,4),distributions(5,4),distributions(5,4)):
        bundles=list(zip(*z))
        count+=1
        for i,p in enumerate(bundles):
            if not any(p):continue
            c=(20,1,7) if i<2 else (20,7,1)
            def cost(w):return sum(x*y for x,y in zip(c,w))
            if cost(p)-min(v for v,w in zip(c,p) if w)>min(map(cost,bundles)):
                break
        else:
            raise AssertionError(('EFX negative control',bundles))
    return count

def sizes():
    count=0
    for g in range(1,16):
        for r in [F(1),F(3,2),F(2),F(5,2),F(2999,1000),F(3),F(7,2),F(10)]:
            R=max(2,-(-r.numerator//r.denominator))
            for u in range(g):
                s=g-u
                loads=[r]*u+[0]*s
                n=[1]*u+[0]*s
                for w in range(8*g+1):
                    k=min(n)
                    if k==0:assert w<s
                    else:assert w<=u*k+s*(k+R-1)-1
                    count+=1
                    i=loads.index(min(loads))
                    loads[i]+=1
                    n[i]+=1
    return count

def small():
    # Count split at k=0, with e of the n agents getting one chore.
    count=0
    for g,j in product(range(1,21),repeat=2):
        for e in range(g+j):
            for p in range(max(0,e-g),e+1):
                t=min(p,e,j)
                assert 0<=t<=j and 0<=e-t<=g
                count+=1
    return count

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    print(json.dumps(dict(negative_assignments=negative(),size_bounds=sizes(),
                          empty_count_splits=small(),failures=0),indent=2))
