"""Direct tests of wide cores, every permitted small compression, and an even final stall."""
import allocate as alg
from audit import require,surplus,verify
from collections import Counter
from itertools import combinations,combinations_with_replacement
from fractions import Fraction
from random import Random


def pairings(x,pool,left,low=0):
    if left==0:
        yield []
        return
    for a,b in combinations(pool,2):
        if a<low or x[a]&x[b]:continue
        for rest in pairings(x,[z for z in pool if z not in (a,b)],left-1,a+1):
            yield [(a,b)]+rest


def run():
    stats=Counter()
    events=Counter()
    g=Random(120143)
    # Exhaust three-agent j=1 wide cores at equality, up to ordering of items.
    # Also test stratified four-to-seven-agent cases with every eligible choice of j pairs.
    for n in range(3,8):
        for j in range(1,4):
            for t in range(max(5,n+1),2*n-j+1):
                def profiles():
                    if n==3:
                        yield from combinations_with_replacement(range(1,8),n+t+j)
                        return
                    for _ in range(150):
                        yield g.choices(range(1,1<<n),k=n+t+j)
                for z in profiles():
                    x=list(z)+[0]*(n-j)
                    f=surplus(n,x)
                    if min(f[1:])!=t-1:continue
                    internal=[A.bit_count()+t+j-f[-1-A] for A in range(1<<n)]
                    if any(m>3*A.bit_count() for A,m in enumerate(internal)):continue
                    stats['profiles '+str(n)+' '+str(j)]+=1
                    H=1+(t-n+j-1)//j
                    for h in sorted({H,t+2}):
                        ev=[]
                        B=alg.core(n,x,t,Fraction(2*h+1,2),ev)
                        stats['checks']+=verify(n,x,B,2*h+1,2)
                        events.update(ev)
                    if j==3 and any(A.bit_count()==2 and m==6 for A,m in enumerate(internal)):continue
                    P=list(range(len(z)))
                    for pairs in pairings(x,P,j):
                        B=alg.compress(n,x,t,pairs,P)
                        require(B is not None,(t,x,pairs))
                        stats['compressions '+str(j)]+=1
                        for r in [2,9]:stats['checks']+=verify(n,x,B,r,1)
    # Force a valid odd number of owners with both marks on one side.
    n=t=8
    j=6
    x=[15]*11+[240]*11+[0,0]
    E=[(0,4),(0,4),(0,5),(1,5),(1,6),(1,6)]
    # Orders with marked 0 and 1 require an initial edge 0,1 only at initialization.
    # Here the marks are provided to the continuation separately.
    f=surplus(n,x)
    require(all(f[A]>=t-1+sum(A>>i&A>>w&1 for i,w in E) for A in range(1,256)),E)
    ev=[]
    order=alg.grow(n,x,t,j,E,ev,marks=(0,1))
    require('two sides even' in ev,ev)
    B=alg.cheap_piles(n,x,t,2,j,set(order),ev,order=order)
    stats['checks']+=verify(n,x,B,2,1)
    events.update(ev)
    print('counts',dict(sorted(stats.items())))
    print('branches',dict(sorted(events.items())))
    print('PASS')

if __name__=='__main__':run()
