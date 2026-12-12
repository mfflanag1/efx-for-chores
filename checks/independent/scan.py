"""Independent checks of the H cut and both repairs. No project imports.
Costs are scaled to integer numerator/denominator pairs. Bundles are words.
"""
from collections import Counter
from heapq import heappop, heappush
from random import Random
import json

X,Y='X','Y'
D=2**60
RATIOS=[(1,1),(D+1,D),(3,2),(2*D-1,D),(2,1),(2*D+1,D),
        (5,2),(2999,1000),(3,1),(3*D+1,D),(5,1),(10**6,1)]
def costs(t,r):
    p,q=r
    return {z:q if z in (t,'D') else p for z in 'HXYD'}

def greedy(g,t,r,items):
    # Explicit descending-cost greedy. At cost ties prefer more high items.
    p,q=r
    heap=[(0,0,i) for i in range(g)]
    result=['']*g
    for z in items:
        v,k,i=heappop(heap)
        heavy=z not in (t,'D')
        heappush(heap,(v+(p if heavy else q),k-heavy,i))
        result[i]+=z
    return result

def value(c,w):
    return sum(c[z] for z in w)

def score(Z,c):
    return min((value(c,w) for w in Z)),max(
        (value(c,w)-min(c[z] for z in w) for w in Z if w),default=0)

def test_steps():
    totals=Counter()
    for p,q in RATIOS:
        c=costs(X,(p,q))
        for g in range(1,11):
            for x in range(6*g+1):
                prev=None
                for N in range(3*g+1):
                    Z=greedy(g,X,(p,q),'H'*N+'X'*x)
                    mu,T=score(Z,c)
                    assert T<=mu
                    if x:
                        old=greedy(g,X,(p,q),'H'*N+'X'*(x-1))
                        oldmin=score(old,c)[0]
                        assert oldmin<=mu<=oldmin+q
                        totals['unit_steps']+=1
                    if prev is not None:
                        k=min(map(len,prev))
                        assert oldmu<=mu<=oldmu+p and T<=p*(k+1)
                        totals['heavy_steps']+=1
                        if p<=2*q:
                            assert sum(map(len,prev)) < g*(k+1)
                            assert max(map(len,prev))<=k+1
                        if g==1 or p<=2*q:
                            assert T<=p*k
                        elif p<=3*q and T>p*k:
                            m,u=divmod(N-1,g)
                            s=g-u
                            assert u>0 and k==m+1 and x==u+3*s-1
                            repaired=['H'*m+w for w in ['HH']+['HX']*(u-1)+['XXX']*s]
                            assert Counter(''.join(repaired))==Counter(''.join(Z))
                            assert score(repaired,c)[1]<=p*k<=score(repaired,c)[0]
                            totals['exceptional_steps_repaired']+=1
                    prev,oldmu=Z,mu
    return totals

def check(a,b,h,x,y,d,r,s,A,B,po):
    assert len(A)==a and len(B)==b
    Z=A+B
    assert Counter(''.join(Z))==Counter(dict(H=h,X=x,Y=y,D=d))
    ca,cb=costs(X,r),costs(Y,s)
    # Test each possible item removal directly, compared with the cheapest rival.
    for c,W in ((ca,A),(cb,B)):
        rival=min(value(c,w) for w in Z)
        for w in W:
            load=value(c,w)
            for z in w:
                assert load-c[z]<=rival,(a,b,h,x,y,d,r,s,A,B,w,z)
    if po:
        assert r==s
        p,q=r
        assert any(all(u*ca[z]<=v*cb[z] for w in A for z in w)
                   and all(v*cb[z]<=u*ca[z] for w in B for z in w)
                   for u,v in ((1,1),(p,q),(q,p)))

def addD(A,B,d,ca,cb,po):
    a=len(A)
    Z=A+B
    for _ in range(d):
        av=[value(ca,w) for w in Z]
        bv=[value(cb,w) for w in Z]
        i=min(range(a),key=av.__getitem__)
        j=min(range(a,len(Z)),key=bv.__getitem__)
        if av[i]==min(av): Z[i]+='D'
        elif bv[j]==min(bv): Z[j]+='D'
        else:
            assert not po
            i,j=bv.index(min(bv)),av.index(min(av))
            Z[i],Z[j]=Z[j]+'D',Z[i]
    return Z[:a],Z[a:]

def tail(a,b,h,x,y,d,r,s,ta,tb,po):
    # Group a is pure and initially objects. Test after every D, then every transfer.
    ca,cb=costs(ta,r),costs(tb,s)
    for i in range(x+d+1):
        given=max(0,i-d)
        A=greedy(a,ta,r,ta*(x-given))
        B=greedy(b,tb,s,'H'*h+ta*given+tb*y+'D'*min(i,d))
        if score(A,ca)[1]<=min(value(ca,w) for w in B):
            assert i>0
            assert min(map(len,A))>=q
            assert score(B,cb)[1]<=oldmu+s[0]<=s[0]*q
            A,B=addD(A,B,max(0,d-i),ca,cb,po)
            return A,B,('D' if i<=d else 'native')
        assert score(A,ca)[1]%r[1]==0
        q=score(A,ca)[1]//r[1]
        oldmu=score(B,cb)[0]
        assert min(map(len,B))<q and oldmu<=s[0]*(q-1)
    raise AssertionError('tail exhausted')

def run(a,b,h,x,y,d,r,s):
    po=r==s
    ca,cb=costs(X,r),costs(Y,s)
    for j in range(h+1):
        A=greedy(a,X,r,'H'*(h-j)+'X'*x)
        B=greedy(b,Y,s,'H'*j+'Y'*y)
        ka,kb=min(map(len,A)),min(map(len,B))
        at,bt=score(A,ca)[1],score(B,cb)[1]
        if j==0 and bt>s[0]*ka:
            B,A,what=tail(b,a,h,y,x,d,s,r,Y,X,po)
            how='tail-B-'+what
            break
        if at<=r[0]*kb:
            how='ordinary'
            if bt>s[0]*ka:
                assert j and ka==lastkb and lastat>r[0]*lastkb
                assert 2*r[1]<r[0]<=3*r[1] and 2*s[1]<s[0]<=3*s[1] and min(a,b)>1
                m,u=divmod(j-1,b)
                assert u>=1
                B=['H'*m+w for w in ['HH']+['HY']*(u-1)+['YYY']*(b-u)]
                how='repair-B'
            A,B=addD(A,B,d,ca,cb,po)
            break
        lastkb,lastat=kb,at
    else:
        A,B,what=tail(a,b,h,x,y,d,r,s,X,Y,po)
        how='tail-A-'+what
    check(a,b,h,x,y,d,r,s,A,B,po)
    return ('singleton' if po and min(a,b)==1 else 'common' if po else 'mixed' if r[0]<=2*r[1] or s[0]<=2*s[1] else 'distinct-above-2')+'/'+how

def sweep():
    boundary=Counter()
    for n in range(2,7):
        for a in range(1,n):
            b=n-a
            settings=[(r,r) for r in [RATIOS[i] for i in (0,4,6,7,8)]]
            if min(a,b)==1:settings+=[(r,r) for r in RATIOS[-2:]]
            settings.extend((RATIOS[i],RATIOS[j]) for i,j in [(3,5),(5,3),(2,11),(11,0),(6,8),(8,6)])
            lim=2*n+2
            for h in range(lim+1):
                for x in range(lim-h+1):
                    for y in range(lim-h-x+1):
                        for d in range(lim-h-x-y+1):
                            for r,s in settings:
                                boundary[run(a,b,h,x,y,d,r,s)]+=1
    return boundary

def random_tests():
    rd=Random(15122026)
    stat=Counter()
    for i in range(12000):
        a,b=rd.randint(1,15),rd.randint(1,15)
        if i%3==0:
            b=1
            r=s=rd.choice(RATIOS)
        elif i%3==1:
            r=s=rd.choice(RATIOS[5:9])
        else:
            r,s=rd.choice(RATIOS[:5]),rd.choice(RATIOS[5:])
            if i%2:r,s=s,r
        n=a+b
        h,x,y,d=[rd.randint(0,3*n) for _ in range(4)]
        stat[run(a,b,h,x,y,d,r,s)]+=1
    return stat

def threshold():
    count=0
    for a in range(2,41):
        for b in range(2,a+1):
            for c in range(3,a+2):
                A=['X'*c,'HH']+['H'+'X'*(j<a+1-c) for j in range(a-2)]
                B=['Y'*min(b+1,c)]+['H'+'Y'*(j<b+1-c) for j in range(b-1)]
                for r in [(c-1,1),(c,1)]:
                    check(a,b,a+b-1,a+1,b+1,0,r,r,A,B,True)
                count+=1
    return count

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    stats={}
    for job in [test_steps,threshold,sweep,random_tests]:
        out=job()
        stats[job.__name__]=dict(results=out,total=sum(out.values()) if isinstance(out,dict) else out)
        print(job.__name__,stats[job.__name__],file=__import__('sys').stderr,flush=True)
    print(json.dumps(dict(failures=0,**stats),indent=2,sort_keys=True))
