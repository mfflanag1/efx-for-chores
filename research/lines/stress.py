"""Perturb tight rows, start pairs and cycle order. Inspect all subset inequalities."""
from random import Random
from fractions import Fraction
from collections import Counter
from itertools import combinations
from allocate import allocate,blocks,cycles
from audit import verify,surplus,require
from generate import split,project

g=Random(122140)
cnt=Counter()
events=Counter()


def inspect_cycles(n,x,t,j,f):
    # Verify the cap used in the subdivision proof by explicit complementation.
    if any(f[-1]-f[a]>2*(n-a.bit_count()) for a in range(1<<n)):return
    pairs=[(a,b) for a,b in combinations(range(n),2)
           if min(f[m] for m in range(1<<n) if m>>a&1 and m>>b&1)>=t+2]
    if not pairs:return
    order=list(range(n))
    g.shuffle(order)
    def visit(P,E):
        cnt['states']+=1
        require(len(P)==len(E) and P=={a for a,b in E}=={b for a,b in E},E)
        for m in range(1,1<<n):
            require(f[m]>=t+sum((m>>a)&(m>>b)&1 for a,b in E),(x,E,m))
            cnt['inequalities']+=1
    log=[]
    active,sides=cycles(n,x,t,j,g.choice(pairs),log,order=order,inspect=visit)
    cnt['cycles']+=1
    if sides:
        A,B=sides
        require(len(A)+len(B)==n and not A&B and j%2==1 and j<=t,x)
        require(all(f[sum(1<<i for i in S)]==t for S in sides),x)
        cnt['terminal cuts']+=1
    else:require(len(active)==min(j,t),x)
    events.update(log)


def random_case():
    n=g.randrange(4,10)
    t=g.randint(2,n)
    j=g.randint(1,n)
    if g.randrange(7)==0:
        j=g.randint(2,t)
        x=split(n,t,j,g.randint(1,n-1))
    else:
        x=[0]*(n+t+j)
        for i in range(n):
            for z in g.sample(range(len(x)),t+1):x[z]|=1<<i
        if not all(x):return
        x+=[0]*(n-j)
    g.shuffle(x)
    f=surplus(n,x)
    if min(f[1:])<t:return
    root,parts=blocks(n,x,t)
    require(root is None,x)
    actual={sum(1<<i for i in B) for B in parts}
    tight=[m for m in range(1,1<<n) if f[m]==t]
    require(actual=={m for m in tight if not any(m!=u and m&u==m for u in tight)},x)
    if j>1:inspect_cycles(n,x,t,j,f)
    r=Fraction(g.randint(6,3*t+15),3)
    log=[]
    B=allocate(n,x,r,trace=log)
    cnt['directed checks']+=verify(n,x,B,r.numerator,r.denominator)
    cnt['instances']+=1
    cnt['guarded']+=int('guarded' in log)
    cnt['multiple members']+=any(len(p)>1 for p in parts)


def forced_guards():
    for k in range(4,9):
        for _ in range(24):
            a,b=sorted(g.sample(list(range(1,k)),2))
            full=(1<<k)-1
            groups=[(1<<a)-1,(1<<b)-(1<<a),(1<<k)-(1<<b)]
            x=[full^B for B in groups for _ in range(k-B.bit_count()+1)]
            y=project(k,k+2,1,x,2)
            g.shuffle(y)
            f=surplus(k+2,y)
            require(min(f[1:])==k+2,y)
            log=[]
            B=allocate(k+2,y,2*k,trace=log)
            require('guarded' in log and 'wide' in log,log)
            cnt['guarded']+=1
            cnt['directed checks']+=verify(k+2,y,B,2*k,1)


def tie():
    x=[1,1,1,8,12,14,14,14,0,0]
    b=allocate(4,x,3)
    verify(4,x,b,3,1)
    try:verify(4,x,b,5,1)
    except ValueError:pass
    else:raise ValueError('expected a price break')
    b2=allocate(4,x,5)
    verify(4,x,b2,5,1)
    print('price 3',b,'fails at 5, new allocation',b2)


if __name__=='__main__':
    tie()
    while cnt['instances']<1800:random_case()
    forced_guards()
    print(dict(sorted(cnt.items())))
    print(dict(sorted(events.items())))
    print('PASS')
