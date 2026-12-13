"""Exact finite checks for BOUNDARY.md. Standard library only."""
from math import isqrt
from fractions import Fraction as Q


def primes(z):
    ok=bytearray([1])*(z+1)
    for d in range(2,isqrt(z)+1):
        if ok[d]:
            ok[d*d::d] = bytes((z-d*d)//d+1)
    return [n for n in range(2,z+1) if ok[n]]


def witness(X, marks, z, limit=2000000):
    p,r = marks[:2]
    assert 3 < p < r < 2*p and r < z
    top = 2*X//3
    n = top-p*((top//p - 2*pow(p,-1,r))%r)-(top%p)
    small=primes(z)
    def mass(x):
        return sum(X-6 < 3*a*x <= 2*X for a in marks)
    def squarefree_rough(x):
        if any(x%ell==0 for ell in small):
            return False
        return all(x%(d*d) for d in range(z+1,isqrt(x)+1))
    pairs=[]
    for _ in range(limit):
        if 12*p*n <= 8*p*X-X:
            break
        q,s = n//p,(n-2)//r
        assert p*q==n and r*s==n-2 and 3*n>X
        # Kill the alternative endpoints with nonmarks.
        if (p*s-2)%17 == 0 and (p*s+2)%19 == 0 and squarefree_rough(q) and squarefree_rough(s):
            assert 17 not in marks and 19 not in marks
            assert max(marks)<17<19<=z
            assert n%3==1 and (n-2)%3==2 and 3 not in marks
            assert [a for a in marks if X-6 < 3*a*s <= 2*X] == [p,r]
            assert (mass(q),mass(s)) == (1,2)
            pairs.append((q,s))
            if len(pairs)==3:
                break
        n-=p*r
    vertices={v for pair in pairs for v in pair}
    assert len(vertices)==2*len(pairs)
    endpoints={v*a for v in vertices for a in marks if X-6 < 3*v*a <= 2*X}
    assert sum(n-2 in endpoints for n in endpoints)==len(pairs)
    assert pairs
    print('X',X,'Z',z,'marks',p,r,'pairs sampled',len(pairs),'first',pairs[0])
    # f(q)=1, f(s)=-2/3 has weighted mass zero on the entire
    # matching if coefficients across pairs sum to zero.
    assert Q(2,3)/(1+2*Q(2,3)**2)==Q(6,17)


if __name__ == '__main__':
    for bits in [30,34,38]:
        witness(2**bits, [p for p in primes(16) if p>4], 256)
