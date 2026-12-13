"""Finite checks for TWIN_LONG.md. Run with Python 3.8+.

Artificial cutoffs exercise every branch. Test only the finite algebra and
local densities, never the asymptotic inequalities.
"""
from collections import Counter
from math import gcd, isqrt, log, isclose
from fractions import Fraction

N = 12000
mu = [1] * (N + 1)
divs = [[] for _ in range(N + 1)]
lpf = [N + 1] * (N + 1)
for i in range(1, N + 1):
    for j in range(i, N + 1, i):
        divs[j].append(i)
    if i > 1 and lpf[i] > N:
        for j in range(i, N + 1, i):
            mu[j] *= -1
            lpf[j] = min(lpf[j], i)
        for j in range(i*i, N + 1, i*i):
            mu[j] = 0


def lam(n):
    p = lpf[n]
    while n % p == 0:
        n //= p
    return log(p) if n == 1 else 0.


def check(X, z, Y, lo, hi, smooth, ceiling, limit, cutoff):
    count = Counter()
    for m in range(X//3+1, 2*X//3+1):
        n = m-2
        if lpf[m] <= z or lpf[n] <= Y:
            continue
        total = Counter()
        for d in divs[m]:
            k = m//d
            if not mu[d] or k == 1:
                continue
            u = 1
            for p in divs[d]:
                if p == lpf[p] and p <= smooth:
                    u *= p
            exc = lo < d <= hi and u <= ceiling
            w = mu[d]*log(k)
            if d <= hi and not exc:
                total['G'] += w*lam(n)
                count['G'] += 1
                continue
            for a in divs[n]:
                r = n//a
                if a > r:
                    break
                assert gcd(k, a) == 1
                d0 = (2*pow(k, -1, a)) % a if a > 1 else 0
                r0 = (k*d0-2)//a
                t = (d-d0)//a
                assert (d, r) == (d0 + a*t, r0 + k*t)
                if a == r:
                    count['square'] += 1
                for single, weight in [(True, mu[a]*log(r)),
                                       (False, (a < r)*mu[r]*log(a))]:
                    if k*a > limit:
                        assert exc and a > cutoff
                        key = 'short'
                    elif single:
                        key = 'small' if a <= cutoff else 'single'
                    else:
                        key = 'double'
                    total[key] += w*weight
                    if weight:
                        count[key] += 1
        assert isclose(sum(total.values()), lam(m)*lam(n), abs_tol=1e-9)
        count['tested'] += 1
    return count


def local():
    # a,r uniform modulo d*h given d | ar+2. Check simultaneous
    # exclusions at odd primes for k=(ar+2)/d and a*r.
    cases = 0
    for d in (5, 7, 11, 25, 35):
        for h in (3, 5, 7, 15, 21, 35, 105):
            primes = [p for p in divs[h] if p == lpf[p]]
            want = Fraction(1)
            for p in primes:
                want *= 1 if d % p == 0 else 1-Fraction(2*p-1+(p-1 if p<=3 else 0),p*p)
            good = all_pairs = 0
            for a in range(d*h):
                if gcd(a,d) > 1:
                    continue
                for r in range((-2*pow(a,-1,d)) % d, d*h, d):
                    k = (a*r+2)//d
                    all_pairs += 1
                    good += gcd(a*r,h)==1 and gcd(k,gcd(h,3))==1
            assert Fraction(good, all_pairs) == want
            cases += 1
    return cases


if __name__ == '__main__':
    counts = Counter()
    for x in (1200, 3600, 7200, N):
        for z, y in ((2,3),(3,5),(3,7)):
            root = isqrt(x)
            counts.update(check(x,z,y,root//2,root,13,5,
                                3*x//5,root//4))
    print(counts)
    assert all(counts[key] for key in ('G','square','short','small','double','single'))
    print('Local checks passed:', local())
