"""Isolated marks and local transfer stress tests."""
from collections import Counter
from random import Random
from allocate import ah,isolated,allocate,two_offers,chain,visible
from compare import possible,check_cut
from audit import verify,surplus,require
g=Random(9731)

def run():
    stats=Counter()
    for a in (2,3):
        for b in (2,3):
            n=7
            x=[1,1]
            for off,k in [(1,a),(4,b)]:
                h,i,l=[1<<(off+d) for d in range(3)]
                x+=[1+h+i+l]+[i+h]*k+[i]*(3-k)+[h+l]+[l]*2
            x+=[0]*3
            f=surplus(n,x)
            require(min(f[1:])==3,'surplus')
            for w in range(n):
                require(not possible(f,n,5,w),'feasible')
                cut=ah.parity(n,tuple(x),w)
                require(isinstance(cut,ah.Barrier) and any(w in C and not U for C,U in cut.components),'mark')
                check_cut(n,x,w,cut)
                stats['isolated marks']+=1
            log=[]
            stats['comparisons']+=verify(n,x,allocate(n,x,4,trace=log),4,1)
            require('isolated' in log,log)
            stats['default']+=1
            cut=ah.describe(n,x,[],[0,1,2,9],0)
            check_cut(n,x,0,cut)
            for _ in range(40):
                B=[[0,1],[2],[3,4,5],[6,7,8],[9],[10,11,12],[13,14,15]]
                for row in B:g.shuffle(row)
                log=[]
                P=isolated(n,x,B,0,cut,log)
                require(log.count('link')==2,log)
                stats['linked']+=1
                for r,u in [(2,1),(1,0)]:stats['comparisons']+=verify(n,x,P,r,u)

    # Local inputs exercise the walk, independent of the global hypotheses.
    # In each link one observer sees each possible incoming item.
    for d in range(1,51):
        n=2*d+1
        B=[[2,3,4]]+[[4+i] for i in range(1,n)]
        x=[0,0,(1<<n)-1,1,1]+[1<<i for i in range(1,n)]
        for i in range(d):
            key=3 if not i else 4+i
            for a,k in [(i+1,i%2),(d+i+1,1-i%2)]:
                x[key]|=1<<a
                x[k]|=1<<a
        log=[]
        options=two_offers(x,B,0,{0:None,1:None},log)
        require(log.count('switch')>=d and len(options)==2,log)
        for out,node in options.items():
            Q=[node.changes.get(i,row) for i,row in enumerate(B)]
            seen=sorted(z for P in Q for z in P)
            require(len(seen)==len(set(seen)) and sorted(seen+[out])==[seen[0]]+list(range(2,len(x))) and seen[0]<2,'labels')
            for i,row in enumerate(Q):
                if i==node.holder:
                    require(len(row)==3 and sum(visible(x,i,z) for z in row)>=2,'two cheap')
                    require(not any(all(visible(x,l,z) for z in row) for l in range(n) if l!=i),'rival')
                else:require(len(row)==1 and visible(x,i,row[0]),'single')
        stats['local walks']+=1
        stats['switches']+=log.count('switch')
    print(dict(sorted(stats.items())))
    print('PASS')
if __name__=='__main__':run()
