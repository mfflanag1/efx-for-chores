"""Labelled common-pair EFX allocation, and a separated-row extension.

Items are five-bit cheap sets. Bit i (0 through 4) says agent i pays the low price.
Construct the three binary tables with replay.py before running this module.
"""
from collections import Counter
from fractions import Fraction
from functools import cache, lru_cache
from itertools import combinations, permutations
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'five_agent_2111'))
from allocate import allocate as repeated

ROWS = range(5)
PAIRS = tuple(combinations(ROWS,2))
PERMS = tuple(permutations(ROWS))
MAPPINGS = [(p, tuple(sum(1<<i for i,a in enumerate(p) if j & (1<<a)) for j in range(32))) for p in PERMS]
CUT = [tuple(t for t,(i,k) in enumerate(PAIRS) if ((j>>i)^(j>>k))&1) for j in range(32)]
MARKER = (1<<64)-1

def require(condition):
    if not condition:
        raise RuntimeError('witness or inventory check failed')

def load(name):
    return (ROOT/name).read_text().splitlines()

@cache
def terminal():
    return {w:[int(c) for c in digits] for w,f,p,q,u,v,digits in
            (line.split() for line in load('terminal.txt'))}

@cache
def left_index(level):
    return {s:i for i,s in enumerate(load(['seed','lost','lost2'][level]))}

@cache
def right_index(level,zeros):
    return {s:i for i,s in enumerate(w for w in load('remains' if level==0 else 'batches.in')
                                     if w.count('A')+zeros<=4)}

@cache
def offsets(level):
    base=0
    result={}
    for word in left_index(level):
        result[word]=base
        base+=len(right_index(level,word.count('A')))
    require(8*base==(ROOT/f'level{level}.bin').stat().st_size)
    return result

def witness(level,left,right):
    idx=offsets(level)[left]+right_index(level,left.count('A'))[right]
    with (ROOT/f'level{level}.bin').open('rb') as f:
        f.seek(8*idx)
        raw=f.read(8)
    require(len(raw)==8)
    v=int.from_bytes(raw,'little')
    if v==MARKER:return None
    return [(v>>(3*k))&7 for k in range(len(left)+len(right))]

def distances(labels,masks):
    d=[0]*10
    for e in labels:
        for t in CUT[masks[e]]:d[t]+=1
    return d

def select_seed(labels,masks,d):
    held=[];others=[]
    for e in labels:
        split=CUT[masks[e]]
        if any(d[t]==2 for t in split):held.append(e)
        else:
            for t in split:d[t]-=1
            others.append(e)
    require(len(held)<=8)
    return held,others

@lru_cache(maxsize=150000)
def match(word):
    # Return the index of each owner's item, in agent order.
    u=0
    for v in word:u|=v
    for p in PERMS:
        if all(not (u>>i&1) or word[p[i]]>>i&1 for i in ROWS):return p
    return None

def decompose(labels,masks):
    groups=[]
    while len(labels)>=5:
        # Every nine items contain a removable batch.
        sample=labels[-9:]
        for chosen in combinations(range(len(sample)),5):
            b=[sample[j] for j in chosen]
            if match(tuple(masks[e] for e in b)) is not None:
                groups.append(b)
                start=len(labels)-len(sample)
                for j in reversed(chosen):labels.pop(start+j)
                break
        else:
            require(len(labels)<=8)
            break
    return labels,groups

def normalize(core,masks,level):
    for perm,action in MAPPINGS:
        ids=sorted(core,key=lambda e:action[masks[e]])
        word=''.join(chr(65+action[masks[e]]) for e in ids)
        if word in left_index(level):return perm,action,ids,word
    raise RuntimeError('unrecognized orbit')

def assign(core,who,perm):
    z=[[] for _ in ROWS]
    require(len(core)==len(who))
    for e,i in zip(core,who):z[perm[i]].append(e)
    return z

def add_batches(z,groups,masks):
    for b in groups:
        p=match(tuple(masks[e] for e in b))
        require(p is not None)
        for i,k in enumerate(p):z[i].append(b[k])

def separate(labels,masks,d):
    core,other=select_seed(labels,masks,d)
    tail,groups=decompose(other,masks)
    for level in range(3):
        perm,action,core,left=normalize(core,masks,level)
        if level>0:
            if not groups:
                return assign(core,terminal()[left],perm),f'terminal{level}'
            if level==2 and left.startswith('B'*7):
                # In this one fixed frame choose a non-pure batch first, if any.
                at=next((k for k,b in enumerate(groups) if any(action[masks[e]]!=1 for e in b)),None)
                if at is None:
                    z=assign(core,terminal()[left],perm)
                    add_batches(z,groups,masks)
                    return z,'repeat'
                tail=groups.pop(at)
            else:tail=groups.pop()
        tail=sorted(tail,key=lambda e:action[masks[e]])
        right=''.join(chr(65+action[masks[e]]) for e in tail)
        who=witness(level,left,right)
        core=core+tail
        if who is not None:
            z=assign(core,who,perm)
            add_batches(z,groups,masks)
            return z,f'level{level}'
    raise RuntimeError('unexpected final marker')

def round_robin(masks):
    pool=[[] for j in range(32)]
    for e,j in enumerate(masks):pool[j].append(e)
    q,s=divmod(len(masks),5)
    z=[[] for _ in ROWS]
    for i in list(range(s))+list(ROWS)*q:
        j=max((k for k,w in enumerate(pool) if w),key=lambda k:k>>i&1)
        z[i].append(pool[j].pop())
    return z

def restore(z,extra,prices):
    if not extra:return z
    # Physical bundles stay in place. A matching only changes their owners.
    total=[[sum(row[e] for e in w) for w in z] for row in prices]
    least=[[min((row[e] for e in w),default=None) for w in z] for row in prices]
    for e in extra:
        for j in ROWS:
            lo=[min(least[i][j],row[e]) if z[j] else row[e] for i,row in enumerate(prices)]
            changed=[total[i][:] for i in ROWS]
            for i in ROWS:changed[i][j]+=prices[i][e]
            allowed=[{k for k in ROWS if changed[i][k]-((lo[i] if k==j else least[i][k]) or 0)
                      <=min(changed[i])} for i in ROWS]
            pi=next((p for p in PERMS if all(p[i] in allowed[i] for i in ROWS)),None)
            if pi:
                z[j].append(e);total=changed
                for i in ROWS:least[i][j]=lo[i]
                break
        else:raise RuntimeError('no insertion')
    return [z[k] for k in pi]

def solve_near(r,masks):
    # No high-support items remain in this invocation. Merging can create them.
    d=distances(range(len(masks)),masks)
    a,b=next(pair for pair,k in zip(PAIRS,d) if k<=1)
    order=[a,b]+[i for i in ROWS if i not in (a,b)]
    def encode(mask):
        return int(bool(mask&((1<<a)|(1<<b))))+sum((1<<j) for j,i in enumerate(order[2:],1) if mask>>i&1)
    temp=repeated(r,[encode(mask) for mask in masks])
    z=[temp[order.index(i)] for i in ROWS]
    diff=next((e for e,mask in enumerate(masks) if ((mask>>a)^(mask>>b))&1),None)
    if diff is None:return z,'equal'
    high=b if masks[diff]>>a&1 else a
    if diff not in z[high]:return z,'one'
    z[a],z[b]=z[b],z[a]
    return z,'swap'

def construct(masks,lower,common=None):
    masks=tuple(masks)
    if any(type(j)!=int or not 0<=j<32 for j in masks):raise ValueError('expected five-bit masks')
    lower=tuple(map(Fraction,lower))
    if len(lower)!=5 or any(x<0 or x>1 for x in lower):raise ValueError('invalid lower prices')
    prices=[[x.numerator if j>>i&1 else x.denominator for j in masks] for i,x in enumerate(lower)]
    if common is not None and common<=2:
        z=round_robin(masks);how='round_robin'
    else:
        extra=[e for e,j in enumerate(masks) if j.bit_count()>=4]
        zeros=[e for e,j in enumerate(masks) if j==0]
        t=len(zeros)%5
        labels=[e for e,j in enumerate(masks) if j and j.bit_count()<4]+zeros[:t]
        d=distances(labels,masks)
        if min(d)<2:
            if common is None:raise ValueError('personalized extension requires separated rows')
            near,branch=solve_near(common,[masks[e] for e in labels])
            z=[[labels[k] for k in w] for w in near];how='near_'+branch
        else:z,how=separate(labels,masks,d)
        for i,w in enumerate(z):w.extend(zeros[t+i::5])
        z=restore(z,extra,prices)
    require(Counter(sum(z,[]))==Counter(range(len(masks))))
    for row,w in zip(prices,z):
        minimum=min(sum(row[e] for e in b) for b in z)
        own=sum(row[e] for e in w)
        require(all(own-row[e]<=minimum for e in w))
    return z,how

def allocate(r,masks):
    """Return five lists of zero-based item indices for a rational ratio r>=1."""
    r=Fraction(r)
    if r<1:raise ValueError('r must be at least 1')
    return construct(masks,[1/r]*5,r)[0]

def personalized(lower,masks):
    """High price 1, each low price in [0,1/2], separated residual rows only."""
    lower=tuple(map(Fraction,lower))
    if len(lower)!=5 or any(not 0<=x<=Fraction(1,2) for x in lower):raise ValueError('invalid prices')
    return construct(masks,lower)[0]
