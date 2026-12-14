"""Generate exact labelled witnesses, including induced small-population examples."""
from itertools import combinations
from fractions import Fraction
from random import Random
from allocate import allocate
from audit import surplus
import json

g=Random(125137)
seen=set()


def emit(tag,n,s,j,x):
    x=x+[0]*(n-j)
    g.shuffle(x)
    if (n,tuple(x)) in seen:return False
    if min(surplus(n,x)[1:])!=s-1:return False
    if len(x)!=2*n+s:raise ValueError((tag,n,s,j,x))
    seen.add((n,tuple(x)))
    records=[]
    lo=1
    while True:
        log=[]
        B=allocate(n,x,Fraction(2*lo+1,2),trace=log)
        hi=2 if lo==1 else len(x)+1
        if tag!='scattered' and 2<=lo<=s:hi=lo+1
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
    for n in range(5,11):
        f=(1<<n)-1
        for s in range(5,n+1):
            for _ in range(1):
                for j,tag in [(1,'guards'),(2,'direct')]:
                    emit(tag,n,s,j,[f]*s+[f-1]*(n+j))
                emit('three private',n,s,1,[1]*3+[f]*(s-3)+[f-1]*(n+1))
                emit('three private',n,s,2,[1]*3+[f]*(s-3)+[f-1]*(n+2))
                emit('four private',n,s,2,[1]*4+[f]*(s-4)+[f-1]*(n+2))
                emit('five shared',n,s,2,[3]*5+[f]*(s-4)+[f-3]*(n+1))
                # One row of degree s gives equality on the inside, despite a peel.
                emit('shift zero',n,s,2,[1]*3+[f]*s+[f-3]*(n-1))
                # The pair and triple caps on the remaining cases are tight.
                emit('unique',n,s,1,[1]*3+[f]*(n+s-2))
                emit('triple',n,s,1,[7]*5+[f-1,f-2,f-4]+[f]*(n+s-7))
    for n in range(5,12):
        f=(1<<n)-1
        for s in range(5,n+1):
            for j in range(s-1):
                emit('dense',n,s,j,[f]*s+[f-1]*(n+j))
                if j>=3:
                    # Two blocks, both tight. Every edge joins them.
                    b=(1<<(n//2))-1
                    emit('sides',n,s,j,[f]*(s-j-2)+[b]*(n//2+j+1)+[f-b]*(n-n//2+j+1))
                    # j+2 blocks each with one private surplus.
                    emit('blocks',n,s,j,[f]*(s-2)+[1<<i for i in range(j+1) for _ in range(2)]+[f-((1<<(j+1))-1)]*(n-j))
                    # j+1 private blocks, one with two excess items.
                    emit('fork',n,s,j,[f]*(s-2)+[1<<i for i in range(j) for _ in range(2)]+[f-((1<<j)-1)]*(n-j+2))
                    for a in range(1,min(j//2,3)+1):
                        b=(1<<a)-1
                        for m in range(3*a+1,a+j+2):
                            emit('projection',n,s,j,[b]*m+[f]*(s-1+a-m)+[f-b]*(n+j+1-a))
    for j in range(1,7):
        for n,s,amount in [(5,5,40),(6,5,180),(6,6,80),(7,6,40),(8,8,30)]:
            if j>s-2:continue
            masks=[v for v in range(1,1<<n) if v.bit_count()<=n-2]
            k=0
            for _ in range(100000):
                x=g.choices(masks,k=n+s+j)
                if emit('scattered',n,s,j,x):k+=1
                if k==amount:break
            if k<amount:raise ValueError((n,s,j,k))

if __name__=='__main__':run()
