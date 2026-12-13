"""Integer lower bounds for PAIRED.md, using no floating point in comparisons."""
from fractions import Fraction as Q
from math import comb, isqrt
from check_spectral import mass

N = 1000
D = 12*N*1000
H = D//N
R = 10**10


def band(i,j):
    # All exponents expressed in units 1/D.
    u,v = i*H,j*H
    U,V = u+H,v+H
    s = U+V-D
    a = max(s,U//4)+12
    b = min(u//2,(D-s)//3,D-s-V,2*D-2*U-s)-12
    if a>=b:
        return 0
    assert 4*a>U and 2*b<u and a>s
    assert s+b+max(V,2*b)<D and b+2*U+s<2*D
    # log(b/a) >= 2(t+t^3/3+t^5/5), 0<t<1/3
    x,y = b-a,b+a
    assert 3*x<y
    m=2*R*x*(15*y**4+5*x*x*y*y+3*x**4)//(15*y**5)
    assert 0<m<R
    return m-m*m//(2*R)-1


def verify_grid():
    total=cells=0
    for i in range(N//2,3*N//4):
        for j in range(N//2,3*N//4):
            if 7*(i+j-N)+3*abs(i-j)<N:
                continue
            a,b=band(i,j),band(j,i)
            if a+b==0: continue
            cells+=1
            total+=16*(2*N-2*i-1)*(2*N-2*j-1)*(R*(a+b)-a*b)
    gain=Q(total,N**4*R**2)
    lam=Q(999,1000)
    old=mass([(Q(0),Q(0)),(lam/7,Q(0)),(lam/10,lam/10)])
    assert gain>Q(736,10000) and gain/(1-old)>Q(81,1000)
    print(cells,'cells, reference gain >',gain,'or',float(gain))
    print('fraction of old unsigned remainder >',float(gain/(1-old)))
    print('total reference coverage >',float(gain+old))


def finite():
    # Check both distinct-prime and multiplicity conventions on squarefree inputs.
    for n in range(2,30001):
        k=n
        factors=[]
        for p in range(2,isqrt(n)+1):
            while k%p==0:
                factors.append(p)
                k//=p
        if k>1: factors.append(k)
        if len(factors)!=len(set(factors)): continue
        primes=[p for p in factors if 5<=p<=17]
        if len(primes)>3: continue
        c=len(primes)
        singles=sum(1 for p in primes if n%p==0)
        pairs=sum(1 for p in primes for q in primes if p<q and n%(p*q)==0)
        assert singles-pairs==int(c in (1,2))
        assert (-1)**len(factors)*(singles-pairs)==-singles*(-1)**(len(factors)-1)-pairs*(-1)**(len(factors)-2)
    for n in range(4):
        for k in range(4):
            a,b=n-comb(n,2),k-comb(k,2)
            assert a+b-a*b==int(n in (1,2) or k in (1,2))
    print('Finite marker checks passed')


if __name__=='__main__':
    verify_grid()
    finite()
