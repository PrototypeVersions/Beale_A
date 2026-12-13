"""Exact multiplicative encodings of log identities in REFLECTION.md."""
from fractions import Fraction as Q
from math import prod, isqrt
from collections import Counter


def check(nmax=100000):
    factors=[[] for _ in range(nmax+1)]
    for p in range(2,nmax+1):
        if not factors[p]:
            for n in range(p,nmax+1,p):
                factors[n].append(p)
    # exp(W(n)) is rational. Accumulate all divisors independently.
    nums=[1]*(nmax+1)
    dens=nums.copy()
    for d in range(1,isqrt(nmax)+1):
        if prod(factors[d])!=d: continue
        a,b=(dens,nums) if len(factors[d])%2 else (nums,dens)
        for n in range(d*d,nmax+1,d):
            a[n]*=n
            b[n]*=d*d
    signs=Counter()
    for n in range(2,nmax+1):
        f=factors[n]
        if prod(f)!=n: continue
        j=len(f)
        w=Q(nums[n],dens[n])
        signs[j,(w>1)-(w<1)]+=1
        assert w**(1-(-1)**j)==(n*n if j==1 else 1)
        if j==2: assert w==f[0]**2
        if j>=3 and f[-1]**2>n: assert w==1
        if j==4:
            assert w==1/max(Q(1),min(Q(f[0]**4),Q(n,f[-1]**2)**2))
    assert all(signs[k] for k in [(2,1),(3,0),(4,-1),(4,0),(5,0)])
    print('Squarefree inputs by (factor count, sign):',sorted(signs.items()))
    for primes in [(2,), (2,3), (2,3,5), (2,3,5,7)]:
        h=prod(primes)
        roots=[x for x in range(h) if x*(x-2)%h==0]
        assert len(roots)==2**sum(p!=2 for p in primes)
    k=Q(1,1000)
    for a,b in [(Q(3,20),Q(1,4)),(Q(1,8),Q(1,8))]:
        assert 1-a*(1-k)+b*(Q(1,2)+k)+3*k < Q(98,100)
    print('Local counts and exponent checks passed.')


if __name__=='__main__':
    check()
