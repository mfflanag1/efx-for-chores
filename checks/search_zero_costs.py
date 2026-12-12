"""Extension 3: two agent types, costs in {0,1,r} per type.

Weak EFX (delete any chore of positive cost to the owner) reduces to the positive
case: a chore of cost 0 for some agent can be handed to such an agent last.
Here we search for instances with NO strong EFX allocation (delete any chore,
EFX_0) to see whether positivity is essential for the strong notion.
"""
import itertools, json, sys
from fractions import Fraction as F
from brute_general import find_efx

found = []
checked = 0
for r in (F(2), F(3)):
    vals = (0, 1, r)
    cols = [(u, v) for u in vals for v in vals]
    for n in (2, 3):
        for a in range(1, n):
            b = n - a
            for m in range(1, 6 if n == 3 else 7):
                for combo in itertools.combinations_with_replacement(range(len(cols)), m):
                    kinds = sorted(set(combo))
                    tot = tuple(combo.count(k) for k in kinds)
                    cA = tuple(cols[k][0] for k in kinds)
                    cB = tuple(cols[k][1] for k in kinds)
                    checked += 1
                    if find_efx(a, b, tot, cA, cB, strong=True) is None:
                        ex = dict(a=a, b=b, counts=tot, costA=[str(c) for c in cA], costB=[str(c) for c in cB], r=str(r))
                        weak = find_efx(a, b, tot, cA, cB, strong=False)
                        ex["weak_EFX_exists"] = weak is not None
                        found.append(ex)
                        if len(found) <= 5:
                            print(json.dumps(ex), flush=True)
print(json.dumps(dict(instances=checked, no_strong_efx=len(found), first=found[:3])))
