"""Construct an EFX allocation for (a,b,1), a>=b>=1, 5<=n<=10.
Give the rational ratio and an iterable of three-bit cheap masks (A=1,B=2,C=4).
Outputs lists of zero-based item indices, A owners then B owners then C.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from itertools import chain
from random import Random
import json
base=Path(__file__).resolve().parent
@lru_cache(None)
def pairs(a,b):
    n=a+b+1
    path=base/f'case-{a}-{b}.txt' if n!=5 else base.parent/'singleton'/f'pair_{a}{b}1.txt'
    z=defaultdict(list)
    for line in path.open():
        aa,bb,h,x,y,_,l,d,r,e,*v=map(int,line.split())
        z[h,x,y].append((F(l,d),F(r,e) if e else None,v))
    return z

@lru_cache(1)
def direct(n):
    z=defaultdict(list)
    for line in (base/f'lifted-{n}.txt').open():
        l,d,r,e,*w=line.split()
        h=Counter(''.join(w))
        z[tuple(h[str(j)] for j in [0,1,2,4,6])].append((F(int(l),int(d)),F(int(r),int(e)),w))
    return z

def allocate(a,b,r,masks):
    r=F(r);n=a+b+1
    masks=tuple(masks)
    if not (5<=n<=10 and a>=b>=1 and r>=1 and all(type(m)==int and 0<=m<=7 for m in masks)):
        raise ValueError("requires a>=b>=1, 5<=a+b+1<=10, r>=1 and masks in 0..7")
    cost=[[r.denominator if m&t else r.numerator for m in masks] for t in [1]*a+[2]*b+[4]]
    def matching(z):
        adj=[]
        for row in cost:
            loads=[sum(row[j] for j in pile) for pile in z]
            least=min(loads)
            adj.append([i for i,pile in enumerate(z) if not pile or loads[i]-min(row[j] for j in pile)<=least])
        if n==5 and len(set(adj[0]+adj[a]))<n:return
        match={}
        def augment(i,used):
            for j in adj[i]:
                if j in used:continue
                used.add(j)
                if j not in match or augment(match[j],used):
                    match[j]=i
                    return True
            return False
        if all(augment(i,set()) for i in range(n)):
            return [z[j] for j in sorted(match,key=match.get)]
    def finish(z,tag):
        assert sorted(chain.from_iterable(z))==list(range(len(masks)))
        for row,w in zip(cost,z):
            total=sum(row[j] for j in w)
            least=min(sum(row[j] for j in pile) for pile in z)
            for e in w:assert total-row[e]<=least
        return z,tag
    if n>5 and r<=2:
        # Initial short round of s agents followed by q full rounds.
        left=list(range(len(masks)));z=[[] for _ in cost]
        q,s=divmod(len(left),n)
        for i in list(range(s))+q*list(range(n)):
            e=min(left,key=cost[i].__getitem__)
            left.remove(e);z[i].append(e)
        return finish(z,'round_robin')
    deleted=[];pool=[]
    for j,m in enumerate(masks):
        # For n=5 keep the identity of the exceptional singleton fixed.
        remove=(m&3)==3 or (n>5 and b==1 and (m&5)==5)
        (deleted if remove else pool).append(j)
    f=lambda k:k if k<n else n+k%n
    def attempt(A,B,C):
        X=[j for j in pool if masks[j]&A];Y=[j for j in pool if masks[j]&B]
        H=[j for j in pool if not masks[j]&(A|B)]
        h=len(H)%n;x=f(len(X));y=f(len(Y))
        if a==b and x<y:return None
        if r==1:
            return matching([pool[i::n] for i in range(n)]),'cardinality'
        def mark(X,Y):
            # H rounds use actual labels. The singleton remains free to choose.
            seeds=h+len(Y)
            z=[[] for _ in cost]
            loads=[r.numerator]*seeds+[0]*(n-seeds)
            for j in X:
                i=min(range(n),key=loads.__getitem__)
                z[i].append(j);loads[i]+=r.denominator
            ids=sorted(range(seeds),key=lambda i:len(z[i]))
            for i,j in zip(ids,H[:h]+Y):z[i].append(j)
            for i,w in enumerate(z):w.extend(H[h+i::n])
            return matching(z),'marking'
        if x>=n and h>=b and b<h+y<=n:return mark(X,Y)
        if y>=n and h>=a and a<h+x<=n:return mark(Y,X)
        if b==1 and (h,x,y)==(0,n-1,n+1):
            hi=lambda j: not (masks[j]&C)
            X.sort(key=hi);Y.sort(key=hi);H.sort(key=hi)
            if not hi(X[0]) or hi(Y[-1]):
                k=(len(Y)-n-1)//n
                # Put one most expensive Y on the YY pile.
                z=[[X[0]]+Y[:k+1]]+[[j] for j in X[1:]]+[[Y[-1]]]
                for i in range(1,n):z[i].extend(Y[k+i:-1:n-1])
            else:
                if r<=n-1:
                    s=max(2,-(-r.numerator//r.denominator))
                    z=[Y[:2],Y[2:4],X[:s]]+[[j] for j in X[s:]]+[[] for _ in range(s-2)]
                    for i in range(3,n):z[i].append(Y[i+1])
                else:
                    z=[Y[:n+1:2],Y[1:n+1:2],X[:2]]+[[j] for j in X[2:]]
                for i,w in enumerate(z):w.extend(Y[n+1+i::n])
            t=len(H)//n
            for i,w in enumerate(z):w.extend(H[i*t:(i+1)*t])
            return matching(z),'exception'
        for lo,up,words in pairs(a,b)[h,x,y]:
            if lo>r or (up is not None and up<r):continue
            P,Q=[[[] for _ in cost] for _ in range(2)]
            for k,(items,rem) in enumerate(zip((X,Y,H),(x,y,h))):
                full=(len(items)-rem)//n
                p=[j+full for j in words[k:3*n:3]]
                q=[j+full for j in words[3*n+k::3]]
                idx=0
                for i in range(1,n):
                    t=min(p[i],q[i])
                    P[i].extend(items[idx:idx+t]);Q[i].extend(items[idx:idx+t])
                    p[i]-=t;q[i]-=t;idx+=t
                for counts,z in [(p,P),(q,Q)]:
                    m=idx
                    for i,t in enumerate(counts):
                        z[i].extend(items[m:m+t]);m+=t
                    assert m==len(items)
            return matching(P) or matching(Q),('paired' if words[:3*n]!=words[3*n:] else 'common')
    ans=attempt(1,2,4)
    if ans is None and (a==b or b==1):ans=attempt(2,1,4) if a==b else attempt(1,4,2)
    if ans is None:
        assert b==1 and n>=8
        groups={k:[j for j in pool if masks[j]==k] for k in (0,1,2,4,6)}
        if f(len(groups[2]))>f(len(groups[4])):groups[2],groups[4]=groups[4],groups[2]
        key=tuple((len(v)%n if k==0 else f(len(v))) for k,v in groups.items())
        for l,u,words in direct(n)[key]:
            if l<=r<=u:
                z=[[groups[int(j)].pop() for j in word] for word in words]
                for items in groups.values():
                    assert len(items)%n==0
                    for i,w in enumerate(z):w.extend(items[i::n])
                ans=matching(z),'direct'
                break
    z,tag=ans
    if z is None:raise AssertionError((a,b,r,masks,tag))
    for e in deleted:
        for i,pile in enumerate(z):
            cand=matching(z[:i]+[pile+[e]]+z[i+1:])
            if cand is not None:z=cand;break
        else:raise AssertionError("insertion")
    return finish(z,tag)

def regression():
    rng=Random(20261212);total=Counter()
    def run(a,b,r,masks):
        rng.shuffle(masks)
        _,how=allocate(a,b,r,masks)
        total[how]+=1
    for n in range(5,11):
        for b in range(1,(n-1)//2+1):
            a=n-1-b
            for _ in range(180):
                r=rng.choice([F(1),F(3,2),F(2),F(2001,1000),F(5,2),F(4),F(7),F(123456789,7)])
                run(a,b,r,[rng.choice([0,1,2,3,4,5,6,7]) for _ in range(rng.randrange(80))])
            for (h,x,y),rows in pairs(a,b).items():
                for l,u,w in rows:
                    if w[:3*n]==w[3*n:]:continue
                    z=[rng.choice([m,m+4]) for m,k in ((0,h),(1,x),(2,y)) for _ in range(k+n*(m==0 or k>=n))]
                    run(a,b,l+1 if not u else (l+u)/2,z+[3,7])
            if b==1:
                for r in [F(1),F(3,2),F(5,2),F(n-1),F(80)]:
                    for x,y in [(1,6),(1,2),(5,6)]:
                        run(a,b,r,[x]*(n-1)+[y]*(3*n+1)+[4]*(2*n)+[3,7])
        if n>=8:
            for key in rng.sample(list(direct(n)),200):
                z=[m for m,k in zip((0,1,2,4,6),key) for _ in range(k+(n if k>=n or not m else 0))]
                run(n-2,1,F(201,100),z+[3,5,7])
    assert set(total)==set('common cardinality paired round_robin direct marking exception'.split())
    print(json.dumps(dict(total=sum(total.values()),by_method=total),indent=2))
if __name__=='__main__':regression()
