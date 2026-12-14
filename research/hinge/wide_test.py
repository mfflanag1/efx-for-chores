"""Two infinite families in the conditional multiple-chain lemma."""
from collections import Counter
from audit import require, verify
from wide import allocate, build
from prior.ag import cut

stats=Counter()
for k in range(1,10):
    for extra in (0,1,2):
        q=2*k+extra
        n=q+k
        T=[1<<i for i in range(q) for _ in range(3)]
        for a in range(k):
            for z in (3*a,3*a+1):
                T[z]|=1<<(a+q)
        x=T+[1<<(q+a) for a in range(k)]+[0]*(2*k)
        require(all(sum(v>>i&1 for v in x)<=3 for i in range(n)),'no five')
        B=[list(range(3*i,3*i+3)) for i in range(q)]+[[3*q+i] for i in range(k)]
        log=[]
        P=build(x,B,k,log)
        require('chains' in log,'missing terminal')
        stats['chains profiles']+=1
        for r,u in [(1,1),(1,0)]:
            stats['comparisons']+=verify(n,x,P,r,u)
        if k<=3:
            P=allocate(n,x,7)
            stats['public comparisons']+=verify(n,x,P,7,1)
        q=4*k-3+extra
        n=q+k
        x=[1<<i for i in range(q) for _ in range(2)]+[(1<<n)-1]*n+[0]*(2*k)
        # q private pairs force q long owners, but a five permits only q-1.
        B=[[2*i,2*i+1,2*q+i] for i in range(q)]+[[2*q+i] for i in range(q,n)]
        require(min(cut(n,x,force=i)[0] for i in range(n))==q,'surplus')
        log=[]
        P=build(x,B,k,log)
        require('splits' in log,'missing split')
        stats['split profiles']+=1
        for r,u in [(1,1),(1,0)]:
            stats['comparisons']+=verify(n,x,P,r,u)
        if k<=3:
            P=allocate(n,x,7)
            stats['public comparisons']+=verify(n,x,P,7,1)
print(dict(sorted(stats.items())))
print('PASS')
