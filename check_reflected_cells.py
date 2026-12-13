"""Numerical cross-checks for REFLECTED_CELLS.md. Requires SciPy."""
from math import factorial, log, pi, sin
from scipy.integrate import quad


def signed_mass(k):
    assert k >= 2 and k % 2 == 0
    value = quad(lambda u: (2*u)**k / sin(u)**2, 0, pi/2)[0]
    return (-1)**(k//2+1) * value / (pi*factorial(k))


def four_mass():
    # Ordered exponents a,b,c,d with d=1-a-b-c. Integrate c exactly.
    def outer(a):
        def inner(b):
            r = 1-a-b
            lo, hi = max(b, r-.5), r/2
            if lo >= hi:
                return 0.
            mid = min(hi, max(lo, r-.5+a))

            def primitive(c):
                return log(c/(r-c))/r

            slope = (.5-r)*(primitive(mid)-primitive(lo)) + log((r-lo)/(r-mid))
            flat = a*(primitive(hi)-primitive(mid))
            return 4*(slope+flat)/(a*b)

        return quad(inner, a, (1-a)/3, points=[.25-a/2, .25, .5-2*a],
                    epsabs=1e-8)[0]

    return -quad(outer, 0, .25, points=[1/6, .125])[0]


if __name__ == '__main__':
    masses = {k: signed_mass(k) for k in range(2, 23, 2)}
    direct = four_mass()
    assert abs(masses[2]-2*log(2)) < 1e-12
    assert abs(masses[4]-direct) < 1e-8
    assert abs(sum(masses.values())-1) < 1e-10
    print(f'Ordered four-factor integral {direct:.12f}')
    for k, v in masses.items():
        print(f'k={k:2} signed mass {v:+.12f}')
    print('Independence benchmarks in units of S X/3 (conjectural)')
    print('2 x 2', masses[2]**2)
    print('2 x 4 plus 4 x 2', 2*masses[2]*masses[4])
    print('2 and 4 combined, including 4 x 4', (masses[2]+masses[4])**2)
