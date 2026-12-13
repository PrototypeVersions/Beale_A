"""Rational enclosures for FIXED_GAP.md, using only the standard library.

Run with 'python3 check_fixed_gap.py' (assertions enabled).
No finite calculation here establishes an asymptotic estimate.
"""
from array import array
from fractions import Fraction as Q

N = 140000  # 6, 15/2, 8 and their half and 4/7 multiples are grid points
S = 10**14
V = [Q(6), Q(15, 2), Q(8)]


def grid():
    points = {v*t for v in V for t in (1, Q(1, 2), Q(4, 7))}
    assert all((x*N).denominator == 1 for x in points)
    rows = {x: ([Q(1)], [Q(1)]) for x in points}
    lo = hi = array('q', [S])*(7*N+1)
    for j in range(2, 8):
        low, high = array('q', [0]), array('q', [0])
        l = h = 0
        for i in range((8-j)*N):
            den = (j-1)*N+i
            l += lo[i] // (den+1)
            h += (hi[i+1]+den-1) // den
            low.append(l)
            high.append(h)
        for x, (left, right) in rows.items():
            k = max(0, int((x-j)*N))
            left.append(Q(low[k], S))
            right.append(Q(high[k], S))
        lo, hi = low, high
    return rows


def certify():
    rows = grid()

    def constants(v):
        b, B = rows[v]
        y, Y = rows[v/2]
        z, Z = rows[4*v/7]
        m, M = sum(b), sum(B)
        l, u = 4*sum(y[1::2]), 4*sum(Y[::2])
        ls, us = Q(7, 2)*sum(z[1::2]), Q(7, 2)*sum(Z[::2])
        assert 1 < l < ls < m <= M < us < u
        return m, M, M-l, u-m, ls, us

    m, M, D, E, ls, us = constants(Q(8))
    b, B = rows[8]
    c, C = m-1, M-1
    lower, upper = m*m-E*E-2*us, M*M+D*E-2*ls
    assert ls > Q('4.4677') and us < Q('4.5160')
    assert lower/C**2 > Q('.9132')
    assert upper/c**2 < Q('.9227')
    assert Q('.923')*c*c-upper > Q('.003')
    # Endpoints in the two-by-two relaxation: row C has rate
    # (RR-PR)/c. Use one common enclosure for both choices.
    l_hi = 4*sum(rows[4][1][1::2])
    u_lo = 4*sum(rows[4][0][::2])
    assert l_hi < (m*m-E*E-us)/C <= (M*M+D*E-ls)/c < u_lo
    # The alternating mass can be much smaller than the integration
    # error. Enclose it without assuming a sign.
    rho_lo = sum(b[::2])-sum(B[1::2])
    rho_hi = sum(B[::2])-sum(b[1::2])
    assert rho_lo <= rho_hi < 1
    wlo = 1-((1-rho_lo)/c)**2
    whi = 1-((1-rho_hi)/C)**2
    assert Q('.91797') < wlo <= whi < Q('.91799')
    _, M1, D1, _, l1, _ = constants(V[0])
    _, M2, _, E2, l2, _ = constants(V[1])
    t = sum(rows[V[0]][0][1:3])
    a = sum(rows[V[1]][0][1:4])
    cost = M1*M2+D1*E2-l1-l2
    assert cost/(t*a) < Q('.957')
    assert Q('.958')*t*a-cost > Q('.008')
    for key, value in (
        ('lower sieve, lower endpoint', ls), ('upper sieve, upper endpoint', us),
        ('CC lower bound', lower/C**2), ('CC sufficient cutoff, upper', upper/c**2),
        ('PP at 0.923, lower', Q('.923')*c*c-upper),
        ('parity example, lower', wlo), ('parity example, upper', whi),
        ('mixed sufficient cutoff, upper', cost/(t*a)),
        ('PP at 0.958 mixed, lower', Q('.958')*t*a-cost),
    ):
        print(f'{key:<32} {float(value):.9f}')



def finite():
    """Test the finite construction with smaller cutoffs, not its limits."""
    from collections import Counter, defaultdict
    from math import prod

    x, z, W = 30000, 11, 6
    # Use {5,7} as a toy moving band entirely below the roughness cutoff.
    band = (5, 7)
    sp = list(range(x+1))
    for p in range(2, x+1):
        if sp[p] == p:
            for k in range(p*p, x+1, p):
                if sp[k] == k:
                    sp[k] = p
    omega = [0]*(x+1)
    g = [0]*(x+1)
    for k in range(2, x+1):
        omega[k] = 1+omega[k//sp[k]]
        chi = 1 if all(k % p for p in band) else -1
        assert chi == 2*sum(mu for r, mu in ((1, 1), (5, -1), (7, -1),
                                             (prod(band), 1)) if k % r == 0)-1
        g[k] = (-1)**omega[k]*chi

    groups = defaultdict(list)
    for k in range(x//3+1, 2*x//3+1):
        groups[((k-x//3-1)//137, k % W)].append(k)
    total, correction, Z = Q(0), Q(0), Q(0)
    base, changed = Counter(), Counter()
    for group in groups.values():
        weight = Q(1, len(group)*(x//3))
        total += len(group)**2*weight
        correction += weight*sum(g[k] for k in group)*sum(g[k-2] for k in group)
        local_base, local_changed = Counter(), Counter()
        subtotal = 0
        for m in group:
            for k in group:
                n = k-2
                assert (m-n-2) % W == 0
                factor = 1-g[m]*g[n]
                assert factor in (0, 2)
                subtotal += factor
                if sp[m] >= z and sp[n] >= z:
                    cell = omega[m], omega[n]
                    local_base[cell] += 1
                    local_changed[cell] += factor
        Z += weight*subtotal
        for cell, count in local_base.items():
            base[cell] += weight*count
            changed[cell] += weight*local_changed[cell]
    assert total == 1 and Z == 1-correction > 0
    assert base[1, 1] > 0 and changed[1, 1] == 0
    assert changed[2, 3] > 0 and base[2, 2] > 0
    for (i, j), mass in base.items():
        assert changed[i, j] == (1-(-1)**(i+j))*mass
    print("Finite parity model passed for", len(base), "rough factor cells")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    certify()
    finite()
