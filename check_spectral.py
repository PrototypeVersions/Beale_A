"""Exact exponent and mass checks for SPECTRAL.md. No analytic input verified."""
from fractions import Fraction as Q

theta = Q(7,64)
zero = Q(0)
one = Q(1)
old = [(zero,zero),(Q(1,33),zero),(Q(1,38),Q(1,38))]
new = [(zero,zero),(Q(25,389),zero),(Q(2,35),Q(1,35)),(Q(1,20),Q(1,20))]


def exponents(s,w):
    # Direct expansion of (4.10). Return powers inside the squared bound.
    M, N, A = (1+s+w)/2, (1+s-w)/2, s
    yield 2*A
    for i in (0,1):
        for j in (0,1):
            K = A+3*N/2+i*(A+3*M-3*N)/8+j*theta*(3*M-2*N)
            b = 2-i-7*j*theta
            assert b > 0
            yield K
            yield (K+2*b*M)/(b+1)
            yield (K+b*(3*M+2*A))/(2*b+1)
            yield (3*K+b*(2*M+2*N+A))/(2*b+3)


def mass(vertices):
    # Triangles from origin to consecutive vertices. Midpoint rule exact
    # for quadratic polynomials at the three edge midpoints.
    total = zero
    for (x,y),(u,v) in zip(vertices,vertices[1:]):
        area = (x*v-y*u)/2
        assert area >= 0
        for s,w in [(x/2,y/2),(u/2,v/2),((x+u)/2,(y+v)/2)]:
            total += area*((1-s)**2-w*w)/12
    return total*64


if __name__ == '__main__':
    for s,w in new:
        assert 0 <= w <= s
        assert 15*s+5*w <= 1 and 389*s+97*w <= 25
        E = list(exponents(s,w))
        assert len(E)==17 and all(isinstance(x,Q) for x in E)
        assert max(E) < 1 if s==0 else max(E)==1
    for s,w in old:
        assert 15*s+5*w < 1 and 389*s+97*w < 25
    assert max(exponents(Q(1,15),zero))>1
    assert max(exponents(Q(1,19),Q(1,19)))>1
    for region in (old,new):
        value = mass(region)
        print(value, float(100*value), "percent")
