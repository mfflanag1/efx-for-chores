"""Construct the conditional EFX allocation of HOLD.md. Python 3.10+, no dependencies.

A mask is a bit set. Entries of the result are tuples of zero-based item positions.
Absence of a certificate gives no conclusion about ordinary EFX existence.
"""
from fractions import Fraction
from itertools import combinations

def matching(n, masks, principals):
    """Equivalent square matching. Unassigned items fill optional second slots."""
    p = sum(1 << i for i in principals)
    slots = [(i,k) for i in range(n) for k in range(3 if (p>>i)&1 else 2)]
    if len(slots) != len(masks):
        raise ValueError("wrong number of principal agents")
    adjacency = [[j for j,x in enumerate(masks)
                  if (x>>i)&1 or (k==1 and not ((p>>i)&1) and not x&p)] for i,k in slots]
    owner = [-1] * len(masks)
    def augment(slot, visited):
        for item in adjacency[slot]:
            if item in visited:
                continue
            visited.add(item)
            if owner[item]<0 or augment(owner[item],visited):
                owner[item]=slot
                return True
        return False
    for slot in sorted(range(len(slots)),key=lambda k:len(adjacency[k])):
        if not augment(slot,set()):
            return None
    a = [[None]*(3 if (p>>i)&1 else 2) for i in range(n)]
    for j,k in enumerate(owner):
        i,b = slots[k]
        a[i][b] = j
    return a

def allocate(prices, masks):
    prices = [(Fraction(x),Fraction(y)) for x,y in prices]
    n = len(prices)
    s = len(masks)-2*n
    if not 1<=s<=n or any(x<0 or y<2*x for x,y in prices):
        raise ValueError("requires 2n<m<=3n and high>=2*low>=0")
    if any(not isinstance(x,int) or not 0<=x<1<<n for x in masks):
        raise ValueError("bad item mask")
    def cost(i,j):
        return prices[i][0 if masks[j]>>i&1 else 1]
    for principals in combinations(range(n),s):
        a = matching(n,masks,principals)
        if a is None:
            continue
        held = [row[0] for row in a]
        piles = [row[1:] for row in a]
        unassigned = []
        for i in range(n):
            if i not in principals:
                if masks[a[i][1]]>>i&1:
                    piles[i].append(held[i])
                else:
                    unassigned.append(i)
        for i in unassigned+list(principals):
            if len(piles[i])==1:
                t = min(range(n),key=lambda j:sum(cost(i,g) for g in piles[j]))
                piles[i],piles[t] = piles[t],piles[i]
            piles[i].append(held[i])
        if sorted(g for pile in piles for g in pile)!=list(range(len(masks))):
            raise ArithmeticError("incomplete allocation")
        for i,own in enumerate(piles):
            minimum = min(sum(cost(i,g) for g in pile) for pile in piles)
            if any(sum(cost(i,g) for g in own if g!=deleted)>minimum for deleted in own):
                raise ArithmeticError("deletion inequality failed")
        return tuple(map(tuple,piles))
    return None
