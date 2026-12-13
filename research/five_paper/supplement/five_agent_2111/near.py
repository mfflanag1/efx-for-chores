"""Five-bit labelled allocator including the one-disagreement extension."""
from fractions import Fraction
from itertools import combinations,permutations
from collections import Counter
from random import Random
import json
from allocate import construct,require

def solve(ratio,masks):
    r=Fraction(ratio);masks=list(masks)
    if r<1 or any(type(j)!=int or not 0<=j<32 for j in masks):raise ValueError('five bits, r >= 1')
    def cost(i,e):return r.denominator if masks[e]&(1<<i) else r.numerator
    keep=[e for e,j in enumerate(masks) if j.bit_count()<4]
    insert=[e for e,j in enumerate(masks) if j.bit_count()>=4]
    def check(z):
        for i,w in enumerate(z):
            v=sum(cost(i,e) for e in w)-min((cost(i,e) for e in w),default=0)
            if any(v>sum(cost(i,e) for e in b) for b in z):return False
        return True
    if r<=2:
        z=[[] for _ in range(5)];todo=set(range(len(masks)))
        q,s=divmod(len(masks),5)
        for i in list(range(s))+list(range(5))*q:
            e=min(todo,key=lambda e:cost(i,e))
            z[i].append(e);todo.remove(e)
        how='round_robin'
    else:
        rows=range(5)
        for a,b in combinations(rows,2):
            diff=[e for e in keep if cost(a,e)!=cost(b,e)]
            if len(diff)<=1:break
        else:raise ValueError('Every pair differs on at least two residual chores')
        pi=[a,b]+[i for i in rows if i not in (a,b)]
        def encode(j):
            return int(bool(j&((1<<a)|(1<<b))))+sum((1<<k) for k,i in enumerate(pi[2:],1) if j&(1<<i))
        y,_=construct(r,[encode(masks[e]) for e in keep])
        z=[[] for i in rows]
        for i,w in zip(pi,y):z[i]=[keep[e] for e in w]
        how='equal'
        if diff:
            e=diff[0]
            high=a if cost(a,e)>cost(b,e) else b
            how='one'
            if e in z[high]:
                z[a],z[b]=z[b],z[a]
                how='swap'
        require(check(z))
        for e in insert:
            for w in z:
                w.append(e)
                good=next((v for v in permutations(z) if check(v)),None)
                if good is not None:
                    z=list(good)
                    break
                w.pop()
            else:raise RuntimeError('no reinsertion')
    require(check(z) and sorted(sum(z,[]))==list(range(len(masks))))
    return z,how
def allocate(ratio,masks):return solve(ratio,masks)[0]

if __name__=='__main__':
    rng=Random(517);kinds=Counter()
    for k in range(1600):
        i,j=rng.sample(range(5),2)
        choices=[s for s in range(32) if ((s>>i)^(s>>j))&1==0 and s.bit_count()<4]
        v=rng.choices(choices,k=rng.randrange(55))
        if k%6:v.append(rng.choice([s for s in range(32) if ((s>>i)^(s>>j))&1 and s.bit_count()<4]))
        v+=rng.choices([15,23,27,29,30,31],k=rng.randrange(4))
        rng.shuffle(v)
        r=rng.choice(['5/2',2,3,35,'20001/10000'])
        z,t=solve(r,v);kinds[t]+=1
        for a,w in enumerate(z):
            for e in w:
                c=lambda y:1 if v[y]&(1<<a) else Fraction(r)
                require(all(sum(c(h) for h in w if h!=e)<=sum(map(c,b)) for b in z))
    require(min(kinds[t] for t in ('equal','swap','one','round_robin'))>0)
    print(json.dumps(kinds,indent=2,sort_keys=True))
