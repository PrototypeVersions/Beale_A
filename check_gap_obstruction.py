"""Verify the bounds in GAP_OBSTRUCTION.md. Standard library, Python 3.9+.

python3 check_gap_obstruction.py [lean_proofs_prime_gaps_180.zip]
Optional input is the authors' pinned archive. Only JSON data are read.
Floating point is used to find candidate assignments, never to accept them.
"""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import gcd, log
import hashlib
import json
import sys
import zipfile

H = (0, 6, 14, 20, 24, 26, 30, 36, 42, 44, 50, 54, 62, 66, 72, 80,
     84, 86, 92, 96, 104, 110, 114, 120, 126, 132, 134, 140, 146, 150,
     152, 156, 162, 164, 170, 174, 176, 180, 182)
R = Q('0.279875')
A = Q('0.2482')
B = Q('0.7449')
DEN = 20000
PERIOD = 2310
PRICE_SHA256 = 'ba9a8a618e056751dd3f5ac230a28c3453933f9f00072e1dadce57b3548fec45'


def log_unit(x):
    """Lower and upper bounds on log(x), 1 <= x <= 2."""
    assert 1 <= x <= 2
    y = (x-1)/(x+1)
    n = 9
    s = 2*sum(y**j/j for j in range(1, 2*n, 2))
    return s, s + 2*y**(2*n+1)/((2*n+1)*(1-y*y))


@lru_cache(None)
def erasure_coefficient_lower(num):
    """Lower bound on (1-b)/log(1/b), b=num/DEN."""
    assert 0 < num < DEN
    t = Q(DEN, num)
    k = 0
    while t > 2:
        k += 1
        t /= 2
    hi = k*log_unit(Q(2))[1]+log_unit(t)[1]
    return (1-Q(num, DEN))/hi


def profile_bounds():
    c = Q('0.1668')
    assert c < R < 2*c
    mass_upper = 2*R-c-R*log_unit(R/c)[0]
    assert mass_upper < A
    assert A+2*R/B < Q('.9997')
    assert 2*A == Q('.4964')
    print('One-site mass <', A, 'and general coefficient < 0.9997')


def proposed_rows(n, edges):
    """Balance directed costs by increasing the potential of overloaded sites."""
    grid = [(1-j/DEN)/log(DEN/j) for j in range(1, DEN)]
    p = [0]*n
    for _ in range(600):
        totals = [0]*n
        result = []
        for i, j in edges:
            diff = (p[j]-p[i])/100000
            u = 1+bisect_left(grid, .37245+diff)
            v = 1+bisect_left(grid, .37245-diff)
            result.append((u, v))
            totals[i] += u
            totals[j] += v
        if max(totals) <= DEN-5:
            return result
        avg = sum(totals)/n
        p = [x+round(.1*(r-avg)) for x, r in zip(p, totals)]
    raise AssertionError('No assignment found')


def verify(vertices, d, periodic=False):
    # For the periodic graph take the even distances in both directions.
    # They are much smaller than half the period. Edges are counted once.
    edges = []
    for i, j in combinations(range(len(vertices)), 2):
        delta = vertices[j]-vertices[i]
        if periodic:
            delta = min(delta, PERIOD-delta)
        if delta <= d:
            edges.append((i, j))
    rows = proposed_rows(len(vertices), edges)
    assert len(rows) == len(edges)
    totals = [0]*len(vertices)
    worst = Q(2)
    for (i, j), (u, v) in zip(edges, rows):
        totals[i] += u
        totals[j] += v
        value = erasure_coefficient_lower(u)+erasure_coefficient_lower(v)
        assert value >= B
        worst = min(worst, value)
    assert max(totals) <= DEN
    print(f'D={d}, vertices={len(vertices)}, edges={len(edges)}, '
          f'max row={max(totals)}/{DEN}, min edge >= {float(worst):.9f} (display)')
    return len(edges)


def check_prices(path):
    with zipfile.ZipFile(path) as z:
        raw = z.read('lean/data/repriced_covers.json')
    assert hashlib.sha256(raw).hexdigest() == PRICE_SHA256
    data = json.loads(raw)
    unit, pairs = data['scale'], data['sector_prices']
    assert unit == 10**14 and len(pairs) == 521
    for a, b, c in pairs:
        assert all(type(v) is int for v in (a, b, c))
        assert a <= unit and b <= 0 and c == 0
    assert [i for i, (a,b,_) in enumerate(pairs) if (a,b)==(unit,0)] == list(range(170,174))
    print('All 521 single-site price bounds passed on the pinned data.')


def main():
    assert len(H) == len(set(H)) == 39 and sorted(H) == list(H)
    # Testing all moduli up to 39 is stronger than testing just primes.
    assert all(len({h % p for h in H}) < p for p in range(2,40))
    counts = Counter(j-i for i,j in combinations(H,2))
    assert sum(counts.values()) == 741 and counts[2] == 8
    assert sum(v for k,v in counts.items() if k > 180) == 1
    assert sum(v for k,v in counts.items() if k > 2) == 733
    profile_bounds()
    assert PERIOD == 2*3*5*7*11
    residues = [h for h in range(PERIOD) if gcd(h,PERIOD)==1]
    assert len(residues) == 480
    verify(residues, 28, True)
    assert verify(H, 30) == 218
    if len(sys.argv) == 2:
        check_prices(sys.argv[1])
    else:
        print('No external archive supplied. Price-table check skipped.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    main()
