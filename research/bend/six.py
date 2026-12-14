"""Six owners, nineteen items, fourteen visible, minimum surplus five."""
from itertools import combinations
from functools import reduce
from operator import and_
from prior.ag import inputs, verify, check, cut, visible, OutsideDomain
from prior.ag import cheap_piles, base, fill


def inner(x,r,log,*,mixed_only=False):
    ids = [z for z,v in enumerate(x) if v]
    # One long pile. Equal lengths on the ordinary bases up to one.
    for i in range(6):
        if not mixed_only and cut(6,x,force=i)[0]>=8:
            log.append('one long')
            return cheap_piles(6,x,7,r,1,{i},log)
    # A fourth private item would have to be included if present.
    overloaded = next((1<<i for i in range(6) if x.count(1<<i)==4),None)
    for a,b in combinations(ids,2):
        if x[a]&x[b] or (overloaded and overloaded not in (x[a],x[b])):
            continue
        y = x+[x[a]|x[b]]
        pool = [z for z in ids if z not in (a,b)]+[len(x)]
        B = base(6,y,range(6),pool,1,width=2)
        check(B is not None,'disjoint base')
        v = next(i for i,P in enumerate(B) if len(x) in P)
        B[v].remove(len(x))
        B[v].extend((a,b))
        log.append('disjoint')
        return fill(x,B,[v])
    for t in (2,3,4):
        heavy = next((m for m in x if m.bit_count()==t and x.count(m)==t+3),None)
        for chosen in combinations(ids,t):
            masks = [x[z] for z in chosen]
            common = reduce(and_,masks)
            if common.bit_count()>1 or heavy and heavy not in masks:
                continue
            if common:
                v = common.bit_length()-1
            else:
                v = next(i for i in range(6) if sum(visible(x,i,z) for z in chosen)>=t-1)
            rest = [z for z in ids if z not in chosen]
            B = base(6,x,[i for i in range(6) if i!=v],rest,int(t<4),width=2)
            check(B is not None,'intersecting base')
            B[v] = list(chosen)
            if t==2:
                z, = set(rest).difference(*B)
                B[v].append(z)
            log.append('intersection '+str(t))
            if heavy:
                log.append('heavy '+str(t))
            return fill(x,B,[v])
    raise ValueError('no short intersection')


def allocate(n,masks,ratio,*,trace=None):
    x,r = inputs(n,masks,ratio)
    if n!=6 or len(x)!=19 or x.count(0)!=5 or min(cut(n,x,force=i)[0] for i in range(n))<5:
        raise OutsideDomain('six owners at nineteen')
    log = [] if trace is None else trace
    if r<2:
        B = [[] for _ in range(6)]
        left = list(range(19))
        for i in [0]+list(range(6))*3:
            z = next((a for a in left if visible(x,i,a)),left[0])
            B[i].append(z)
            left.remove(z)
        log.append('small')
        verify(n,x,B,r)
        return B
    B = inner(x,r,log)
    verify(n,x,B,r)
    for i,row in enumerate(B):
        costs = [1 if visible(x,i,z) else r for z in row]
        check(sum(costs)-min(costs)<=2*r,'deletion bound')
    return B
