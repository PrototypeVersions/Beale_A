"""Finite diagnostics for SHIFTED_ENERGY.md. Run with Python 3.10+."""
from collections import defaultdict
from math import isqrt, log, prod
from fractions import Fraction
import argparse


def check(x, z):
    assert x >= 30 and 2 <= z and z*z < x
    hi = 2*x//3
    factors = [[] for _ in range(hi+1)]
    for p in range(2, hi+1):
        if not factors[p]:
            for n in range(p, hi+1, p):
                factors[n].append(p)
    lo = x//3+1
    rough = lambda n: factors[n][0] > z
    weights = {}
    for n in range(lo-2, hi+1):
        f = factors[n]
        if not rough(n) or len(f)%2 or prod(f) != n:
            continue
        # Encode exp(W) exactly. Pair divisors with and without f[0].
        p = f[0]
        ds = [(1, 1)]
        for q in f[1:]:
            ds += [(q*d, -s) for d, s in ds]
        w = Fraction(1)
        for d, s in ds:
            if d <= isqrt(n):
                w *= min(Fraction(n, d*d), Fraction(p*p))**s
        assert max(w, 1/w) <= p**(2**len(f))
        if len(f) == 2:
            assert w == p*p
        if len(f) == 4:
            assert w <= 1
        weights[n] = log(w.numerator)-log(w.denominator)

    local = prod((p-2)/(p-1) for p in range(3,z+1) if factors[p] == [p])
    print(f'X={x} z={z}  odd-prime local product={local:.6f}')
    for shift in (-2, 2):
        start = lo if shift < 0 else lo-2
        energy = defaultdict(float)
        sifted = defaultdict(float)
        for n in range(start, start+hi-lo+1):
            if n in weights:
                k = len(factors[n])
                energy[k] += weights[n]**2
                if rough(n+shift):
                    sifted[k] += weights[n]**2
        for k, v in sorted(energy.items()):
            if v:
                print(f'shift={shift:+d} k={k} energy={3*v/(x*log(x)):.6f}'
                      f' survival={sifted[k]/v:.6f}')
    cells = defaultdict(float)
    for m in range(lo, hi+1):
        if m in weights and m-2 in weights:
            cells[len(factors[m]), len(factors[m-2])] += weights[m]*weights[m-2]
    for ij, v in sorted(cells.items()):
        print(f'{ij} signed contribution in X/3 units={3*v/x:.6f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--x', type=int, default=1000000)
    parser.add_argument('--z', type=int, default=5)
    args = parser.parse_args()
    check(args.x, args.z)
