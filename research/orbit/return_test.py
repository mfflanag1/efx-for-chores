"""Regression for the failure of arbitrary five-owner restoration at 18 items."""
from audit import require, surplus


def failures(x,B):
    require(sorted(z for row in B for z in row)==list(range(len(x))),'partition')
    bad=[]
    for i,P in enumerate(B):
        price=[1 if v>>i&1 else 3 for v in x]
        for z in P:
            d=sum(price[t] for t in P if t!=z)
            for k,Q in enumerate(B):
                c=sum(price[t] for t in Q)
                if k!=i and d>c:bad.append((i,z,k,d,c))
    return bad


x=[1]*4+[63]+[62]*5+[60]*8
require(min(surplus(6,x)[1:])==4,'wrong minimum')
y=[v>>1 for v in x[2:]]
bad=[[0,1,2,3],[4,8,9],[5,10,11],[6,12,13],[7,14,15]]
good=[[2,3,4],[8,9,10],[0,1],[11,12,13,14],[15,5,6,7]]
def lift(B):return [[0,1]]+[[z+2 for z in P] for P in B]
require(not failures(y,bad) and not failures(y,good),'five-owner EFX')
F=failures(x,lift(bad))
require(F==[(1,4,0,7,6),(1,5,0,7,6)],F)
require(not failures(x,lift(good)),'successful return')
print('both reduced allocations EFX at ratio 3')
print('first return failures (owner, deleted, rival, deletion cost, rival cost)',F)
print('second return EFX',lift(good))
print('PASS')
