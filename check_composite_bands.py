"""Directed integer bounds for COMPOSITE_BANDS.md. Python >= 3.9, no packages.

The grid proof encloses the constants. The separate finite enumeration
checks bookkeeping and has no bearing on asymptotic errors.
"""
from array import array
from fractions import Fraction as Q
from collections import Counter


def grid():
    # Entry i on row j encloses b_j(j+i/N), multiplied by S.
    N, S = 100000, 10**13
    lo = hi = array("q", [S]) * (7*N+1)
    # At u=32/5 also record mass of the two- and three-factor classes.
    u0 = 32*N//5
    t_hi = Q(0)
    tail_hi = Q(0)
    left, right = [Q(1)], [Q(1)]
    for j in range(2, 8):
        low, high = array("q", [0]), array("q", [0])
        l = h = 0
        for i in range((8-j)*N):
            den = (j-1)*N+i
            # Integral on one cell, using upper and lower endpoint
            # bounds for numerator and denominator independently.
            l += lo[i] // (den+1)
            h += (hi[i+1]+den-1) // den
            low.append(l)
            high.append(h)
        left.append(Q(l, S))
        if j in (2,3):
            t_hi += Q(high[u0-j*N], S)
        if 4 <= j <= 6:
            tail_hi += Q(high[u0-j*N], S)
        if j == 2:
            l0 = 4*Q(low[u0//2-2*N], S)
        if j == 3:
            f0 = 4*(1+Q(high[u0//2-3*N], S))
        right.append(Q(h, S))
        if j == 2:
            lower = 4*Q(low[2*N], S)  # 4*b_2(4)
        if j == 3:
            upper = 4*(1+Q(high[N], S))  # 4*(1+b_3(4))
        lo, hi = low, high

    m, M = sum(left), sum(right)
    a, A = sum(left[1:4]), sum(right[1:4])
    tail = sum(right[4:])
    d, e = M-lower, upper-m
    assert 1 < lower < m <= M < upper
    # True RR lies between m^2-e^2 and M^2+d*e up to o(1).
    bottom = m*m - e*e - 2*upper
    cost = M*M + d*e - 2*lower
    actual_low = bottom / (M-1)**2
    short_low = (bottom - 2*upper*tail) / A**2

    assert m > Q("4.49165") and M < Q("4.49170")
    assert lower > Q("4.39443") and upper < Q("4.58890")
    assert actual_low > Q(".901")
    assert short_low > Q(".894")
    assert cost / (m-1)**2 < Q(".9348")
    assert cost / a**2 < Q(".9496")
    assert upper / (m-1) < Q("1.315")
    assert lower / (M-1) > Q("1.2585")
    tests = {
        "P paired with 2 or 3 factors at 1.08": l0 - f0*tail_hi - Q("1.08")*t_hi,
        "PC at 1.25": lower - Q("1.25")*(M-1),
        "CC at 0.935": Q(".935")*(m-1)**2 - cost,
        "AA at 0.95": Q(".95")*a*a - cost,
    }
    assert tests["P paired with 2 or 3 factors at 1.08"] > Q(".019")
    assert tests["PC at 1.25"] > Q(".029")
    assert tests["CC at 0.935"] > Q(".003")
    assert tests["AA at 0.95"] > Q(".005")
    # All assertions above use exact rationals. Rounded output is for display.
    for k, v in {"M lower":m, "M upper":M, "A lower":a, "A upper":A,
                 "tail upper":tail, "sieve lower":lower, "sieve upper":upper,
                 "PC upper / model":upper/(m-1), "PC cut / model":lower/(M-1),
                 "CC lower / model":actual_low, "CC cut / model":cost/(m-1)**2,
                 "AA lower / model": short_low, "AA cut / model":cost/a**2,
                 **tests}.items():
        print(f"{k:24} {float(v):.9f}")


def finite():
    # Choose z = X^(1/8) with the exact comparison p^8 >= X.
    N = 65536
    sp = list(range(N+1))
    for p in range(2, N+1):
        if sp[p] == p:
            for m in range(p*p, N+1, p):
                if sp[m] == m:
                    sp[m] = p

    def factors(m):
        while m > 1:
            yield sp[m]
            m //= sp[m]

    counts = Counter()
    for X in (13004, 22018, 40000, N):
        small = [p for p in range(2, 6) if p**8 < X and sp[p] == p]
        # Bonferroni weights only for this pointwise algebra check.
        def props(t):
            fac = list(factors(t))
            assert t**8 > X**7
            p = int(len(fac) == 1)
            r = int(min(fac)**8 >= X)
            c = int(all(X <= q**8 <= X**7 for q in fac))
            assert c == r-p
            a = int(c and len(fac) <= 4)
            v = sum(t % q == 0 for q in small)
            l = 1-v
            u = 1-v+v*(v-1)//2
            assert l <= r <= u
            return p, r, c, a, l, u
        for name in ("twins", "Goldbach"):
            for m in range(X//3+1,2*X//3+1):
                n = m-2 if name == "twins" else X-m
                p,r,c,a,l,u = props(m)
                P,R,C,A,L,U = props(n)
                assert p*P == c*C + p*R + r*P - r*R
                assert p*P == p*R-p*C
                assert u*R+r*U-u*U <= r*R <= r*U+l*R-l*U
                assert a*A <= c*C <= a*A+(c-a)*R+r*(C-A)
                counts[name] += 1
    print("Pointwise algebra checks",dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    grid()
    finite()
