"""Generate exact labelled witnesses, including induced small-population examples."""
from itertools import combinations
from fractions import Fraction
from random import Random
from allocate import allocate, OutsideDomain
from audit import surplus
import json

g=Random(126158)
seen=set()


def emit(tag,n,s,j,x):
    x=x+[0]*(n-j)
    g.shuffle(x)
    if (n,tuple(x)) in seen:return False
    if min(surplus(n,x)[1:])<s-2:return False
    if len(x)!=2*n+s:raise ValueError((tag,n,s,j,x))
    seen.add((n,tuple(x)))
    records=[]
    lo=1
    while True:
        log=[]
        try:B=allocate(n,x,Fraction(2*lo+1,2),trace=log)
        except OutsideDomain:return False
        hi=2 if lo==1 else len(x)+1
        if tag=='five' or lo==2:hi=lo+1
        for i,P in enumerate(B):
            H=[sum(1-(x[z]>>i&1) for z in Q) for Q in B]
            for z in P:
                w=H[i]-1+(x[z]>>i&1)
                for Q,v in zip(B,H):
                    if v<w:hi=min(hi,1+(len(Q)-len(P)+1)//(w-v))
                if w>2:hi=min(hi,1+(3-len(P))//(w-2))
        if hi<=lo:raise ValueError((x,B,hi,lo,log))
        records.append([lo,hi if hi<=len(x) else 0,B,log])
        if hi>len(x):break
        lo=hi
    print(json.dumps([tag,n,x,records],separators=(',',':')))
    return True



def run():
    for n in range(5,13):
        f=(1<<n)-1
        for s in range(5,n+1):
            t=s-2
            for j in range(s,n+1):
                emit('row',n,s,j,[f]*(t+1)+[f-1]*(n+j+1))
                emit('private',n,s,j,[1]*3+[f]*(t-1)+[f-1]*(n+j))
                if n>=j+1:
                    A=[1<<i for i in range(j-2)]+[f-((1<<(j-2))-1)]
                    sizes=[1]*(j-2)+[5]
                    emit('classes',n,s,j,[f]*(t-1)+[v for v,q in zip(A,sizes) for _ in range(v.bit_count()+q)])
            for a in range(2,n//2+1):
                b=(1<<a)-1
                for e in range(t,t+5):
                    emit('two',n,s,s,[b]*(a+e)+[f-b]*(n-a+2*s-e))
            if s==5 and n>=6:
                emit('three',n,s,s,[f]+[v for v in (3,12,f-15) for _ in range(v.bit_count()+3)])
                if n>=7:emit('three',n,s,s+1,[v for v,e in zip((3,12,f-15),(3,3,5)) for _ in range(v.bit_count()+e)])
        for size in range(1,n-1):
            b=(1<<size)-1
            for m in range(3*size+1,min(3*size+5,n+size+3)):
                emit('projection',n,5,n,[b]*m+[f-b]*(2*n+5-m))
    for j in (5,6):
        for v in range(4,j+4):emit('five',6,5,j,[1]*v+[63]*4+[62]*(7+j-v))
        for v in range(7,j+5):emit('pair',6,5,j,[3]*v+[60]*(11+j-v))
    for rest in [[12]*5+[48]*5,[28,44,52,56]*2+[28,44],[4,60,60,60,60]*2,[12,20,24,28]*2+[60]*2]:
        emit('four',6,5,6,[3]*7+rest)
        emit('four',6,6,6,[3]*7+rest+[60])
    for s in [5,6]:
        emit('unique',6,s,6,[3]*7+[12,20,24]+[60]*(s+2))

    for m in range(7,11):emit('pair',6,6,6,[3]*m+[60]*(18-m))
    for n,s,amount in [(5,5,75),(6,5,550),(6,6,160),(7,5,125),(8,6,75),(10,7,35)]:
        for j in range(s,n+1):
            masks=[v for v in range(1,1<<n) if v.bit_count()<=n-2]
            k=0
            for _ in range(10000):
                x=g.choices(masks,k=n+s+j)
                if emit('scattered',n,s,j,x):k+=1
                if k==amount:break
            if k<amount:raise ValueError((n,s,j,k))

if __name__=='__main__':run()
