"""Use achievable count vectors to test the matching and direct deletion tests."""
from itertools import combinations, combinations_with_replacement
from random import Random
from flow import matching, allocate

def feasible(n, items, p):
    # Mixed-radix reachable count vectors, discarding items only off P.
    pbits = sum(1<<i for i in p)
    radix = [4 if i in p else 3 for i in range(n)]
    stride = [1]
    for r in radix:
        stride.append(stride[-1]*r)
    reach = {0}
    for mask in items:
        keep = set() if mask & pbits else reach.copy()
        for i in range(n):
            if (mask>>i)&1:
                keep.update(a+stride[i] for a in reach if a//stride[i]%radix[i]<radix[i]-1)
        reach = keep
    return any(all(a//stride[i]%radix[i] >= (3 if i in p else 1) for i in range(n)) for a in reach)

def require(b):
    if not b: raise ArithmeticError('incorrect result')

def check(prices,masks,expect=None):
    out = allocate(prices,masks)
    if expect is not None:require((out is not None)==expect)
    if out is None:return 0
    require(sorted(j for p in out for j in p)==list(range(len(masks))))
    for i,(low,high) in enumerate(prices):
        costs=[low if x & (1<<i) else high for x in masks]
        v=[sum(costs[j] for j in p) for p in out]
        for item in out[i]:require(v[i]-costs[item]<=min(v))
    return 1

total=passed=tests=0
for n in (1,2,3):
    for s in range(1,n+1):
        for case in combinations_with_replacement(range(1<<n),2*n+s):
            found=False
            for p in combinations(range(n),s):
                expected=feasible(n,case,p)
                require(expected==(matching(n,case,p) is not None))
                found|=expected
                tests+=1
            total+=1
            passed+=check([(0,1),(1,2),(2,9)][:n],case,found)
print('Small inventories',total,'specified subsets',tests,'admitted',passed)
r=Random(62851)
for s in range(1,7):
    passed=0
    for k in range(500):
        case=[r.randrange(64) for _ in range(12+s)]
        prices=[(0,0),(1,2),(3,8),(0,1),(2,7),(1,99)]
        r.shuffle(prices)
        passed+=check(prices,case)
    print('Six agents',12+s,'items, admitted',passed,'of 500')
print('PASS')
