"""Marked inventory j=s-1. Labels and agents start at zero."""
from dataclasses import dataclass
from reduced import reduced
import ah,ai
from prior import ag,ac
from prior.ag import (OutsideDomain,inputs,check,cut,mask,base,restore,fill,
                      visible,restrict,verify,balance)


@dataclass
class Offer:
    """A local assignment that can donate an item, with a pointer to the previous offer."""
    holder:int
    changes:dict
    incoming:object


def walk(x,B,holder,anchor,key,offers,log):
    """Retain anchor and key. A blocking observer takes both and keeps her old item."""
    changes={}
    visited=set()
    while True:
        check(holder not in visited,'repeating receiver')
        visited.add(holder)
        P=changes.get(holder,B[holder])
        spare,=set(P)-{anchor,key}
        for item,previous in offers.items():
            rivals=x[anchor]&x[key]&x[item]&~(1<<holder)
            if not rivals:
                return spare,Offer(holder,{**changes,holder:[anchor,key,item]},previous),changes,holder
        # Both choices are blocked. Follow one the present holder misses.
        item=next(z for z in offers if not visible(x,holder,z))
        rivals=x[anchor]&x[key]&x[item]
        nxt=(rivals&-rivals).bit_length()-1
        single,=changes.get(nxt,B[nxt])
        changes[holder]=[spare]
        changes[nxt]=[anchor,key,single]
        log.append('switch')
        holder,key=nxt,single


def two_offers(x,B,i,offers,log):
    a,b,_=B[i]
    p,first,changes,holder=walk(x,B,i,a,b,offers,log)
    mid=[changes.get(k,P) for k,P in enumerate(B)]
    key=next(z for z in mid[holder] if z!=p)
    q,second,_,_=walk(x,mid,holder,p,key,offers,log)
    second.changes={**changes,**second.changes}
    check(q!=p,'distinct offers')
    return {p:first,q:second}


def chain(x,B,triples,stock,log):
    """Offer two choices simultaneously present in a reachable template, then backtrack."""
    first,*rest=triples
    offers={}
    for z in sorted(stock.intersection(B[first]))[:2]:
        offers[z]=Offer(first,{first:[w for w in B[first] if w!=z]},None)
    check(len(offers)==2,'first stock')
    for i in rest:
        log.append('link')
        offers=two_offers(x,B,i,offers,log)
    spare=next(z for z in offers if z in stock)
    node=offers[spare]
    changes={}
    while node is not None:
        check(changes.keys().isdisjoint(node.changes),'overlapping paths')
        changes.update(node.changes)
        node=node.incoming
    return first,spare,changes


def isolated(n,x,B,w,cert,log):
    """The pair at w exposes two copies in the marked graph."""
    check(len(B[w])==2 and cert.deficiency==2,'pair')
    check(all(len(B[i])==3 for i in cert.owners),'fixed owners')
    changes={}
    ends=[]
    for C,W in cert.components:
        triples=[i for i in C if len(B[i])==3]
        if not triples:continue
        log.append('group '+str(len(triples)))
        first,spare,delta=chain(x,B,triples,set(W),log)
        check(set(delta)<=set(C),'stock group')
        changes.update(delta)
        ends.append((first,spare))
    check(len(ends)>=2,'distinct groups')
    P=[list(changes.get(i,row)) for i,row in enumerate(B)]
    for a,(first,_) in enumerate(ends):P[first].append(ends[a-1][1])
    return fill(x,P,[i for i,row in enumerate(P) if len(row)==3])


def marked_failure(n,x,s,cert,log):
    """A cut in which the mark is not isolated, or a cut for the one-dummy graph."""
    j=s-1
    p=s-2-len(cert.deleted)
    log.append('cut '+str(max(p,0))+' h'+str(len(cert.owners)))
    if p<=1:return ai.many(n,x,s,j,cert,log)
    if len(cert.components)==2:return ah.split(n,x,s,j,cert.components,log)
    # At most one deleted item. Try every assignment to a group it touches.
    log.append('three groups')
    for order in range(3):
        from dataclasses import replace
        G=cert.components
        trial=replace(cert,components=G[order:]+G[:order])
        # ai.multiple favors the largest group touched, breaking ties by order.
        try:return ai.multiple(n,x,s,j,trial,log)
        except ValueError as exc:
            if not isinstance(exc.args[0],tuple) or exc.args[0][0]!='group quotas':raise
    raise ValueError('few groups')


def paired(n,x,log):
    """One dummy. Remove a trailing empty item for AH's parameter convention."""
    check(x[-1]==0,'trailing empty')
    result=ah.parity(n,tuple(x[:-1]),None)
    if isinstance(result,ah.Barrier):return result
    B=[list(P) for P in result]
    used={z for P in B for z in P}
    spare,=[z for z,v in enumerate(x) if v and z not in used]
    w=next(i for i in range(n) if visible(x,i,spare))
    B[w].append(spare)
    return w,B


def core(n,x,s,r,log):
    for i in range(n):
        if x.count(1<<i)==3:
            log.append('private')
            R=[k for k in range(n) if i!=k]
            rem=[z for z,v in enumerate(x) if v!=1<<i]
            y=restrict(x,R,rem)
            if s==4:B=ac.inner(n-1,y,3,r,log)
            elif s>=6:B=ah.main_core(n-1,y,s-1,s-2,r,log)
            else:B=core(n-1,y,4,r,log)
            check(all(len(P)>1 or not y[P[0]] for P in B),'singleton')
            return ai.lift(n,x,[i],{i:[z for z,v in enumerate(x) if v==1<<i]},R,rem,B)
    if n==s:
        log.append('full')
        B=base(n,x,range(n),[z for z,v in enumerate(x) if v],n-1,width=2)
        i=next(i for i,P in enumerate(B) if len(P)==2)
        for k,P in enumerate(B):
            seen=[z for z in P if visible(x,i,z)]
            if k!=i and len(seen)>=2:
                B[i]+=seen[:2]
                for z in seen[:2]:B[k].remove(z)
                return ah.cheapest(n,x,s,r,B,log)
        return fill(x,B,[k for k in range(n) if k!=i])
    # An empty item is always last in the sorted list.
    boards={}
    for mark in range(n):
        R=ah.parity(n,tuple(x),mark)
        if not isinstance(R,ah.Barrier):return ah.cheapest(n,x,s,r,R,log)
        if not any(mark in C and not W for C,W in R.components):
            log.append('ordinary cut')
            return marked_failure(n,x,s,R,log)
        boards[mark]=R
    result=paired(n,x,log)
    if isinstance(result,ah.Barrier):
        log.append('dummy cut')
        return marked_failure(n,x,s,result,log)
    w,B=result
    check(len(B[w])==2,'quad was possible')
    log.append('isolated')
    return isolated(n,x,B,w,boards[w],log)


def allocate(n,masks,ratio,*,trace=None):
    x,r=inputs(n,masks,ratio)
    s=len(x)-2*n
    j=sum(bool(v) for v in x)-n-s
    if not 5<=s<=n or (j!=s-1 and not (n==s==6 and j==6)):raise OutsideDomain('inventory')
    if any(cut(n,x,force=i)[0]<s-2 for i in range(n)):raise OutsideDomain('surplus')
    log=[] if trace is None else trace
    if r<2:
        log.append('small')
        B=[[] for _ in range(n)]
        left=list(range(len(x)))
        for i in list(range(s))+list(range(n))*2:
            z=next((a for a in left if visible(x,i,a)),left[0])
            B[i].append(z)
            left.remove(z)
    elif not ai.capped(n,x,s):
        if n!=6:raise OutsideDomain('concentration')
        i=next((i for i in range(6) if x.count(1<<i)>=4),None)
        if s==6 and i is not None:
            log.append('five return')
            pair=[z for z,v in enumerate(x) if v==1<<i][:2]
            rem=sorted(set(range(18))-set(pair))
            R=[a for a in range(6) if a!=i]
            P=reduced(restrict(x,R,rem),r,trace=log)
            B=ai.lift(6,x,[i],{i:pair},R,rem,P)
        else:B=ai.project(n,x,s,j,r,log)
    elif j==s:B=ai.core(n,x,s,j,r,log)
    else:
        perm=sorted(range(len(x)),key=lambda z:not x[z])
        P=core(n,[x[z] for z in perm],s,r,log)
        B=[[perm[z] for z in row] for row in P]
    verify(n,x,B,r)
    for i,row in enumerate(B):
        costs=[1 if visible(x,i,z) else r for z in row]
        check(sum(costs)-min(costs)<=2*r,'deletion bound')
    return B
