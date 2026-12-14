"""Construct difficult groups. Use direct subsets to inspect branch invariants."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from audit import verify,require,surplus
import allocate as alg


def run():
    ev=Counter()
    totals=Counter()
    def test(n,t,j,x):
        f=surplus(n,x)
        require(min(f[1:])>=t-1 and f[-1]==t+j,(n,t,j,x))
        require(all(t+j-f[-1-a]+a.bit_count()<=3*a.bit_count() for a in range(1,(1<<n)-1)),'cap')
        x=x+[0]*(n-j)
        totals['profiles']+=1
        def inspect(P,E):
            totals['edge states']+=1
            for A in range(1,1<<n):
                require(f[A]-sum(A>>a&A>>b&1 for a,b in E)>=t-1,(x,P,E,A))
                totals['edge inequalities']+=1
        for h in sorted({2,3,1+(max(0,t-n)+j-1)//j,t+1}):
            if h<2 or t-(h-1)*j>n:continue
            trace=[]
            board=alg.core(n,x,t,Fraction(2*h+1,2),trace,inspect=inspect)
            totals['checks']+=verify(n,x,board,2*h+1,2)
            totals['allocations']+=1
            ev.update(trace)

    for j in range(4,9):
        for n in [j+1,j+2,j+3]:
            f=(1<<n)-1
            for t in sorted({max(j+2,n),2*n-j}):
                # Minimal overloaded groups with two private chores apiece and one shared.
                for a in sorted({1,2,j-1,j}):
                    T=(1<<a)-1
                    V=f-T
                    L=j-a
                    x=[T]+[1<<i for i in range(a) for _ in range(2)]+[f]*(t-3)+[V]
                    x+=[1<<i for i in range(a,j) for _ in range(2)]+[f-((1<<j)-1)]*(n-j+1)
                    test(n,t,j,x)
                if n>j+1:
                    for b in range(2,n-j+1):
                        rest=[1<<i for i in range(b,b+j-1)]+[f-((1<<(b+j-1))-1)]
                        x=[f]*(t-2)+[(1<<b)-1]*(b+2)
                        x+=[v for v in rest for _ in range(v.bit_count()+1)]
                        test(n,t,j,x)
                # Four blocks, with a rank increase of two from a pair.
                if n>=j+2:
                    # Each group has t-1 surplus, with t-3 shared items.
                    if j==5:test(n,t,j,[f]*(t-3)+[v for v in (3,12,16,f-31) for _ in range(v.bit_count()+2)])
                # Two sides, then a branch with subdivision.
                A=(1<<(n//2))-1
                if 2*(n//2)>=j+1:test(n,t,j,[f]*(t-j-2)+[A]*(A.bit_count()+j+1)+[f-A]*(n-A.bit_count()+j+1))
                test(n,t,j,[f]*t+[f-1]*(n+j))
    print('core checks',dict(sorted(totals.items())))
    print('events',dict(sorted(ev.items())))
    require(all(ev[k] for k in ['seed 2','seed 3','join','subdivide','supplement 2','supplement 1','wide']),'missing branch')
    print('PASS')

if __name__=='__main__':run()
