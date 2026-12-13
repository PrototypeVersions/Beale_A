"""Rational bounds for the constants of DETERMINANT.md. Python 3."""
from fractions import Fraction as Q

D, z, y = Q(199,400), Q(1,8), Q(1,3)
beta = Q(1,1000)


def log_bounds(x, terms=16):
    """Use log(x) = 2 atanh((x-1)/(x+1)) for rational x >= 1."""
    assert x >= 1
    v = (x-1)/(x+1)
    lower = 2*sum(v**(2*i+1)/(2*i+1) for i in range(terms))
    return lower, lower+2*v**(2*terms+1)/((2*terms+1)*(1-v*v))


def check():
    assert D+beta < (1-beta)/2
    assert 2 < D/z < 4 and 1 < (D-y)/z < (D-z)/z < 3
    first = 2*log_bounds(D/z-1)[0]/D
    medium = log_bounds(y*(D-z)/(z*(D-y)))[1]/D
    # Positive decreasing integrand. Round each left rectangle upwards.
    steps, scale = 1024, 10**12
    width = (y-z)/steps
    total = 0
    for i in range(steps):
        t = z+i*width
        term = log_bounds((1-t-y)/y, 8)[1]/(t*(1-t))
        total += 1 + int(term*scale)
    switch = width*total/(scale*D*(1-beta))
    margin = first-medium-switch
    for name, value in [('lower',first), ('medium upper',medium),
                        ('switch upper',switch), ('margin lower', margin)]:
        print(name, float(value))
    assert margin > Q(39,1000)
    # Test the combinatorial minorant on a grid of ordered factor exponents.
    from itertools import combinations_with_replacement
    tested = 0
    for k in range(1,8):
        for sizes in combinations_with_replacement(range(4,24), k):
            if sum(sizes) != 23:
                continue
            count = sum(3*t <= 24 for t in sizes)
            triple = int(k == 3 and count == 1)
            assert 2-count-triple <= 2*int(k <= 2)
            tested += 1
    print('Factor patterns checked', tested)


if __name__ == '__main__':
    check()
