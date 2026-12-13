"""Price-independent EFX constructions. Input masks have set bits for cheap chores."""
from collections import Counter, defaultdict
from itertools import permutations
from pathlib import Path

def checked(ok, reason):
    if not ok:
        raise ValueError(reason)

def table():
    for line in Path(__file__).with_name("allstairs").read_text().splitlines():
        labels, cap, pi, *piles = line.split()
        checked(len(piles)==6 and all(p.startswith('.') for p in piles), "bad packet")
        yield tuple(ord(k)-48 for k in labels), int(cap), tuple(map(int,pi)), [[ord(k)-48 for k in p[1:]] for p in piles]

def verify_order(order, packs, masks):
    n=len(order)
    checked(sorted(order)==list(range(n)) and len(packs)==n,"ordering")
    lengths=list(map(len,packs))
    checked(lengths==sorted(lengths,reverse=True) and max(lengths)-min(lengths)<=1,"sizes")
    for pos,i in enumerate(order):
        high=[sum(not(masks[e]>>i&1) for e in pile) for pile in packs]
        checked(all(high[pos]+(j<pos)<=v for j,v in enumerate(high)),"triangular inequalities")

def check_output(masks, piles):
    checked(sorted(e for p in piles for e in p)==list(range(len(masks))),"labels")
    for i,own in enumerate(piles):
        for price in (0,1):
            c=[sum(price if masks[e]>>i&1 else 1 for e in p) for p in piles]
            checked(c[i]-price<=min(c),"protection")
    return piles

def extend(order, packs, masks):
    verify_order(order,packs,masks)
    n=len(order)
    piles=[[] for i in order]
    for i,pack in zip(order,packs):
        piles[i].extend(pack)
    used={e for p in piles for e in p}
    unseen=set(range(len(masks)))-used
    cheap=[[e for e in sorted(unseen,reverse=True) if masks[e]>>i&1] for i in range(n)]
    other=sorted(unseen,reverse=True)
    def take(opts):
        while opts and opts[-1] not in unseen:
            opts.pop()
        return opts.pop() if opts else None
    q,s=divmod(len(unseen),n)
    order=list(order[n-s:])+list(order[:n-s])
    for step in range(q*n+s):
        i=order[step%n]
        e=take(cheap[i])
        if e is None:
            e=take(other)
        unseen.remove(e)
        piles[i].append(e)
    return check_output(masks,piles)

def distance(n,masks):
    checked(n>=2 and all(0<=v<1<<n for v in masks),"input")
    cheap=[{e for e,v in enumerate(masks) if v>>i&1} for i in range(n)]
    order=sorted(range(n),key=lambda i:-len(cheap[i]))
    threshold=n*(n-1)
    checked(all(len(cheap[i]-cheap[j])>=threshold for k,i in enumerate(order) for j in order[k+1:]),"directed difference too small")
    last=cheap[order[-1]]
    scarce=len(last)<n-1
    reserved=set() if scarce else set(sorted(last)[:n-1])
    used=set(reserved)
    packs=[]
    for k,i in enumerate(order[:-1]):
        available=cheap[i]-used
        if scarce:
            available-=last
        new=[]
        for j in order[k+1:]:
            e=min(available-cheap[j])
            new.append(e)
            available.remove(e)
        new.extend(sorted(available)[:n-1-len(new)])
        used.update(new)
        packs.append(new)
    packs.append(sorted(set(range(len(masks)))-used)[:n-2] if scarce else sorted(reserved))
    return extend(order,packs,masks)

def repeated(masks):
    checked(all(0<=v<64 for v in masks),"six-agent masks")
    by=defaultdict(list)
    for e,m in enumerate(masks):
        by[m].append(e)
    columns=sorted(m for m,x in by.items() if len(x)>=5)
    def separates(cols):
        return len({tuple(m>>i&1 for m in cols) for i in range(6)})==6
    checked(separates(columns),"fivefold columns do not distinguish six rows")
    for m in columns[:]:
        small=[a for a in columns if a!=m]
        if separates(small):
            columns=small
    words={p[0]:p[1:] for p in table()}
    for perm in permutations(range(6)):
        rename={sum(1<<perm[i] for i in range(6) if m>>i&1):m for m in columns}
        key=tuple(sorted(rename))
        if key in words:
            _,seq,stacks=words[key]
            order=[perm.index(i) for i in seq]
            packs=[[by[rename[m]].pop() for m in st] for st in stacks]
            return extend(order,packs,masks)
    raise ValueError("uncovered support")
