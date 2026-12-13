"""Additional twelve-nonempty-item result. Labels have the convention of allocate.py."""
from itertools import combinations
from allocate import inputs,check,matching,verify,cut,cheap_piles,OutsideDomain


def base(x,owners,items,num):
    slots=[(i,a) for a in range(2) for i in owners]
    M=matching(x,slots,items)
    if any((i,0) not in M for i in owners) or len(M)<len(owners)+num:return None
    B=[[M[i,0]] if i in owners else [] for i in range(6)]
    for i in owners:
        if num and (i,1) in M:
            num-=1
            B[i].append(M[i,1])
    return B


def marked(x,items,trace):
    agents=list(range(6))
    pairs=list(combinations(items,2))
    for a,b in pairs:
        if x[a]&x[b]:continue
        y=x+[x[a]|x[b]]
        pool=[z for z in items if z not in (a,b)]+[17]
        B=base(y,agents,pool,5)
        if B is not None:
            p=next(i for i in agents if 17 in B[i])
            B[p].remove(17)
            B[p].extend([a,b])
            trace.append('disjoint')
            return B,p
    for a,b in pairs:
        common=x[a]&x[b]
        if common.bit_count()!=1:continue
        p=common.bit_length()-1
        pool=[z for z in items if z not in (a,b)]
        B=base(x,[i for i in agents if i!=p],pool,4)
        if B is not None:
            left=set(pool)-{z for P in B for z in P}
            check(len(left)==1,'spare')
            B[p]=[a,b,left.pop()]
            trace.append('unique')
            return B,p
    if min(x[z].bit_count() for z in items)>=4:
        for a,b,c in combinations(items,3):
            common=x[a]&x[b]&x[c]
            if common.bit_count()>1:continue
            p=(common or (x[a]&x[b])).bit_length()-1
            pool=[z for z in items if z not in (a,b,c)]
            B=base(x,[i for i in agents if i!=p],pool,4)
            check(B is not None,'triple reservation')
            B[p]=[a,b,c]
            trace.append('triple')
            return B,p
    return None


def allocate12(masks,ratio,*,trace=None):
    x,r=inputs(6,masks,ratio)
    log=[] if trace is None else trace
    items=[z for z,v in enumerate(x) if v]
    check(len(x)==17 and len(items)==12 and max(v.bit_count() for v in x)<=4,'masks')
    rows=[cut(6,x,force=i)[0] for i in range(6)]
    if min(rows)!=4:raise OutsideDomain('use Theorem AC for larger surplus')
    result=marked(x,items,log)
    if result:
        B,p=result
        empty=[z for z,v in enumerate(x) if not v]
        for i in range(6):
            if i!=p:B[i].append(empty.pop())
    else:
        # The same prices as 2 work below 2 only for the marked constructions.
        if r<2:
            from allocate import allocate
            return allocate(6,x,r,trace=log)
        h=rows.index(4)
        out={z for z in items if not (x[z]>>h&1)}
        for u in range(6):
            for v in range(6):
                if len({u,v,h})<3 or rows[u]<5:continue
                pair=(1<<u)|(1<<v)
                if not all(x[z]&pair for z in items):continue
                if not all(any(x[z]>>i&1 for z in out) for i in [u,v]):continue
                log.append('covering pair')
                B=cheap_piles(6,x,5,r,2,{u,v},log,order=[u,v],skip=h,guard={h})
                verify(6,x,B,r)
                return B
        raise ValueError(('no covering pair',x,h))
    verify(6,x,B,r)
    return B
