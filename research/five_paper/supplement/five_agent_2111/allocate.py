"""Construct labelled EFX for A,A,B,C,D on a common positive pair.

allocate('9/4', [1, 5, 9, 10, 15, 3]) returns five lists of zero-based labels.
Bits 1,2,4,8 are cheap for A,B,C,D. Use exact ratios (int, Fraction or string).
"""
from collections import defaultdict, Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
from pathlib import Path

ROOT=Path(__file__).resolve().parent
TAGS=(1,1,2,4,8)
M=(0,1,2,3,4,5,6,8,9,10,12,14)
ORDERS=tuple(permutations(range(5)))
def require(ok):
    if not ok:raise RuntimeError('certificate or allocation verification failed')

@cache
def index(direct):
    data=defaultdict(list)
    alphabet=M if direct else range(7)
    name='direct.txt' if direct else 'projected.txt'
    for line in (ROOT/name).read_text().splitlines():
        words=line.split()
        f,a,b,c,d=map(int,words[:5])
        s=''.join(words[5:])
        v=tuple(s.count(format(j,'x')) for j in alphabet)
        data[tuple(z%5 for z in v)].append((v,f,a,b,c,d,words[5:]))
    return data

def find(r,masks,labels,order,direct):
    alphabet=M if direct else range(7)
    # Canonical singleton bits correspond to 'order' in the input labels.
    action=[(j&1)+sum((1<<t) for t,k in enumerate(order,1) if k&j and (direct or t<3))
            for j in range(16)]
    by=[[] for _ in range(16)]
    for e in labels:by[action[masks[e]]].append(e)
    y=tuple(len(by[j]) for j in alphabet)
    residue=tuple(z%5 for z in y)
    if not direct and sum(residue)<5 and y[1:]==residue[1:]:
        ws=['']*5
        for i,j in enumerate(k for k,z in enumerate(residue) for _ in range(z)):
            ws[i]=str(j)
        how='tiny'
    else:
        for v,f,a,b,c,d,ws in index(direct).get(residue,()):
            if a*r.denominator>b*r.numerator or c*r.denominator<d*r.numerator:continue
            if all(z<=t and (z==t or j&~f==0) for j,z,t in zip(alphabet,v,y)):
                how=('direct' if direct else 'projection')+('_lift' if y!=v else '')
                break
        else:return None
    piles=[[by[int(c,16)].pop() for c in w] for w in ws]
    for items in by:
        require(len(items)%5==0)
        for i,w in enumerate(piles):w.extend(items[i::5])
    if direct:
        return piles[:2]+[piles[2+order.index(t)] for t in (2,4,8)],how
    # All labels assigned before asking the omitted agent which pile is cheapest.
    omitted=TAGS.index(order[2])
    a=views(r,masks,piles)
    chosen=min(range(5),key=a[omitted][0].__getitem__)
    for perm in ORDERS:
        if perm[omitted]==chosen and all(a[i][1][k]<=min(a[i][0]) for i,k in enumerate(perm)):
            return [piles[k] for k in perm],how
    raise RuntimeError('matching failed')

def views(r,masks,piles):
    result=[]
    for t in TAGS:
        totals=[];trims=[]
        for w in piles:
            costs=[r.denominator if masks[e]&t else r.numerator for e in w]
            totals.append(sum(costs));trims.append(totals[-1]-min(costs,default=0))
        result.append((totals,trims))
    return result

def insert(r,masks,piles,extras):
    # Piles have fixed physical indices. Only the owner permutation changes.
    a=views(r,masks,piles)
    for e in extras:
        for k in range(5):
            saved=[(cost[k],trim[k]) for cost,trim in a]
            for i,t in enumerate(TAGS):
                c=r.denominator if masks[e]&t else r.numerator
                a[i][1][k]=max(a[i][0][k],a[i][1][k]+c if piles[k] else 0)
                a[i][0][k]+=c
            allowed=[[z<=min(cost) for z in trim] for cost,trim in a]
            pi=next((p for p in ORDERS if all(allowed[i][j] for i,j in enumerate(p))),None)
            if pi is not None:
                piles[k].append(e)
                break
            for (cost,trim),(v,w) in zip(a,saved):
                cost[k],trim[k]=v,w
        else:raise RuntimeError('insertion failed')
    return [piles[k] for k in pi] if extras else piles

def construct(r,masks):
    r=Fraction(r);masks=tuple(masks)
    if r<1 or any(type(j)!=int or not 0<=j<16 for j in masks):
        raise ValueError('Use a ratio >=1 and masks from 0 through 15')
    if r<=2:
        by=[[] for _ in range(16)]
        for e,j in enumerate(masks):by[j].append(e)
        piles=[[] for _ in TAGS]
        q,s=divmod(len(masks),5)
        for i in list(range(s))+list(range(5))*q:
            j=max((j for j,w in enumerate(by) if w),key=lambda j:bool(j&TAGS[i]))
            piles[i].append(by[j].pop())
        how='round_robin'
    else:
        labels=[e for e,j in enumerate(masks) if j in M]
        extras=[e for e,j in enumerate(masks) if j not in M]
        for direct in (False,True):
            for pi in permutations((2,4,8)):
                result=find(r,masks,labels,pi,direct)
                if result:break
            if result:break
        else:raise RuntimeError('no certificate')
        piles,how=result
        piles=insert(r,masks,piles,extras)
    require(Counter(sum(piles,[]))==Counter(range(len(masks))))
    for t,pile in zip(TAGS,piles):
        price=lambda e:r.denominator if masks[e]&t else r.numerator
        least=min(sum(map(price,w)) for w in piles)
        own=sum(map(price,pile))
        require(all(own-price(e)<=least for e in pile))
    return piles,how

def allocate(r,masks):
    return construct(r,masks)[0]
