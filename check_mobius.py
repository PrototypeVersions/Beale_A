"""Rational exponents and finite identities for MOBIUS.md."""
from fractions import Fraction as Q
from math import isqrt
from check_spectral import mass, new


def costs(s,w,y):
    u,v = (1+s+w)/2,(1+s-w)/2
    # W exponent s at limiting boundary. y is the smaller type II exponent.
    c = u-y
    # All entries must be negative after allowing a positive margin.
    return [3*s-u, 2*s+v/2-u, 2*s-v, c+v-1,
            y+c+v+y+v-2, y+c+v+y+2*y-2, 3*y+2*c+s-2]


def certify():
    polygon = [(Q(0),Q(0)), (Q(1,7),Q(0)), (Q(1,10),Q(1,10))]
    for s,w in polygon:
        for y in (s,(1+s+w)/4):
            e = costs(s,w,y)
            assert all(isinstance(x,Q) and x<=0 for x in e)
            if s==0:
                assert all(x<0 for i,x in enumerate(e) if i!=3)
    for s,w in new+[(Q(1,15),Q(0))]:
        assert 7*s+3*w<1
        for y in (s+Q(1,100),(1+s+w)/4):
            e = costs(s,w,y)
            e[:2] = [e[0]+Q(3,100), e[1]+Q(1,100)]
            assert max(e)<0
    print('Reference fraction',mass(polygon),float(mass(polygon)))


def finite(N=15000,z=7,W=5):
    # Direct mu and z-smooth part, independent of the convolution.
    mu, smooth, rough = [0]*(N+1), [False]*(N+1), [False]*(N+1)
    for n in range(1,N+1):
        k,sign=n,1
        smooth[n]=rough[n]=True
        for p in range(2,isqrt(n)+1):
            if k%p: continue
            rough[n] &= p>z
            smooth[n] &= p<=z
            k//=p
            sign *= -1
            if k%p==0: sign=0
            while k%p==0: k//=p
        if k>1:
            sign *= -1
            rough[n] &= k>z
            smooth[n] &= k<=z
        mu[n]=sign
    I,II,tail = [[0]*(N+1) for _ in range(3)]
    for a in range(1,N+1):
        if not mu[a]: continue
        for b in range(1,N//a+1):
            if not mu[b]: continue
            if max(a,b)<=W:
                row,sgn = (I if a*b<W else II),-1
            elif min(a,b)>W:
                row,sgn = tail,1
            else: continue
            for n in range(a*b,N+1,a*b):
                row[n]+=sgn*mu[a]*mu[b]
    conv=[0]*(N+1)
    for n in range(1,N+1):
        val=I[n]+II[n]+tail[n]+2*mu[n]*(n<=W)
        assert val==mu[n]
        for t in range(1,N//n+1):
            if smooth[t]: conv[n*t]+=val
    assert all(conv[n]==mu[n]*rough[n] for n in range(1,N+1))
    print("Convolution and partition verified through",N)




def overlaps():
    from math import gcd
    from itertools import product
    seen=set()
    for d,r,e,f in product(range(1,72,2),[7,11,13,17],(1,2,3,5,6,10,15,30),(1,2,3,5,6,10,15,30)):
        c=gcd(d,e)
        l=d*e//c
        g=2 if e%2==f%2==0 else 1
        P,Q=l//g,r*f//g
        assert (gcd(l,r*f) in (1,2))==(gcd(P,Q)==1)
        if gcd(P,Q)>1: continue
        seen.add((g,c))
        j=2//g*pow(P,-1,Q)%Q
        assert (l*j-2)%(r*f)==0
        assert l*Q==l*(r*f)//gcd(l,r*f)
        for t in (1,3,5,9,15):
            if d%t: continue
            assert P==e//(c*g)*t*(d//t)
            assert [b for b in range(1,e+1) if gcd(t*b,e)==c]==[
                b for b in range(1,e+1) if t*b%c==0 and gcd(t*b,e//c)==1]
    assert len(seen)==8
    print("Overlap and inverse checks passed",sorted(seen))


if __name__ == '__main__':
    certify()
    finite()
    overlaps()
