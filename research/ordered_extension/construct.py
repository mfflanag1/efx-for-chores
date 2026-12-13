"""Exact ordered-label constructions. Every set bit means cheap. All owners are zero-based."""
from collections import defaultdict
from itertools import product

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def high(mask, i):
    return 1 - ((mask >> i) & 1)

def subsidy(masks, items, people):
    """Round matchings and binary offsets. Negative occurrence labels denote padding."""
    group=list(people)
    n=len(group)
    require(n>0, 'empty population')
    allbits=(1<<(1+max(group)))-1
    stock=defaultdict(list)
    for e in items:
        stock[masks[e]].append(e)
    stock[allbits].extend(-z-1 for z in range((-len(items))%n))
    # In each round one never needs more than n occurrences of a column.
    order=[allbits]+sorted(a for a in stock if a!=allbits)
    piles={i:[] for i in group}
    while stock:
        order=[a for a in order if stock.get(a)]
        if not order:
            break
        candidates=[(a,e) for a in order for e in reversed(stock[a][-n:])]
        match={}
        def augment(i,seen):
            for a,e in candidates:
                if e not in seen and not high(a,i):
                    seen.add(e)
                    if e not in match or augment(match[e],seen):
                        match[e]=i
                        return True
            return False
        for i in group:
            augment(i,set())
        missing=[i for i in group if i not in match.values()]
        for a,e in candidates:
            if not missing:
                break
            if e not in match:
                match[e]=missing.pop()
        require(len(match)==n, 'invalid round')
        used=defaultdict(int)
        for a,e in candidates:
            if e in match:
                used[a]+=1
                if e>=0:
                    piles[match[e]].append(e)
        for a,count in used.items():
            # Equal labels may be interchanged. Augmentation always uses a suffix.
            require(all(e in match for e in stock[a][-count:]), 'column order mismatch')
            del stock[a][-count:]
            if not stock[a]:
                del stock[a]
        require(all(e>=0 for e in stock.get(allbits,[])[-n:]), 'unused dummy')
    H={i:{j:sum(high(masks[e],i) for e in piles[j]) for j in group} for i in group}
    s=dict.fromkeys(group,0)
    for _ in group:
        s={i:max(H[i][i]-H[i][j]+s[j] for j in group) for i in group}
    require(max(s.values())<=1 and min(s.values())>=0, 'non-binary correction')
    require(all(H[i][i]-H[i][j]<=s[i]-s[j] for i in group for j in group),'subsidy failed')
    require(max(map(len,piles.values()))-min(map(len,piles.values()))<=1,'unbalanced')
    return piles,s

def verify(masks, P, full):
    require(sorted(e for p in P for e in p)==list(range(len(masks))), 'lost labels')
    size=list(map(len,P))
    for i in range(len(P)):
        h=[sum(high(masks[e],i) for e in p) for p in P]
        require(h[i]<=min(h),'low-price-zero failure')
        c=size if full else [a+b for a,b in zip(size,h)]
        require(c[i]-1<=min(c),'upper endpoint failure')
    return P

def complementary(n,masks,cols,C,D,by):
    a,b=len(C),len(D)
    K=max(a,b)+1
    x,y=cols
    require(len(by[x])>=n*K and len(by[y])>=n*K,'complementary stock')
    X,Y=by[x][-n*K:],by[y][-n*K:]
    rest=sorted(set(range(len(masks)))-set(X)-set(Y))
    P,s=subsidy(masks,rest,range(n))
    q=len(rest)//n
    for block,other,hards in [(C,D,Y),(D,C,X)]:
        for i in block:
            for _ in range(K-len(other)-s[i]):
                P[i].append(hards.pop())
    for block,lows in [(C,X),(D,Y)]:
        base,count=divmod(sum(len(P[i]) for i in block)+len(lows),len(block))
        for j,i in enumerate(sorted(block,key=lambda t:-s[t])):
            target=base+(j>=len(block)-count)
            require(q+2*K-1<=target<=q+2*K+n and (target>=q+2*K or s[i]),'offset bound')
            require(target>=len(P[i]),'negative padding')
            while len(P[i])<target:
                P[i].append(lows.pop())
        require(not lows, 'unspent stock')
    return verify(masks,[P[i] for i in range(n)],False)

def construct(n,masks,columns):
    """Return a list of labelled piles. Reject if these sufficient reserve tests do not apply."""
    cols=list(columns); k=len(cols)
    require(n>=2 and k>=2 and len(set(cols))==k and all(0<=v<1<<n for v in [*masks,*cols]),'domain')
    by=defaultdict(list)
    for e,v in enumerate(masks):
        by[v].append(e)
    people=range(n)
    H=[frozenset(c for c in cols if high(c,i)) for i in people]
    M=[i for i in people if 0<len(H[i])<k]
    flat=[i for i in people if i not in M]
    require(M and len(set(H))>=2, 'needs a mixed row and a distinct profile')
    if not flat and len(set(H))==2 and all(len({high(c,i) for i in people})==2 for c in cols):
        require(k==2,'unexpected complementary alphabet')
        return complementary(n,masks,cols,[i for i in people if not high(cols[0],i)],
                             [i for i in people if high(cols[0],i)],by)
    exceptional=[e for e,v in enumerate(masks) if any(high(v,i)!=bool(H[i]) for i in flat)]
    R=len(exceptional)
    ordinary=len(masks)-R
    b=(R+ordinary%n+len(M)-1)//len(M)
    L= n if not flat else 2*n+2*b+2
    stock={c:sum(L*(k+len(H[i])-k*(c in H[i])) for i in people) for c in cols}
    require(all(len(by[c])>=stock[c] for c in cols),'insufficient stock')
    reserve=[defaultdict(list) for _ in people]
    used=set(exceptional)
    for i,c in product(people,cols):
        u=L*(k+len(H[i])-k*(c in H[i]))
        reserve[i][c]=by[c][-u:]
        del by[c][-u:]
        used.update(reserve[i][c])
    regular=sorted(set(range(len(masks)))-used)
    split=len(regular) if not flat else len(regular)//n*n
    P,s=subsidy(masks,regular[:split],people)
    if flat:
        U,t=subsidy(masks,exceptional+regular[split:],M)
        for i in M:
            s[i]+=t[i]
            P[i].extend(U[i])
    for i in M:
        donor=next(((j,c,d) for j in people if H[j]!=H[i] for c in H[i] for d in cols
                    if d not in H[i] and high(c,j)==high(d,j)),None)
        require(donor is not None,'missing donor')
        j,c,d=donor
        for _ in range(s[i]):
            P[j].append(reserve[i][c].pop())
            P[i].append(reserve[j][d].pop())
    for i in people:
        for part in reserve[i].values():
            P[i].extend(part)
    return verify(masks,[P[i] for i in people],not flat)

def cutoff(n):
    """A sufficient second-multiplicity threshold after deleting universal cheap chores."""
    p=(1<<n)-1
    B=4*n*n*(2*n+1)
    for _ in range(n-1):
        B=n*(2*n+1)*(4*n+2*p*(B-1))
    return B
