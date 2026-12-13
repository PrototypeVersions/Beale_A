"""Run with Python 3.9+ and assertions enabled. Finite algebra only."""
from collections import Counter
from fractions import Fraction
from math import gcd, isclose, lcm, log, prod
from itertools import combinations
from functools import lru_cache

N = 3600
div = [[] for _ in range(N + 1)]
mu = [1] * (N + 1)
lpf = [N + 1] * (N + 1)
for d in range(1, N+1):
    for b in range(d, N+1, d):
        div[b].append(d)
    if d >= 2 and lpf[d] > N:
        for b in range(d, N+1, d):
            mu[b] *= -1
            lpf[b] = min(lpf[b], d)
        for b in range(d*d, N+1, d*d):
            mu[b] = 0


def lam(b):
    p = lpf[b]
    while b % p == 0:
        b //= p
    return log(p) if b == 1 else 0.


def close(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=1e-8), (x, y)


def smooth(z):
    primes = [p for p in range(2,z+1) if lpf[p] == p]
    return [(prod(p), (-1)**j) for j in range(len(primes)+1)
            for p in combinations(primes,j)]


def local(z, h):
    sm = smooth(z)
    density = sum(Fraction(x*y, lcm(e,f)) for e,x in sm for f,y in sm
                  if h % gcd(e,f) == 0)
    q = max(d for d, _ in sm)
    count = sum(gcd(m*(m-h),q)==1 for m in range(q))
    assert density == Fraction(count,q)
    assert density == prod(1-Fraction(1+(h%p!=0),p) for p in range(2,z+1)
                           if lpf[p] == p)


def crt_checks():
    counts = Counter()
    for h in (2,30,84,210):
        for e,_ in smooth(5):
            for f,_ in smooth(5):
                for d in (7,11,13,77):
                    for r in (7,11,13,91):
                        if gcd(d*r,h) != 1:
                            continue
                        g = gcd(e,f)
                        q = lcm(d*e, r*f)
                        # Enumerate the multiples of de in a full period.
                        actual = [m for m in range(0,q,d*e) if (m-h)%(r*f)==0]
                        if h%g or gcd(d,r)>1:
                            assert not actual
                            counts['incompatible'] += 1
                        else:
                            u,v = d*e//g, r*f//g
                            j = (h//g)*pow(u,-1,v) % v
                            assert actual == [g*u*j] and q == g*u*v
                            counts['compatible'] += 1
    return counts


def check(x, twin, z, D, cutoff):
    # Test the exact identity before estimating any term. Restrict to
    # coprime m,h on both sides here. Include proper prime powers.
    h = 2 if twin else x
    local(z, h)
    counts = Counter()

    @lru_cache(None)
    def pieces(b):
        if lpf[b] <= z:
            return 0., 0., []
        F = lam(b)
        G = sum(mu[d]*log(b//d) for d in div[b] if d<=D)
        H = [(d, b//d, mu[d]*log(b//d)) for d in div[b]
             if d>D and mu[d] and d<b]
        close(F, G + sum(t for d,k,t in H))
        return F, G, H

    T = U = 0.
    for m in range(x//3+1, 2*x//3+1):
        if gcd(m,h)!=1:
            continue
        n = m-2 if twin else x-m
        F,G,H = pieces(m)
        ff,gg,hh = pieces(n)
        low = high = 0.
        for d,k,w in H:
            for r,a,s in hh:
                assert gcd(k,a)==1 and gcd(a*k,h)==1
                if d*r<=cutoff:
                    low += w*s
                    counts['near'] += 1
                else:
                    high += w*s
                    U += abs(w*s)
                    counts['far'] += 1
                    assert k*a*cutoff < m*n
        close(F*ff, G*ff + F*gg - G*gg + low + high)
        T += high
        counts['m'] += 1

    # Rebuild just the large-product part independently, looping over
    # coefficients instead of arguments. Invert k modulo a.
    tt = uu = 0.
    pairs = 0
    for k in range(z+1, x//D+1):
        if lpf[k]<=z or gcd(k,h)!=1:
            continue
        for a in range(z+1, min(x//D, x*x//cutoff//k)+1):
            if lpf[a]<=z or gcd(a,k*h)!=1:
                continue
            d0 = h*pow(k,-1,a) % a
            start = max(D+1, x//(3*k)+1)
            for d in range(start+(d0-start)%a, 2*x//(3*k)+1, a):
                m = k*d
                n = m-2 if twin else x-m
                assert n%a==0
                r = n//a
                if (r<=D or d*r<=cutoff or min(lpf[d],lpf[r])<=z
                        or gcd(m,h)!=1 or mu[d]*mu[r]==0):
                    continue
                tt += mu[d]*mu[r]*log(k)*log(a)
                uu += log(k)*log(a)
                pairs += 1
    close(T, tt)
    close(U, uu)
    assert pairs == counts['far']
    return counts


if __name__ == '__main__':
    print('CRT',crt_checks())
    for twin in (True, False):
        total = Counter()
        for x in (602, 1200, 2014, 3598, 3600):
            for z in (2,3,5,7):
                for D,cut in ((5,x),(12,2*x),(17,3*x)):
                    total.update(check(x,twin,z,D,cut))
        assert total['near'] and total['far']
        print('Twins' if twin else 'Goldbach',total)
