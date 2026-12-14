"""Adversarial normalized deletions, including paths bypassed by the default matching."""
from collections import Counter
from fractions import Fraction
from ah import describe
from allocate import trade,allocate
from audit import require,verify,surplus
from compare import check_cut


def run():
    events=Counter()
    counts=Counter()
    def test(s,j,n,x,h,d,kind):
        require(len(x)==n+s+j and 5<=s<=j<=n,(s,j,n,len(x),kind))
        x=x+[0]*(n-j)
        f=surplus(n,x)
        require(min(f[1:])>=s-2,('surplus',kind,x,min(f[1:])))
        for A in range(1<<n):
            m=s+j+A.bit_count()-f[-1-A]
            require(m<=min(3*A.bit_count(),2*A.bit_count()+s)
                    and (A.bit_count()!=1 or m<=2),('cap',kind,A,m))
        cert=describe(n,x,list(range(n-h,n)),range(d),None)
        check_cut(n,x,None,cert)
        counts['forced']+=1
        counts[kind]+=1
        for r,u in [(2,1),(5,2),(3,1),(4,1),(13,1),(101,3)]:
            log=[]
            B=trade(n,x,s,j,cert,Fraction(r,u),log)
            counts['checks']+=verify(n,x,B,r,u)
            if r==2:events.update(log)
        if n<=8:
            counts['checks']+=verify(n,x,allocate(n,x,3),3,1)
            counts['rediscovered']+=1

    for s in range(5,10):
        t=s-2
        for j in range(s,min(10,s+3)):
            for mode in ['units','two','three','slack','zero','deficit','isolated']:
                d=t+int(mode in ['slack','deficit','isolated'])
                x=[]
                if mode=='two':x=[3]*4
                if mode=='three':x=[3]*5
                if mode=='zero':x=[3,2,2]
                if mode=='deficit':x=[15]+[12]*4
                if mode=='isolated':x=[]
                a={'deficit':4,'isolated':1}.get(mode,2 if x else 0)
                n=a+j+2-(d-t)-(len(x)-a)
                x=[(1<<n)-1]*d+x+[1<<i for i in range(a,n) for _ in range(2)]
                test(s,j,n,x,0,d,mode)
            d=t-1
            n=j+2
            test(s,j,n,[(1<<n)-1]*d+[3]*5+[1<<i for i in range(2,n) for _ in range(2)],0,d,'pair deficit')
            n=j+1
            test(s,j,n,[(1<<n)-1]*d+[7]*8+[1<<i for i in range(3,n) for _ in range(2)],0,d,'double five')
            test(s,j,n,[(1<<n)-1]*d+[3]*5+[12]*5+[1<<i for i in range(4,n) for _ in range(2)],0,d,'double three')
            for I in range(3):
                for extra in (0,1):
                    n=j+4-I
                    z=1<<(n-1)
                    x=[(1<<n)-1]*t+[z]*I
                    for i in range(n-1):
                        x+=[(1<<i)+(z if i<2-I+extra else 0)]*2
                    test(s,j,n,x,1,t,'special')
            n=j+2
            z=1<<(n-1)
            x=[(1<<n)-1]*d+[z]*2+[z+1,1]+[z+2,2,2]+[1<<i for i in range(2,n-1) for _ in range(2)]
            test(s,j,n,x,1,d,'single deficit')
            for a,b in [(2,2),(2,3),(3,3)]:
                n=j+7
                z=1<<(n-1)
                w=1<<(n-2)
                x=[(1<<n)-1]*d+[(1<<i)+(z if i<a else w if i<a+b else 0)
                                 for i in range(n-2) for _ in range(2)]
                test(s,j,n,x,2,d,'two owners')
    for p,j,sizes,excess in [(2,5,[2]*3,[3]*3),(3,5,[2]*3,[3,3,4]),
                             (3,6,[2,2,3],[3,3,5]),(3,7,[2]*4,[3]*4),
                             (5,8,[3]*3,[5]*3)]:
        n=sum(sizes)
        items=[]
        first=0
        for a,e in zip(sizes,excess):
            items+=[((1<<a)-1)<<first]*(a+e)
            first+=a
        for d in range(max(0,3-p),j-p-1):
            for target in [items[0],items[-1],(1<<n)-1]:
                if d and p>=3 and target!=(1<<n)-1:continue
                D=[target] if d else []
                if d==2:D.append(target)
                test(p+d+2,j,n,D+items,0,d,'few')
    test(5,5,7,[64]*2+[67]*2+[3]*3+[12]*5+[48]*5,1,0,'few special')
    test(5,5,6,[32]*2+[33]*2+[1]*2+[6]*5+[24]*5,1,0,'small special')
    test(5,5,6,[48]*6+[3]*5+[12]*5,2,0,'tight pair')
    test(5,5,6,[3]*5+[60]*11,0,0,'uneven')
    # The b=4 exception after a private triple.
    x=[1]*3+[7]*5+[24]*5+[96]*5+[0]
    require(min(surplus(7,x)[1:])==3,'small AH')
    for r in [2,3,7]:
        log=[]
        B=allocate(7,x,r,trace=log)
        require('tight 1' in log and 'groups 3' in log,log)
        counts['small AH checks']+=verify(7,x,B,r,1)
    for k in ('repair 1','repair 2','fixed 0 of 2','fixed 1 of 2','fixed 2 of 2',
              'trim zero','trim deficit','groups 3 special','tight 2','groups 4','unbalanced sides'):
        require(events[k],(k,events))
    print(dict(sorted(counts.items())))
    print(dict(sorted(events.items())))
    print('PASS')

if __name__=='__main__':run()
