"""Generate exact labelled witnesses, including induced small-population examples."""
from itertools import combinations
from fractions import Fraction
from random import Random
from allocate import allocate, OutsideDomain
from audit import surplus
import json

g=Random(516043)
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
            j=s-1
            t=s-2
            emit('row',n,s,j,[f]*(s-1)+[f-1]*(n+s))
            emit('private',n,s,j,[1]*3+[f]*(s-4)+[f-1]*(n+s))
            for a in range(2,n//2+1):
                b=(1<<a)-1
                for e in range(t,t+4):
                    emit('two',n,s,j,[b]*(a+e)+[f-b]*(n-a+2*s-1-e))
            if n>=s+1:
                masks=[1<<i for i in range(s)]+[f+1-(1<<s)]
                emit('separate',n,s,j,[f]*t+[v for v in masks for _ in range(v.bit_count()+1)])
            if n>=6 and s==5:
                for e in [(3,3,3),(2,3,3),(3,3,2)]:
                    emit('three',n,s,j,[f]*(9-sum(e))+[v for v,a in zip((3,12,f-15),e) for _ in range(v.bit_count()+a)])
            if n>=7 and s==6:
                emit('three',n,s,j,[f]+[v for v,a in zip((3,12,f-15),(3,3,4)) for _ in range(v.bit_count()+a)])
    for s in (5,6):
        for m in range(7,s+4):emit('pair',6,s,s-1,[3]*m+[60]*(5+2*s-m))
    for m in range(4,8):emit('five',6,5,4,[1]*m+[63]*4+[62]*(11-m))
    for n,s,amount in [(5,5,120),(6,5,650),(6,6,160),(7,5,180),(7,6,130),(8,6,120),(10,7,80)]:
        masks=[v for v in range(1,1<<n) if v.bit_count()<=n-2]
        k=0
        for _ in range(20000):
            x=g.choices(masks,k=n+2*s-1)
            if emit('scattered',n,s,s-1,x):k+=1
            if k==amount:break
        if k<amount:raise ValueError((n,s,k))

if __name__=='__main__':run()
