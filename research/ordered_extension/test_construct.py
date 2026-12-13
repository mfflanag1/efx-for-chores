from construct import *
from random import Random
from collections import Counter
from itertools import combinations_with_replacement
rng=Random(20261212)
if not __debug__:
    raise ValueError('tests need assertions enabled')
def literal(masks, P, full):
    assert sorted(e for p in P for e in p)==list(range(len(masks)))
    for i,own in enumerate(P):
        for x in ((0,1) if full else (0,1,2)):
            price=lambda e: x if masks[e]&(1<<i) else (1 if full else 4)
            values=[sum(map(price,p)) for p in P]
            assert values[i]-x<=min(values)
            assert all(values[i]-price(e)<=min(values) for e in own)
count=Counter()
for n in range(2,12):
    for k in range(2,5):
        if k>=1<<n:continue
        for j in range(12):
            cols=rng.sample(range(1<<n),k)
            H=[{c for c in cols if not c>>i&1} for i in range(n)]
            if len(set(map(tuple,map(sorted,H))))==1: continue
            A=any(not h or len(h)==k for h in H)
            comp=not A and len(set(map(tuple,map(sorted,H))))==2 and k==2
            other=[rng.randrange(1<<n) for _ in range(j)]
            L=4*n+2*j
            mul=n*(2*k-1)*L if A else (n*n if comp else n*n*(2*k-1))
            items=other+cols*mul
            rng.shuffle(items)
            piles=construct(n,items,cols)
            literal(items,piles,not (A or comp))
            count['flat' if A else ('complementary' if comp else 'mixed')]+=1
for n in range(2,15):
    for a in range(1,n):
        for j in range(6):
            x=(1<<a)-1
            cols=[x,((1<<n)-1)^x]
            items=cols*(n*(max(a,n-a)+1))+[rng.randrange(1<<n) for _ in range(n+j)]
            rng.shuffle(items)
            literal(items,construct(n,items,cols),False)
            count['complementary']+=1
for n in range(2,6):
    for m in range(0,5):
        for masks in combinations_with_replacement(range(1<<n),m):
            p,s=subsidy(masks,list(range(m)),range(n))
            for i in range(n):
                values=[sum(not (masks[e]&(1<<i)) for e in p[j])-s[j] for j in range(n)]
                assert min(values)==values[i]
            count['matching']+=1
print('Tests',sorted(count.items()))
print('Thresholds',[cutoff(n) for n in range(2,7)])
print('PASS')
