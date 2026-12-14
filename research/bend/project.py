"""Concentrated groups at j = s-2."""
from math import ceil
import six
from prior import ac, ag
from prior.ag import OutsideDomain, cut, mask, check, balance, base, restore, restrict
from ai import lift


def private_cycle(k,y,b,parts,log):
    """One more base item in every block. All crossed piles have length three."""
    log.append('crossed triples')
    check(len(parts)==b,'number of blocks')
    P = [[] for _ in range(k)]
    private = []
    stock = {z for z,v in enumerate(y) if v}
    for H in parts:
        ids = [z for z,v in enumerate(y) if v and not v & ~mask(H)]
        check(len(ids)==len(H)+1,'local stock')
        private.append(ids)
        stock.difference_update(ids)
    common = sorted(stock)
    check(len(common)==b-1,'common')
    spare = []
    recipients = []
    for g,H in enumerate(parts):
        G = sorted(H)
        ids = private[g]
        if g==b-1:
            M = balance(y,G,ids,{i:1+int(i==G[0]) for i in G})
            for i in G:
                P[i] = M[i]
        else:
            spare.append(ids.pop())
            M = balance(y,G,ids,{i:1 for i in G})
            for i in G:
                P[i] = M[i]
            w = next(i for i in G if y[common[g]]>>i&1)
            recipients.append(w)
            P[w].append(common[g])
    for i,z in zip(recipients,spare[1:]+spare[:1]):
        P[i].append(z)
    empty = [z for z,v in enumerate(y) if not v]
    for i in range(k):
        if i not in recipients:
            P[i].append(empty.pop())
    check(not empty,'cycle empties')
    return P


def one_over(k,y,b,r,log):
    """AC with j=b-1, protecting the four that will return."""
    extra = []
    P = ac.inner(k,y,b,r,extra)
    if 'private cycle' in extra:
        root,parts = ac.blocks(k,y,b)
        check(root is None,'tight blocks')
        P = private_cycle(k,y,b,parts,log)
    else:
        log.extend(extra)
    for row in P:
        check(len(row)>=3 or (any(not y[z] for z in row) and len(row)-1+r>=3),
              'external cost for four')
    return P


def full(k,y,b,r,extra,log):
    visible = [z for z,v in enumerate(y) if v]
    empty = [z for z,v in enumerate(y) if not v]
    check(len(empty)==k+extra,'full count')
    width = 1 if b<=k else 2
    P = base(k,y,range(k),visible,len(visible)-width*k,width=width)
    check(P is not None,'full base')
    if extra:
        w = next(i for i,row in enumerate(P) if len(row)==1)
        held = {w:P[w].pop()}
        P[w].append(empty.pop())
        restore(y,r,P,held,log,set(range(k))-{w})
    for row in P:
        row.append(empty.pop())
    return P


def project(n,x,s,r,log):
    # Among maximizers of M(T)-3|T| choose the largest T.
    _,R = cut(n,x,c=3,largest=False)
    R = sorted(R)
    T = sorted(set(range(n))-set(R))
    a,k = len(T),len(R)
    inside = [z for z,v in enumerate(x) if v and not v&mask(R)]
    u = len(inside)-3*a
    low = s-2+a-len(inside)
    check(u>0 and a>0 and low>=-2,'maximizer')
    log.append('project '+str(low))
    six_return = low>0 and u>=2 and n==7
    if six_return:
        check((s,a,u,low)==(7,1,2,1),"six return")
        piles = balance(x,T,inside,{T[0]:2})
    elif low<=0:
        d = min(-low,a)
        piles = balance(x,T,inside,{i:2+int(i in T[:d]) for i in T})
    elif u==1:
        M = base(n,x,T,inside,1,width=3)
        check(M is not None,'three and one')
        piles = {i:M[i] for i in T}
    else:
        piles = balance(x,T,inside,{i:3 for i in T})
    used = {z for row in piles.values() for z in row}
    rem = [z for z in range(len(x)) if z not in used]
    y = restrict(x,R,rem)
    if six_return:
        log.append("six return")
        B = six.allocate(k,y,r,trace=log)
    elif low<=0:
        B = full(k,y,s+low,r,-low-d,log)
    elif u==1:
        B = one_over(k,y,s-a-1,r,log)
    else:
        b,l = s-a,low+a
        check(2<=l<=b-4 and 6<=b<=k,'residual parameters')
        log.append('triple return')
        B = ag.core(k,y,b,r,log) if a==1 else ac.inner(k,y,b,r,log)
        # Empty items are interchangeable for the remaining owners.
        singles = [row for row in B if len(row)==1]
        check(all(not y[row[0]] for row in singles),'residual singleton')
        bound = (ceil(r)-2)*(s-5)-(s-1)
        if len(singles)>x.count(0):
            check(bound>x.count(0),'singleton count')
            raise OutsideDomain('more singletons than original empty items')
        free = [(row,j) for row in B if len(row)>1 for j,z in enumerate(row) if not x[rem[z]]]
        for row in singles:
            if x[rem[row[0]]]:
                other,j = free.pop()
                other[j],row[0] = row[0],other[j]
                log.append('relabel')
    return lift(n,x,T,piles,R,rem,B)
