"""Cross-validate efx_decider (rectangle method) against brute_general (direct enumeration)."""
from fractions import Fraction as F
from random import Random
import json, itertools
from efx_decider import rectangles, inside
from brute_general import find_efx

rng = Random(20261209)
checked = agree_yes = agree_no = 0
for n in range(2, 5):
    for a in range(1, n):
        b = n - a
        for m in range(1, 2 * n + 3):
            for tot in itertools.product(range(m + 1), repeat=4):
                if sum(tot) != m or rng.random() > 0.25:
                    continue
                rects = [(IA, IB) for _, _, IA, IB in rectangles(a, b, tot)]
                pts = [(F(1), F(1)), (F(2), F(2)), (F(3), F(5, 2))]
                ends = sorted({e for IA, IB in rects for e in IA + IB if e is not None})
                for e in ends[:6]:
                    pts.append((e, F(rng.randint(10, 60), 10)))
                    pts.append((F(rng.randint(10, 60), 10), e))
                for _ in range(3):
                    pts.append((F(rng.randint(10, 90), rng.randint(1, 9)) + 1, F(rng.randint(10, 90), rng.randint(1, 9)) + 1))
                for rA, rB in pts:
                    if rA < 1 or rB < 1:
                        continue
                    dec = any(inside(IA, rA) and inside(IB, rB) for IA, IB in rects)
                    bru = find_efx(a, b, tot, (rA, 1, rA, 1), (rB, rB, 1, 1)) is not None
                    if dec != bru:
                        raise SystemExit(("MISMATCH", a, b, tot, str(rA), str(rB), dec, bru))
                    checked += 1
                    agree_yes += dec
                    agree_no += (not dec)
print(json.dumps(dict(points=checked, both_efx=agree_yes, both_no_efx=agree_no,
                      result="decider agrees with direct enumeration at every point")))
