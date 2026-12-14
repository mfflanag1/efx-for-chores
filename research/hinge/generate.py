"""Deterministic test collection. All intervals have integer endpoints."""
from fractions import Fraction
from random import Random
import json
from allocate import allocate
from audit import surplus
from prior.witness import X

rng = Random(410091)
seen = set()


def emit(tag,n,s,items):
    x = items + [0]*(n-s+2)
    if tag!='v28':
        rng.shuffle(x)
    if len(x)!=2*n+s:
        raise ValueError((tag,n,s,items))
    key = n,tuple(x)
    if key in seen:
        return False
    f = surplus(n,x)
    if min(f[1:])<max(3,s-2):
        return False
    if s>=7 and any(f[-1]-f[-1-A]>2*A.bit_count() for A in range(1<<n)):
        return False
    seen.add(key)
    records = []
    a = 1
    while True:
        log = []
        try:
            B = allocate(n,x,Fraction(2*a+1,2),trace=log)
        except Exception:
            raise ValueError((tag,n,s,x,a,log))
        # All inequalities are affine. Bound the interval by their earliest
        # positive-slope crossing, rounded down to the last valid integer.
        b = a+1 if a<4 else len(x)+1
        for i,P in enumerate(B):
            heavy = [sum(1-(x[z]>>i&1) for z in Q) for Q in B]
            for z in P:
                H = heavy[i]-1+(x[z]>>i&1)
                for Q,G in zip(B,heavy):
                    if H>G:b = min(b,1+(len(Q)-len(P)+1)//(H-G))
                if H>2:b = min(b,1+(3-len(P))//(H-2))
        if b<=a:
            raise ValueError(('no interval',x,a,b,B,log))
        records.append([a,b if b<=len(x) else 0,B,log])
        if b>len(x):
            break
        a = b
    print(json.dumps([tag,n,x,records],separators=(',',':')))
    return True


def run():
    emit('v28',6,5,X)
    for n in range(4,13):
        f = (1<<n)-1
        for s in range(4,n+1):
            m = n+2*s-2
            t = max(3,s-2)
            emit('private',n,s,[1]*3+[f]*(t-2)+[f-1]*(m-t-1))
            emit('private',n,s,[1,2]*3+[f]*(t-2)+[f-3]*(m-t-4))
            for a in range(2,n//2+1):
                v = (1<<a)-1
                for e in range(t,s+1):
                    emit('two sides',n,s,[v]*(a+e)+[f-v]*(m-a-e))
            for d in [t,t-1]:
                g = 2*s-2-d
                if n<g:
                    continue
                parts = [1<<i for i in range(g-1)]+[f+1-(1<<(g-1))]
                emit('units',n,s,[f]*d+[z for z in parts for _ in range(z.bit_count()+1)])
            if s==6:
                emit('three threes',n,s,[f]+[3]*5+[12]*5+[f-15]*(n-1))
    for n in range(5,13):
        f = (1<<n)-1
        for s in range(5,n+1):
            for a in range(1,1+s//2):
                for u in range(1,s-2*a+1):
                    if s-2-2*a-u>0 and u>1:
                        continue
                    m = 3*a+u
                    z = (1<<a)-1
                    emit('concentration',n,s,[z]*m+[f]*(s-1)+[f-z]*(n+s-1-m))
    # A projected AC instance with four separated blocks and three common items.
    for k in range(5,10):
        f = (1<<(k+1))-1
        parts = [2,4,8,f-15]
        emit('tight blocks',k+1,6,[1]*4+[f]*3+[z+1 for z in parts for _ in range(z.bit_count()+1)])
    for s in (5,6):
        for a in range(4,s+2):
            emit('return',6,s,[1]*a+[63]*4+[62]*(2*s-a))
        for a in range(7,s+3):
            emit('projection',6,s,[3]*a+[60]*(2*s+4-a))
    for n,s,amount in [(4,4,40),(5,4,60),(5,5,140),(6,5,650),(6,6,350),
                       (7,5,170),(7,6,110),(8,6,80),(9,5,80),(10,8,40)]:
        masks = [z for z in range(1,1<<n) if z.bit_count()<=max(3,n-2)]
        count = 0
        for _ in range(30000):
            y = rng.choices(masks,k=n+2*s-2)
            if emit('scattered',n,s,y):
                count+=1
            if count==amount:
                break
        if count!=amount:
            raise ValueError((n,s,count))
    for n,s in [(6,5),(7,5),(8,5),(8,6),(9,6),(10,7)]:
        for _ in range(45):
            # Keep the degree of every owner at the minimum, so a five can be unavailable.
            m = n+2*s-2
            y = [0]*m
            for i in range(n):
                for z in rng.sample(range(m),s-1):
                    y[z] |= 1<<i
            for z in range(m):
                if not y[z]:
                    b = rng.choice([k for k,v in enumerate(y) if v.bit_count()>=2])
                    bit = y[b]&-y[b]
                    y[z] = bit
                    y[b] ^= bit
            emit('minimum degree',n,s,y)

if __name__=='__main__':
    run()
