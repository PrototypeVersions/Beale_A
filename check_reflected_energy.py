"""Numerical checks for REFLECTED_ENERGY.md. Requires SciPy."""
from math import atanh, exp, expm1, factorial, log, pi
from scipy.integrate import quad


def energy(k):
    def integrand(y):
        return (8/pi**2 * exp(-y) * atanh(exp(-y/2))
                / expm1(-y)**2 * y**k/factorial(k))
    return quad(integrand, 0, 200, epsabs=1e-13, epsrel=1e-12)[0]


def four_square():
    # Ordered exponents a,b,c,d. Integrate min(a,c+r0)^2/(c*d)
    # where r0 = 1/2-(c+d) and d = 1-a-b-c.
    def outer(a):
        def inner(b):
            r = 1-a-b
            lo, hi = max(b, r-.5), r/2
            if lo >= hi:
                return 0.
            mid = min(hi, max(lo, r-.5+a))
            slope = (-(mid-lo) + (.5-r)**2/r*log(mid/lo)
                     + .25/r*log((r-lo)/(r-mid)))
            flat = a*a/r*log(hi*(r-mid)/(mid*(r-hi)))
            return 16*(slope+flat)/(a*b)

        return quad(inner, a, (1-a)/3, points=[.25-a/2, .25, .5-2*a],
                    epsabs=1e-9)[0]

    return quad(outer, 0, .25, points=[1/6, .125])[0]


if __name__ == '__main__':
    values = {k: energy(k) for k in range(2, 82, 2)}
    direct = four_square()
    print(f'Ordered four-factor energy {direct:.12f}')
    for k, v in values.items():
        if k <= 16:
            print(f'k={k:2} energy={v:.12f}')
    total = sum(values.values())
    marked = sum(k*v for k, v in values.items())
    print(f'Total={total:.12f} marked={marked:.12f}')
    assert abs(values[2]-(4*log(2)-2)) < 1e-10
    assert abs(values[4]-direct) < 1e-8
    assert abs(total-1) < 1e-10
    assert abs(marked-4*log(2)) < 1e-9
    assert abs(values[40]/((8/pi**2)*(2/3)**41)-1) < 1e-7
    assert 5*log(1.5) > 2
