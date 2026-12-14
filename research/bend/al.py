"""Theorem AL. Common positive prices, m = 2n+s and j = s-2."""
from functools import lru_cache
from itertools import combinations
import networkx as nx
import ah, ai, aj
from prior import ag, ac
from prior.ag import (OutsideDomain, inputs, cut, visible, verify, check, fill,
                      mask, restore, restrict)
from project import project


@lru_cache(maxsize=8192)
def pattern(n, x, marks):
    """Use zero marks, one five, or two fours. Also read an ordinary obstruction."""
    items = [z for z,v in enumerate(x) if v]
    G = nx.Graph()
    G.add_nodes_from(items)
    slots = []
    for i in range(n):
        width = (5 if len(marks)==1 else 4) if i in marks else 3
        row = [(i,a) for a in range(width)]
        slots.append(row)
        G.add_nodes_from(row)
        if width==3:
            G.add_edge(row[1],row[2])
        G.add_edges_from((b,z) for b in row for z in items if visible(x,i,z))
    M = ah.maximum(G)
    gap = len(G)-2*len(M)
    if not gap:
        mate = {u:v for a,b in M for u,v in [(a,b),(b,a)]}
        return tuple(tuple(mate[u] for u in row if isinstance(mate[u],int))
                     for row in slots)
    if marks:
        return None
    D = ah.barrier(G,gap)
    T = [i for i,row in enumerate(slots) if all(v in D for v in row)]
    cert = ah.describe(n,x,T,[z for z in items if z in D],None)
    check(cert.deficiency==gap and gap>=2,'ordinary certificate')
    return cert


def start(n,x,s,r,B,log):
    """Finish two fours, or a five whose owner misses an item on each triple."""
    P = [list(row) for row in B]
    empty = [z for z,v in enumerate(x) if not v]
    held = {}
    threshold = max(map(len,P))-1
    for i,row in enumerate(P):
        if len(row)==1:
            if r>=threshold:
                held[i] = row.pop()
            row.append(empty.pop())
    check(not empty,'empty count')
    log.append('exchange' if held else 'direct')
    restore(x,r,P,held,log,set(range(n))-set(held))
    return P


def close_chain(x,B,first,triples,last,w,log,*,partial=False):
    """The last transfer forms a second pair or the only pair in the five case."""
    long = len(B[first])==5
    # A four left at the start never needs protection from a fully cheap triple.
    y = [v & ~(1<<first) for v in x] if long else x
    offers = {z:aj.Offer(first,{first:[a for a in B[first] if a!=z]},None)
              for z in B[first][:2]}
    for i in triples:
        if i in (first,last):
            continue
        offers = aj.two_offers(y,B,i,offers,log)
        log.append('link')
    out = next(z for z in B[last] if visible(y,w,z))
    a,b = [z for z in B[last] if z!=out]
    spare,node,changes,holder = aj.walk(y,B,last,a,b,offers,log)
    if changes:
        # The last displaced holder saw the key passed to the final holder.
        w = next(i for i,row in changes.items() if len(row)==1 and visible(y,i,spare))
        log.append('changed end')
    else:
        check(spare==out,'initial end')
        log.append('unchanged end')
    P = [list(row) for row in B]
    used = set()
    while node is not None:
        check(used.isdisjoint(node.changes),'intersecting paths')
        used.update(node.changes)
        for i,row in node.changes.items():
            P[i] = row.copy()
        node = node.incoming
    check(len(P[w])==1 and visible(y,w,spare),'final pair')
    P[w].append(spare)
    if long:
        check(not any(visible(x,w,z) for z in B[first]),'pair sees five')
    if partial:
        return {i:P[i] for i in used|{w}}
    return fill(x,P,[i for i,row in enumerate(P) if len(row)>=3])


def contact(x,B,T,W):
    return next(((i,w) for i in T for w in W
                 if sum(visible(x,w,z) for z in B[i])>=2),None)


def ordinary(x,B,log):
    """No five is possible. An ordinary matching gives s-1 triples."""
    T = [i for i,row in enumerate(B) if len(row)==3]
    W = [i for i,row in enumerate(B) if len(row)==1]
    target = contact(x,B,T,W)
    if target:
        log.append('ordinary chain')
        last,w = target
        first = next(i for i in T if i!=last)
        return close_chain(x,B,first,T,last,w,log)
    log.append('ordinary split')
    P = [list(row) for row in B]
    i,w,z = next((i,w,z) for i in T for w in W for z in P[i] if visible(x,w,z))
    P[i].remove(z)
    P[w].append(z)
    return fill(x,P,[a for a in T if a!=i])


def five(n,x,s,r,B,i,log):
    """A five at i and no two fours involving i. Assume connected incidence."""
    T = [j for j,row in enumerate(B) if len(row)==3]
    W = [j for j,row in enumerate(B) if len(row)==1]
    target = contact(x,B,T,W)
    sees = any(all(visible(x,i,z) for z in B[a]) for a in T)
    if r>=4 and not sees:
        log.append('five exchange')
        return start(n,x,s,r,B,log)
    if target:
        log.append('five chain')
        return close_chain(x,B,i,T,*target,log)
    if r>=3 and not sees:
        log.append('five direct')
        return start(n,x,s,r,B,log)
    log.append('five split')
    P = [list(row) for row in B]
    w,z = next((w,z) for w in W for z in P[i] if visible(x,w,z))
    P[i].remove(z)
    P[w].append(z)
    return fill(x,P,[i]+T)


def solve(n,x,s,r,log):
    j = s-2
    private = next((i for i in range(n) if x.count(1<<i)==3),None)
    if private is not None:
        i = private
        log.append('private triple '+str(s))
        R = [a for a in range(n) if a!=i]
        rem = [z for z,v in enumerate(x) if v!=1<<i]
        y = restrict(x,R,rem)
        if s==4:
            B = ac.inner(n-1,y,3,r,log)
        elif s==5:
            B = solve(n-1,y,4,r,log)
        else:
            B = ag.core(n-1,y,s-1,r,log)
        check(all(len(P)>1 or not y[P[0]] for P in B),'return')
        return ai.lift(n,x,[i],{i:[z for z,v in enumerate(x) if v==1<<i]},R,rem,B)
    parts = ah.describe(n,x,[],[],None).components
    if len(parts)>1:
        check(len(parts)==2,'components')
        return ah.split(n,x,s,j,parts,log)
    B = pattern(n,tuple(x),())
    if isinstance(B,ah.Barrier):
        log.append('ordinary barrier')
        return barrier(n,x,s,B,log)
    for i in range(n):
        F = pattern(n,tuple(x),(i,))
        if F is None:
            continue
        for a in range(n):
            if a==i:
                continue
            Q = pattern(n,tuple(x),tuple(sorted([i,a])))
            if Q is not None:
                log.append('two fours')
                return start(n,x,s,r,Q,log)
        return five(n,x,s,r,F,i,log)
    return ordinary(x,B,log)


def barrier(n,x,s,cert,log):
    p = max(3,s-2)-len(cert.deleted)
    log.append('cut '+str(max(0,p))+' h'+str(len(cert.owners)))
    if p<=1:
        return ai.many(n,x,s,s-2,cert,log)
    if not cert.deleted:
        return ah.split(n,x,s,s-2,cert.components,log)
    check(p==3 and s==6 and len(cert.deleted)==1,'three threes')
    return ai.multiple(n,x,s,s-2,cert,log)


def allocate(n,masks,ratio,*,trace=None):
    x,r = inputs(n,masks,ratio)
    s = len(x)-2*n
    j = sum(bool(v) for v in x)-n-s
    if not 4<=s<=n or j!=s-2:
        raise OutsideDomain('inventory')
    if any(cut(n,x,force=i)[0]<max(3,s-2) for i in range(n)):
        raise OutsideDomain('surplus')
    log = [] if trace is None else trace
    if r<2:
        log.append('small')
        P = [[] for _ in range(n)]
        left = list(range(len(x)))
        for i in list(range(s))+list(range(n))*2:
            z = next((a for a in left if visible(x,i,a)),left[0])
            P[i].append(z)
            left.remove(z)
    elif ai.capped(n,x,s):
        P = solve(n,x,s,r,log)
    else:
        P = project(n,x,s,r,log)
    verify(n,x,P,r)
    for i,row in enumerate(P):
        costs = [1 if visible(x,i,z) else r for z in row]
        check(sum(costs)-min(costs)<=2*r,'deletion bound')
    return P
