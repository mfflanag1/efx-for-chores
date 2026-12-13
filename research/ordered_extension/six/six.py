"""Construct the six protected bundles. Python 3.10+, standard library."""
from collections import defaultdict
from itertools import permutations
from functools import cache
from pathlib import Path

from importlib.util import module_from_spec, spec_from_file_location
_path=Path(__file__).resolve().parents[1]/"construct.py"
_spec=spec_from_file_location("reserve_construct",_path)
reserve_tools=module_from_spec(_spec)
_spec.loader.exec_module(reserve_tools)

def require(condition, reason):
    if not condition: raise ValueError(reason)

def table():
    with Path(__file__).with_name("assignments.txt").open() as f:
        for line in f:
            k,*nums=map(int,line.split())
            yield k,tuple(nums[:6]),nums[6:],[next(f).split() for _ in range(64)]

@cache
def index():
    return {(k,r):(p,w) for k,r,p,w in table()}

def profile(cols):
    return [sum((m>>i&1)<<j for j,m in enumerate(cols)) for i in range(6)]

def admissible(cols):
    a=profile(cols)
    return len(set(a))>=3 and min(a)>0 and max(a)<(1<<len(cols))-1

def choose(columns):
    c=sorted(set(columns))
    require(all(isinstance(m,int) and 0<=m<64 for m in c),"mask")
    require(admissible(c),"need six mixed rows and at least three distinct restricted profiles")
    for m in c[:]:
        smaller=[x for x in c if x!=m]
        if admissible(smaller):c=smaller
    for perm in permutations(c):
        rows=profile(perm)
        order=sorted(range(6),key=lambda i:rows[i])
        key=(len(c),tuple(rows[i] for i in order))
        if key in index():
            p,w=index()[key]
            return perm,order,p,w
    raise ValueError("certificate gap")

def allocate(masks,selected=None):
    """Use given abundant columns or automatically consider all masks of stock >=17."""
    by=defaultdict(list)
    for i,m in enumerate(masks):
        require(isinstance(m,int) and 0<=m<64,"invalid item mask")
        by[m].append(i)
    cols,order,stock,corrections=choose([m for m,t in by.items() if len(t)>=17] if selected is None else selected)
    reserve=[]
    for m,n in zip(cols,stock):
        require(len(by[m])>=n,"insufficient reserve")
        reserve.append([by[m].pop() for _ in range(n)])
    piles,s=reserve_tools.subsidy(masks,[e for labels in by.values() for e in labels],range(6))
    renumbered=sum(s[i]<<j for j,i in enumerate(order))
    for i,w in zip(order,corrections[renumbered]):
        piles[i].extend(reserve[int(b)].pop() for b in w)
    return reserve_tools.verify(masks,[piles[i] for i in range(6)],True)
