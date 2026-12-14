"""Five agents, sixteen chores, surplus four, at least two empty items."""
from itertools import combinations
from prior import ag
from prior.ag import (check,inputs,visible,base,mask,balance,fill,restore,verify,
                      restrict,cut,OutsideDomain)


def round_step(n,x,r,log):
    """Leave one empty per owner to be restored at the end."""
    items=[z for z,v in enumerate(x) if v]
    empty=[z for z,v in enumerate(x) if not v]
    extra=len(empty)-n
    log.append('round '+str(n)+' '+str(extra))
    wid=2 if extra==0 else 1
    P=base(n,x,range(n),items,len(items)-wid*n,width=wid)
    if extra:
        # Before restoring one empty item per pile, allow precisely one triple.
        for a in range(n):
            for S in combinations([i for i in range(n) if i!=a],extra):
                try:M=balance(x,range(n),items,{i:1 if i in S else 3 if i==a else 2 for i in range(n)})
                except OutsideDomain:continue
                P=[M[i] for i in range(n)]
                held={i:P[i].pop() for i in S}
                for i in S:P[i].append(empty.pop())
                restore(x,r,P,held,log,set(range(n))-set(S))
                return fill_round(P,empty)
        raise ValueError('missing small layer')
    check(P is not None,'round')
    return fill_round(P,empty)


def fill_round(P,empty):
    check(len(P)==len(empty),'round count')
    return [row+[z] for row,z in zip(P,empty)]


def remove(n,x,r,j,T,stock,log):
    R=sorted(set(range(n))-set(T))
    l=j+len(T)-len(stock)
    d=min(len(T),-l)
    check(-2<=l<=0,'shift')
    log.append('remove '+str(len(T))+' '+str(l))
    for A in combinations(T,d):
        try:P=balance(x,T,stock,{i:2+int(i in A) for i in T})
        except OutsideDomain:continue
        break
    else:raise ValueError('triples')
    rem=sorted(set(range(len(x)))-{z for row in P.values() for z in row})
    y=restrict(x,R,rem)
    B=round_step(len(R),y,r,log)
    check(all(len(Q)>=2 for Q in B),'return')
    for i,row in zip(R,B):P[i]=[rem[z] for z in row]
    return [P[i] for i in range(n)]


def disjoint(x,items,left):
    if not left:return []
    for i,a in enumerate(items):
        for b in items[i+1:]:
            if x[a]&x[b]:continue
            path=disjoint(x,[z for z in items[i+1:] if z!=b],left-1)
            if path is not None:return [(a,b)]+path
    return None


def visible_mark(x,items,log):
    B=ag.single_mark(5,x,6,items,log)
    if B is not None:return B
    for marked in combinations(items,4):
        common=31
        for z in marked:common&=x[z]
        if common.bit_count()!=1:continue
        v=common.bit_length()-1
        B=base(5,x,[i for i in range(5) if i!=v],sorted(set(items)-set(marked)),0,width=2)
        if B is not None:
            B[v]=list(marked)
            log.append('unique four')
            return fill(x,B,[v])
    raise ValueError('one mark')


def special(x,items,log):
    for h in range(5):
        if x.count(1<<h)!=3:continue
        others=[i for i in range(5) if i!=h]
        L=mask(others)
        B=[[] for _ in range(5)]
        B[h]=[z for z in items if x[z]&L==0]
        for i in others:B[i]=[z for z in items if x[z]&L==1<<i]
        common=[z for z in items if x[z]&L==L]
        if len(common)!=3 or any(len(B[i])!=2 for i in others):continue
        log.append('four patterns')
        B[others[0]]+=common[:2]
        B[others[1]]+=common[2:]
        return fill(x,B,[h]+others[:2])
    raise ValueError('classification')


def large(x,r,j,log):
    items=[z for z,v in enumerate(x) if v]
    for a,limit in [(1,4),(2,6),(3,8)]:
        for T in combinations(range(5),a):
            stock=[z for z in items if not x[z]&~mask(T)]
            if len(stock)>=limit:return remove(5,x,r,j,T,stock,log)
    for A in combinations(range(5),j):
        try:B=ag.cheap_piles(5,x,6,r,j,set(A),[])
        except OutsideDomain:continue
        log.append('long '+str(j))
        return B
    pairs=disjoint(x,items,j)
    if pairs:
        log.append('compress '+str(j))
        B=ag.compress(5,x,6,pairs,items)
        check(B is not None,'compression')
        return B
    if j==1:return visible_mark(x,items,log)
    check(j==3,'missing two')
    return special(x,items,log)


def reduced(masks,ratio,*,trace=None):
    x,r=inputs(5,masks,ratio)
    if len(x)!=16 or x.count(0)<2 or any(cut(5,x,force=i)[0]<4 for i in range(5)):
        raise OutsideDomain('five-agent return')
    j=5-x.count(0)
    log=[] if trace is None else trace
    if r<2:
        raise OutsideDomain('return is required only at r>=2')
    B=round_step(5,x,r,log) if j<=0 else large(x,r,j,log)
    verify(5,x,B,r)
    for i,P in enumerate(B):
        c=[1 if visible(x,i,z) else r for z in P]
        check(sum(c)-min(c)<=2*r,'deletion ceiling')
    return B
