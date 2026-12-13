"""Literal enumeration on small ordered inputs. Run from any directory."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from capacity import schedule

def require(ok):
    if not ok:raise ArithmeticError('mismatch')

def efx(p,upper):
    for i,pile in enumerate(p):
        if not pile:continue
        for lo,hi in ((0,1),upper[i].as_integer_ratio()):
            def val(x):return lo if x&(1<<i) else hi
            minimum=min(sum(map(val,a)) for a in p)
            if any(sum(val(x) for j,x in enumerate(pile) if j!=z)>minimum
                   for z in range(len(pile))):return False
    return True

def extended(p,seq,masks):
    out=list(map(list,p))
    for i,m in zip(seq,masks):out[i].append(m)
    return out

def every(p,upper,seq):
    return all(efx(extended(p,seq,values),upper)
               for values in product(range(1<<len(p)),repeat=len(seq)))

def small(n,limit,ceilings):
    counts=Counter()
    for m in range(limit+1):
        for ordered in product(range(n*(1<<n)),repeat=m):
            p=[[] for i in range(n)]
            for x in ordered:p[x%n].append(x//n)
            for upper in ceilings:
                counts['tested']+=1
                if not efx(p,upper):
                    try:schedule(p,upper)
                    except ValueError:continue
                    raise ArithmeticError("accepted invalid base")
                counts['valid']+=1
                seq=schedule(p,upper)
                k=Counter(seq)
                require(len(seq)<=m+n)
                for length in range(len(seq)+1):
                    require(every(p,upper,seq[:length]))
                    counts['prefixes']+=1
                # Enumerate every count vector in the theorem's total-size bound.
                for v in product(range(m+n+1),repeat=n):
                    if sum(v)>m+n:continue
                    opt=tuple(i for i,x in enumerate(v) for _ in range(x))
                    counts['vectors']+=1
                    if every(p,upper,opt):
                        counts['feasible']+=1
                        require(all(v[i]<=k[i] for i in range(n)))
    print('agents',n,'max items',limit,sorted(counts.items()),flush=True)

def six():
    fixtures=[
        ([3,5,6,7,24,40,48,56,1]+[0]*5,
         [[3,5],[6,7,0],[1,0],[24,40],[48,56,0],[0,0]]),
        ([1,2,3,4,8,12,16,32]+[48]*5+[0],
         [[1,3],[2,48],[4,12],[8,0],[16,48,48],[32,48,48]])]
    for x,p in fixtures:
        require(sorted(x)==sorted(y for pile in p for y in pile))
        upper=[F(1,2)]*6
        seq=schedule(p,upper)
        require(len(seq)==2)
        for l in range(3):require(every(p,upper,seq[:l]))
        print('Six-agent piles',p,'prefix owners',seq,'ordered mask sequences',1+64+64**2,flush=True)

if __name__=='__main__':
    six()
    small(2,3,[(F(0),F(0)),(F(1),F(1)),(F(1,3),F(2,3))])
    small(3,2,[(F(1,2),)*3,(F(0),F(2,7),F(1))])
    print('PASS')

