"""Finite checks for INWARD.md. Uses only the standard library."""
from fractions import Fraction as Q
from math import prod, log, pi, sin, cos
from itertools import combinations_with_replacement


def profile(xs, h):
    # Average (v-t)_+ for h <= t <= 2h.
    def ramp(v):
        if not h:
            return max(v, 0)
        return (max(v-h, 0)**2-max(v-2*h, 0)**2)/(2*h)
    terms = [(sum(xs), 1)]
    for x in xs:
        terms += [(v-2*x, -sign) for v, sign in terms]
    return sum(sign*ramp(v) for v, sign in terms)


def fourier(xs, h, modes=8000):
    # |v| on [-2,2], averaged after translation. Linear terms cancel.
    total = 0.
    k = len(xs)
    for m in range(1, 2*modes, 2):
        u = pi*m/2
        phase = (sin(u*float(h)/2)/(u*float(h)/2)
                 * cos(k*pi/2-1.5*u*float(h)))
        total += phase*prod(2*sin(u*float(x)) for x in xs)/m**2
    return -4*total/pi**2


if __name__ == '__main__':
    h = Q(1, 16)
    for k in range(2, 7):
        xs = [Q(i, k*(k+1)//2) for i in range(1, k+1)]
        exact = profile(xs, h)
        approx = fourier(xs, h)
        assert abs(approx-float(exact)) < 1e-6
        print(k, 'exact', exact, 'Fourier', round(approx, 9))
    for k in range(2, 7):
        for sizes in combinations_with_replacement(range(1, 8), k):
            xs = [Q(x, sum(sizes)) for x in sizes]
            if k % 2:
                assert profile(xs, 0) == 0
            # Uniform in the translation, by pairing at the least coordinate.
            assert abs(profile(xs, h)) <= 2**k * min(xs)
    m = 2*log(2)
    assert abs(m*m-(2-m)**2-4*(m-1)) < 1e-12
    print('Semiprime difference constant', 4*(m-1))
