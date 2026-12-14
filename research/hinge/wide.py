"""Conditional extension for several missing pairs of visible items."""
from allocate import pattern, close_chain, ah
from prior.ag import check, inputs, verify, fill, visible, OutsideDomain, cut


def build(x,B,k,log):
    T = [i for i,P in enumerate(B) if len(P)==3]
    W = [i for i,P in enumerate(B) if len(P)==1]
    H = {}
    for i in T:
        for w in W:
            if sum(visible(x,w,z) for z in B[i])>=2:
                H[i] = w
                break
    P = [list(row) for row in B]
    ends = list(H)[:k]
    rest = [i for i in T if i not in ends]
    used = set()

    def split(i,w):
        check(not {i,w}&used,'repeated split')
        z = next(z for z in P[i] if visible(x,w,z))
        P[i].remove(z)
        P[w].append(z)
        used.update([i,w])

    if len(ends)==k:
        log.append('chains')
        for index,i in enumerate(ends):
            prefix = rest[index::k]
            if not prefix:
                split(i,H[i])
                continue
            changes = close_chain(x,B,prefix[0],prefix,i,H[i],log,partial=True)
            check(used.isdisjoint(changes),'chains overlap')
            used.update(changes)
            for a,row in changes.items():
                P[a] = row
    else:
        log.append('splits')
        for i in ends:
            split(i,H[i])
        for _ in range(k-len(ends)):
            pair = next(((i,w) for i in rest if i not in used for w in W
                         if w not in used and any(visible(x,w,z) for z in P[i])),None)
            if pair is None:
                raise OutsideDomain('insufficient surplus for greedy splits')
            split(*pair)
    return fill(x,P,[i for i,row in enumerate(P) if len(row)==3])


def allocate(n,masks,ratio,*,template=None,trace=None):
    x,r = inputs(n,masks,ratio)
    s = len(x)-2*n
    j = sum(bool(v) for v in x)-n-s
    k = (s-j)//2
    if not 0<=j<s<=n or s-j!=2*k:
        raise OutsideDomain('even difference')
    if template is not None:
        B = [list(row) for row in template]
        vis = sorted(z for z,v in enumerate(x) if v)
        if (len(B)!=n or sorted(z for row in B for z in row)!=vis
                or any(len(row) not in (1,3) or not all(visible(x,i,z) for z in row) for i,row in enumerate(B))):
            raise ValueError('invalid template')
    else:
        B = pattern(n,tuple(x),())
    if isinstance(B,ah.Barrier) or any(pattern(n,tuple(x),(i,)) for i in range(n)):
        raise OutsideDomain('template')
    log = [] if trace is None else trace
    P = build(x,B,k,log)
    verify(n,x,P,r)
    for i,row in enumerate(P):
        costs = [1 if visible(x,i,z) else r for z in row]
        check(sum(costs)-min(costs)<=2*r,'deletion bound')
    return P
