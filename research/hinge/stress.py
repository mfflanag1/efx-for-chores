"""Full instances exercising long changes of holder, rare cuts and five-item starts."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from audit import verify,require,surplus
from allocate import ordinary,pattern,barrier,allocate,five,ah,ag
from random import Random
import json
from pathlib import Path
from compare import hall

stats = Counter()
rng = Random(918)


def ladder(d):
    """Every row has degree four. Three fresh external items protect each group of singles."""
    n = 5+2*d
    x = [1<<i for i in range(4) for _ in range(3)]+[1<<i for i in range(4,n)]
    for i in range(4):
        x[(3*i+3)%12] |= 1<<i
    x[9] |= 16
    x[10] |= 16
    x[11] |= 16
    for step in range(d):
        key = 11 if step==0 else 12+1+step-1
        for j,b in [(5+step,8-step%2),(5+d+step,7+step%2)]:
            for z in (10,key,b):
                x[z] |= 1<<j
    x += [0]*(n-3)
    P = [list(range(3*i,3*i+3)) for i in range(4)]+[[8+i] for i in range(4,n)]
    require(len(x)==2*n+5 and all(sum(v>>i&1 for v in x)==4 for i in range(n)),'ladder')
    require(all(all(x[z]>>i&1 for z in row) for i,row in enumerate(P)),'ordinary')
    if n<=14:
        require(min(surplus(n,x)[1:])==3,'direct surplus')
    log = []
    B = ordinary(x,P,log)
    require(log.count('switch')==d and 'changed end' in log,(d,log))
    stats['ladder profiles']+=1
    stats['holder changes']+=d
    stats['largest n']=max(stats['largest n'],n)
    for r,u in [(2,1),(1,0)]:
        stats['comparisons']+=verify(n,x,B,r,u)


def fives():
    # Force the five at zero. All tests use complete instances, respecting the private cap.
    for k in range(5,10):
        tail = ((1<<k)-1)-1-2-8
        for v in (1,8):
            x = [1,1,9,9,9,8,2,2,tail+2+v,tail+2]+[tail]*(k-2)+[0]*(k-3)
            require(len(x)==2*k+5 and min(surplus(k,x)[1:])>=3,'five input')
            require(max(x.count(1<<i) for i in range(k))<=2,'private')
            require(all(pattern(k,tuple(x),(0,a)) is None for a in range(1,k)),'double')
            F = pattern(k,tuple(x),(0,))
            require(F and pattern(k,tuple(x),()) is not None,'feasible templates')
            for i in range(10):
                Q = [list(row) for row in F]
                for row in Q:
                    rng.shuffle(row)
                for a in range(2,len(x)+2):
                    b = a+1 if a<=len(x) else 0
                    log = []
                    B = five(k,x,5,Fraction(2*a+1,2),Q,0,log)
                    stats.update(log)
                    for r,u in [(a,1),(b or 1,int(bool(b)))]:
                        stats['comparisons']+=verify(k,x,B,r,u)

def by_hand():
    for row in json.loads(Path('forced.json').read_text()):
        n = len(row)-8
        x = row+[0]*(n-3)
        f = surplus(n,x)
        require(min(f[1:])>=3 and max(x.count(1<<i) for i in range(n))<=2,'input')
        require(len(ah.describe(n,x,[],[],None).components)==1,'connected')
        require(not any(hall(n,5,f,(0,i)) for i in range(1,n)),'a double exists')
        F = [list(range(5)),[5,6,7],[8,9,10]]+[[8+i] for i in range(3,n)]
        require(all(all(x[z]>>i&1 for z in P) for i,P in enumerate(F)),'specified five')
        for a in range(2,len(x)+2):
            b = a+1 if a<=len(x) else 0
            log = []
            B = five(n,x,5,Fraction(2*a+1,2),F,0,log)
            stats.update(log)
            for r,u in [(a,1),(b or 1,int(bool(b)))]:
                stats['comparisons']+=verify(n,x,B,r,u)


def supplied():
    # s=5, one deleted owner, d=2, I=2, five unit components.
    for n in range(6,12):
        f=(1<<n)-1
        cells=[2,4,8,16,f-31]
        for seen in range(1,6):
            x=[1,1,f,f]
            for i,v in enumerate(cells):
                x+=[v+(i<seen)]+[v]*v.bit_count()
            x+=[0]*(n-3)
            require(len(x)==2*n+5 and min(surplus(n,x)[1:])>=3,'cut input')
            cert=ah.describe(n,x,[0],[2,3],None)
            require(cert.deficiency==2 and isinstance(pattern(n,tuple(x),()),ah.Barrier),'cut')
            log=[]
            P=barrier(n,x,5,cert,log)
            stats.update(log)
            for r,u in [(2,1),(1,0)]:
                stats['comparisons']+=verify(n,x,P,r,u)


def run():
    for d in range(1,41):
        ladder(d)
    fives()
    by_hand()
    supplied()
    require(all(stats[k] for k in ['five split','five exchange','five chain','five direct','holder changes','cut 1 h1']),stats)
    print(dict(sorted(stats.items())))
    print('PASS')

if __name__=='__main__':
    run()
