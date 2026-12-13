"""Finite tests of EXACT_SHIFT.md. Python 3.9+, standard library only.

The small example checks identities by exhaustive enumeration. The larger
example uses one reproducible set of signs. Neither proves a limiting bound.
"""
from collections import defaultdict
from itertools import product, combinations
from math import isqrt
from random import Random
import cmath


def primes_up_to(n):
    p = bytearray([1])*(n+1)
    p[:2] = b'\0\0'
    for a in range(2, isqrt(n)+1):
        if p[a]:
            p[a*a::a] = bytes((n-a*a)//a+1)
    return p


def modulus(k):
    # Largest factorial <= k. The possible duplicate 1 is harmless.
    w, r = 1, 2
    while w*r <= k:
        w *= r
        r += 1
    return w


def blocks(prime, last_k):
    # Include the possible upper partner just above the last full band.
    end = 1 << (last_k+1)
    assert len(prime) >= end+2
    groups = defaultdict(list)
    for p in range(5, end):
        if prime[p] and prime[p+2]:
            k = p.bit_length()-1
            groups[k, p % modulus(k)].append(p)
    out = []
    for starts in groups.values():
        out.extend(tuple(starts[j:j+2]) for j in range(0, len(starts), 2))
    entries = [t for block in out for p in block for t in (p, p+2)]
    assert len(set(entries)) == len(entries)
    return out


def weighted(prime, groups, signs):
    w = prime.copy()
    w[3] = 0
    for block, sign in zip(groups, signs):
        for j, p in enumerate(block):
            w[p], w[p+2] = 1+sign*(-1)**j, 1-sign*(-1)**j
    return w


def check(prime, w, end):
    diff = 0
    for t in range(5, end):
        assert w[t]*w[t-2] == 0 and w[t] <= 2*prime[t]
        diff += w[t]-prime[t]
        assert abs(diff) <= 1
    assert w[2] == 1 and w[3] == 0


def tiny():
    k = 6
    end = 1 << (k+1)
    prime = primes_up_to(end+1)
    groups = blocks(prime, k)
    var = {p+a: j for j,b in enumerate(groups) for p in b for a in (0,2)}
    samples = []
    for signs in product((-1, 1), repeat=len(groups)):
        w = weighted(prime, groups, signs)
        check(prime, w, end)
        samples.append(w)
    verified, collisions = 0, 0
    for length in range(1,5):
        for rest in combinations(range(1,15), length-1):
            h = (0,)+rest
            if any(j-i == 2 for i,j in combinations(h,2)):
                continue
            for n in range(5, end-max(h)):
                t = [n+a for a in h]
                if not all(prime[u] for u in t):
                    continue
                ids = [var[u] for u in t if u in var]
                if len(ids) != len(set(ids)):
                    collisions += 1
                    continue
                def monomial(w):
                    r = 1
                    for u in t:
                        r *= w[u]
                    return r
                assert sum(map(monomial, samples)) == len(samples)
                verified += 1
    assert collisions > 0 and verified > 0
    print('Small case:', len(samples), 'orientations,', verified,
          'independent products,', collisions, 'early shared-sign products excluded')


def large():
    k = 19
    end = 1 << (k+1)
    prime = primes_up_to(end+1)
    groups = blocks(prime, k)
    rng = Random(20261213)
    signs = [rng.choice((-1,1)) for _ in groups]
    w = weighted(prime, groups, signs)
    check(prime, w, end)
    starts = [p for block in groups for p in block]
    assert sum((w[t]-prime[t])**2 for t in range(5,end)) == sum(
        1+(p+2 < end) for p in starts)
    # A class discrepancy per endpoint type is at most one within a band.
    for j in range(2,k+1):
        for q in range(1,modulus(j)+1):
            if modulus(j) % q:
                continue
            for offset in (0,2):
                tally = [0]*q
                for p in sorted(p for p in starts if p.bit_length()==j+1):
                    t = p+offset
                    tally[t % q] += w[t]-1
                    assert abs(tally[t % q]) <= 1
    # Check finite Euler log ratios directly for every character modulo 5.
    # Restrict to whole pairs and the finite correction at 3.
    for power in range(4):
        def character(p):
            if p % 5 == 0:
                return 0
            return 1j**(power*(1,2,4,3).index(p % 5))
        for s in (.35+3j, .5+31j, 1.25+.7j):
            def logfactor(p):
                return -cmath.log(1-character(p)*p**(-s))
            grouped = -logfactor(3)+sum(
                (w[p]-1)*(logfactor(p)-logfactor(p+2)) for p in starts)
            direct = -logfactor(3)+sum(
                (w[t]-1)*logfactor(t) for p in starts for t in (p,p+2))
            assert abs(grouped-direct) < 1e-9
    print('Large case: checked through',end-1,'with',len(starts),
          'twin starts >= 5 and',len(groups),'independent sign blocks')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    tiny()
    large()
