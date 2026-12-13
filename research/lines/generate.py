"""Deterministic labelled interval examples. The audit reads only the output."""
from itertools import combinations_with_replacement
from random import Random
from fractions import Fraction
from allocate import allocate
import json

g=Random(725148)
seen=set()


def emit(tag,n,x):
    x=tuple(x)
    s=len(x)-2*n
    if (n,x) in seen:return
    seen.add((n,x))
    records=[]
    lo=1
    while True:
        trace=[]
        B=allocate(n,x,Fraction(2*lo+1,2),trace=trace)
        hi=2 if lo==1 else len(x)+1
        if tag=="guards" and lo<=s:hi=lo+1
        for i,P in enumerate(B):
            high=[sum(1-(x[z]>>i&1) for z in row) for row in B]
            for z in P:
                own=high[i]-1+(x[z]>>i&1)
                for Q,rival in zip(B,high):
                    if rival<own:
                        hi=min(hi,1+(len(Q)-len(P)+1)//(own-rival))
                if own>2:hi=min(hi,1+(3-len(P))//(own-2))
        if hi<=lo:raise ValueError((n,x,B,trace,lo,hi))
        records.append([lo,hi if hi<=len(x) else 0,B,trace])
        if hi>len(x):break
        lo=hi
    print(json.dumps([tag,n,x,records],separators=(',',':')))


def circle(n,s,j):
    L=n+s+j
    x=[0]*L
    for i in range(n):
        for a in range(s+1):x[(i*L//n+a)%L]|=1<<i
    if not all(x):raise ValueError(x)
    return x+[0]*(n-j)


def split(n,s,j,b):
    return ([(1<<b)-1]*(b+j)+[(1<<n)-(1<<b)]*(n-b+j)
            +[(1<<n)-1]*(s-j)+[0]*(n-j))


def project(k,s,j,x,b):
    n=k+b
    full=(1<<n)-1
    upper=full-(1<<k)+1
    nonempty=[v for v in x if v]
    return [v|upper if z<s+1 else v for z,v in enumerate(nonempty)]+[upper]*(2*n+s-len(nonempty))


def run():
    for s in range(1,4):
        for x in combinations_with_replacement(range(8),6+s):
            if all(sum(bool(z&v) for z in x)>=v.bit_count()+s for v in range(1,8)):
                emit('census',3,x)
    for j in range(7):
        x=circle(6,5,j)
        for _ in range(24):
            g.shuffle(x)
            emit('six',6,x)
    for _ in range(160):
        n=g.randint(4,12)
        s=g.randint(2,n)
        j=g.randint(0,n)
        x=circle(n,s,j)
        g.shuffle(x)
        emit('circle',n,x)
    for j in range(2,8):
        for n in range(j+1,12):
            for s in (1,j,n):
                x=[(1<<n)-1]*(s-1)+[1<<i for i in range(j) for _ in range(2)]+[(1<<n)-(1<<j)]*(n-j+1)+[0]*(n-j)
                g.shuffle(x)
                emit('blocks',n,x)
    for j in range(2,9):
        for s in range(j,11):
            n=s+1
            x=split(n,s,j,n//2)
            g.shuffle(x)
            emit('sides',n,x)
    for _ in range(18):
        x=[7,25,42,52]*3+[0]*5
        g.shuffle(x)
        emit('guards',6,x)
    for k in range(5,9):
        for b in range(1,k):
            for j in (0,1,2):
                for s in (k-2,k,k+b):
                    if s+j>2*k:continue
                    x=circle(k,s,j)
                    x=project(k,s,j,x,b)
                    g.shuffle(x)
                    emit('projection',k+b,x)
    # Project to a larger surplus parameter with disjoint masks and private cycles.
    for k in range(5,10):
        for j in range(1,4):
            for b in range(1,k-j):
                s=k+b
                x=[(1<<k)-1]*(s-1)+[1<<i for i in range(j) for _ in range(2)]+[(1<<k)-(1<<j)]*(k-j+1)
                y=project(k,s,j,x,b)
                g.shuffle(y)
                emit('wide blocks',k+b,y)
    for runno in range(90):
        n=g.randrange(5,11)
        s=g.randint(1,n)
        j=g.randint(1,n)
        x=[(1<<n)-1]*(s+1)+[1<<i for i in range(n)]+[1<<g.randrange(n) for _ in range(j-1)]+[0]*(n-j)
        g.shuffle(x)
        emit('strict',n,x)

if __name__=='__main__':run()
