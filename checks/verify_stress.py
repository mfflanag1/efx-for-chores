"""Reproducible exact sweeps. All costs and comparisons use scaled integers."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from multiprocessing import Pool
from random import Random
import json, sys
import allocator_v3 as main
import efxpo_b1_allocator as single
from split_allocator import allocate as cut

eps = F(1, 2**60)
low = [F(1),1+eps,F(1001,1000),F(3,2),F(1999,1000),2-eps]
high = [2+eps,F(2001,1000),F(3),F(7,2),F(100),F(10**6)]
near = [2+eps,F(5,2),F(2999,1000),3-eps,F(3)]


def profiles(m):
    for h in range(m+1):
        for x in range(m-h+1):
            for y in range(m-h-x+1):
                yield h,x,y,m-h-x-y


def jobs(mode):
    rng = Random(20261212)
    if mode=='mixed':
        for n in range(2,7):
            for b in range(1,n//2+1):
                for m in range(3*n+1):
                    for tot in profiles(m):
                        r,s=rng.choice(low),rng.choice(high)
                        for p,q in [(r,s),(s,r)]:
                            yield mode,'grid',n-b,b,tot,p,q
        for i in range(440000):
            a,b=rng.randint(1,9),rng.randint(1,9)
            tot=tuple(rng.randint(0,3*(a+b)) for _ in range(4))
            r=rng.choice(low+[F(rng.randrange(1000,2000),1000)])
            s=rng.choice(high+[F(rng.randrange(2001,20001),1000)])
            p,q=(r,s) if i%2 else (s,r)
            yield mode,'random',a,b,tot,p,q
    elif mode=='single':
        for a in range(1,16):
            n=a+1
            for h,x,y,d in product([0,1,n-1,n,n+1,2*n-1,2*n],
                                    [0,1,a,2*a-1,2*a,2*a+1,3*a+1],[0,1,2,3,n+3],[0,1,a,2*n]):
                for r in low+near+[F(2),F(a+1),F(a+2),F(10**6)]:
                    yield mode,'grid',a,1,(h,x,y,d),r,r
        for i in range(105000):
            a=rng.randint(1,15)
            h,x,d=(rng.randint(0,4*(a+1)) for _ in range(3))
            y=i%4 if i%4<3 else rng.randint(3,4*(a+1))
            r=rng.choice(low+near+high+[F(rng.randint(1000,50000),1000),F(rng.randint(3,10**6))])
            yield mode,'random',a,1,(h,x,y,d),r,r
    elif mode=='three':
        for n in range(4,9):
            for b in range(2,n//2+1):
                for m in range(3*n+1):
                    for tot in profiles(m):
                        for r in [F(5,2),F(2999,1000),F(3)]:
                            yield mode,'grid',n-b,b,tot,r,r
        for i in range(50000):
            a,b=rng.randint(2,15),rng.randint(2,15)
            tot=tuple(rng.randint(0,4*(a+b)) for _ in range(4))
            r=rng.choice(near+[F(rng.randint(2001,3000),1000)])
            yield mode,'random',a,b,tot,r,r
    else: raise ValueError(mode)


def check(a,b,tot,r,s,A,B,po):
    z=A+B
    assert len(A)==a and len(B)==b and all(len(v)==4 and min(v)>=0 for v in z)
    assert tuple(map(sum,zip(*z)))==tot
    for own,t,c in [(A,r,(r.numerator,r.denominator,r.numerator,r.denominator)),
                    (B,s,(s.numerator,s.numerator,s.denominator,s.denominator))]:
        costs={v:sum(i*j for i,j in zip(v,c)) for v in z}
        threshold=min(costs.values())
        for v in own:
            for j in range(4):
                if v[j]: assert costs[v]-c[j]<=threshold
    if po: assert single.po_form(A,B)


def run(job):
    mode,kind,a,b,tot,r,s=job
    try:
        if mode=='single':
            (A,B),route=single.allocate(a,tot,r)
        elif mode=='mixed':
            A,B,route,proved=main.allocate(a,b,*tot,r,s)
            assert proved
        else:
            A,B,route=cut(a,b,*tot,r,s)
        check(a,b,tot,r,s,A,B,mode!='mixed')
        sub=('A small' if r<s else 'B small') if mode=='mixed' else (
            'y='+str(min(tot[2],3))+('+' if tot[2]>=3 else '') if mode=='single' else 'n='+str(a+b))
        return kind,route,sub
    except Exception as exc:
        raise AssertionError(job) from exc


if __name__=='__main__':
    if not __debug__:raise SystemExit('assertions required')
    mode=sys.argv[1]
    stats=Counter(); routes=Counter(); sections=Counter()
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 4) as pool:
        for k,name,sub in pool.imap_unordered(run,jobs(mode),chunksize=256):
            stats[k]+=1;routes[name]+=1;sections[sub]+=1
    print(json.dumps(dict(mode=mode,seed=20261212,instances=sum(stats.values()),by_kind=stats,
                          routes=routes,groups=sections,failures=0),indent=2,sort_keys=True))

