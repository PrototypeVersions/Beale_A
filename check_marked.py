"""Exact local and finite checks for MARKED.md, standard library only."""
from fractions import Fraction as Q
from math import isqrt, prod, gcd
from collections import Counter


def local():
    p, r = 5, 7
    for ell in [2, 3, 5, 7, 11, 13]:
        # n=p*q=2+r*s as q varies by r.
        q0 = 2*pow(p, -1, r) % r
        qs = [q0+r*j for j in range(ell)]
        forbidden = sum(q*((p*q-2)//r) % ell == 0 for q in qs)
        assert forbidden == (1 if ell in (2,p,r) else 2)
        allowed = [q for q in qs if gcd(q, ell)==1]
        hits = sum((p*q-2)//r % ell == 0 for q in allowed)
        density = Q(hits, len(allowed))
        assert density == (0 if ell in (2,p) else Q(1,ell if ell==r else ell-1))
    print('Local counts passed')


def check(N=300000):
    fs = [[] for _ in range(N+1)]
    for p in range(2,N+1):
        if not fs[p]:
            for n in range(p,N+1,p):
                fs[n].append(p)
    # Toy marks and cutoff chosen for finite coverage, not asymptotic tests.
    marks, cutoff = {3,5,7}, 7
    def classify(n):
        if fs[n][0] not in marks or prod(fs[n]) != n:
            return None
        p, *rest = fs[n]
        if not rest or rest[0] <= cutoff:
            return None
        m = n//p
        divisors = [(1,1)]
        for t in rest:
            divisors += [(d*t,-s) for d,s in divisors]
        w = prod(Q(m, d*d)**s for d,s in divisors if d <= isqrt(m))
        if len(rest)==1:
            assert w == m
            return 'prime', p, m
        if len(rest)%2:
            assert w == 1
            return None
        if len(rest)==2:
            assert w == rest[0]**2
        return 'even', p, m
    counts = Counter()
    for n in range(5,N+1,2):
        a,b = classify(n),classify(n-2)
        if a and b:
            assert a[1]*a[2]-b[1]*b[2] == 2 and a[1]!=b[1]
            counts[a[0],b[0]] += 1
    assert len(counts)==4
    print('Toy support counts', sorted(counts.items()))
    for j in range(5,50):
        theta=Q(1,j*j)
        h=Q(1,j)
        assert 1-h+theta+h/4 < 1
        assert (1-h)/2+theta/2+h/4 < (1-theta/2)/2
    print('Exponent inequalities passed')


if __name__ == '__main__':
    local()
    check()
