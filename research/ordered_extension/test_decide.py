"""Finite regression checks of the infinite-family automaton and its floor translation."""
from decide import *
from random import Random
from itertools import combinations_with_replacement
if not __debug__:raise RuntimeError("assertions required")
# Read each constraint directly as a deletion on explicit piles. Include supports not fully populated.
rng=Random(260612)
literal=0
for n in (2,3,4):
    for _ in range(25):
        E=[rng.randrange(1<<n) for _ in range(rng.randrange(4))]
        X=rng.randrange(1<<n)
        tail,r=rng.choice(list(cells(len(E))))
        R=rng.choice([0,1,7,1000]) if tail else 0
        real=r+R
        inp=iter(systems(n,X,E,tail,r))
        for owners in product(range(n),repeat=len(E)):
            for support in range(1<<n):
                su,terms=next(inp)
                assert su==support
                loads=[rng.randrange(1,8) if (support>>i)&1 else 0 for i in range(n)]
                P=[[e for e,j in zip(E,owners) if i==j]+[X]*loads[i] for i in range(n)]
                expected={}
                for i in range(n):
                    val=lambda key: 1 if key&(1<<i) else real
                    costs=[sum(map(val,p)) for p in P]
                    if P[i]:
                        for j in range(n):
                            if i!=j:expected[i,j]=min(costs[i]-val(e)<=costs[j] for e in P[i])
                effective={(i,j):loads[i]-loads[j]<=c+k*R for i,j,c,k in terms}
                assert effective==expected
                literal+=len(expected)
print("Integer versus literal constraints",literal,flush=True)
for X,E in [(1,[]),(1,[2]),(1,[0,2]),(0,[1,2])]:
    result,cells_used,states=decide(2,X,E)
    assert result is None
    print('unbounded pair family',X,E,'cells',cells_used,'total reachable states',states,flush=True)
for X,E in [(1,[2]),(0,[1,2]),(1,[0,2])]:
    for tail,r in cells(len(E)):
        initial,step,ok=automaton(2,X,E,tail,r)
        for z in (0,1,2,8,27):
            for R in ([0,3,42] if tail else [0]):
                state=initial
                for k in range(max(z,R).bit_length()):
                    state=step(state,(z>>k)&1,(R>>k)&1)
                assert ok(state)
print('PASS')
