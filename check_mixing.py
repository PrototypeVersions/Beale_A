"""Finite checks of the local Fourier and mark averaging formulas in MIXING.md.
Uses NumPy. The numerical examples are not asymptotic checks.
"""
from math import gcd, log, prod, sqrt
from itertools import product
import numpy as np


def local(p,k):
    m=p**k
    units=[x for x in range(m) if x%p]
    if p==2:
        generators = [] if k==1 else [(m-1,2)]
        if k>2:
            generators.append((5,2**(k-2)))
    else:
        g=next(g for g in units if len({pow(g,j,m) for j in range(len(units))})==len(units))
        generators=[(g,len(units))]
    indices=list(product(*(range(d) for _,d in generators)))
    table={prod(pow(g,t,m) for (g,d),t in zip(generators,ts))%m:ts for ts in indices}
    assert len(table)==len(units)
    allowed=[u for u in units if (u-2)%p]
    chars=np.array([[np.exp(2j*np.pi*sum(j*t/d for (_,d),j,t in zip(generators,js,table[u])))
                     for u in units] for js in indices])
    assert np.allclose(chars@chars.conj().T,len(units)*np.eye(len(units)))
    levels=[]
    for row in chars:
        levels.append(next(e for e in range(k+1) if all(abs(row[i]-1)<1e-7
                        for i,u in enumerate(units) if (u-1)%p**e==0)))
    left=[units.index(u) for u in allowed]
    right=[units.index((u-2)%m) for u in allowed]
    kernel=chars[:,left]@chars[:,right].T/len(allowed)
    for i,j in product(range(len(units)),repeat=2):
        a,b=levels[i],levels[j]
        if a!=b and max(a,b)>=2:
            assert abs(kernel[i,j])<1e-7
        if a==b and a>=2:
            bound=sqrt(gcd(2,p**a)*p**a)/(p**(a-1)*(p-1 if p==2 else p-2))
            assert abs(kernel[i,j])<=bound+1e-7
        if max(a,b)==1:
            assert abs(kernel[i,j])<=sqrt(p)/(p-2)+1e-7
    return len(units)**2


def mix(m,P):
    ok=bytearray([1])*(P*P+1)
    for d in range(2,P+1):
        ok[d*d::d]=bytes((P*P-d*d)//d+1)
    marks=[p for p in range(P+1,P*P+1) if ok[p] and gcd(p,m)==1]
    units=[x for x in range(m) if gcd(x,m)==1]
    allowed=[x for x in units if gcd(x-2,m)==1]
    mu=np.zeros(m)
    for p in marks:
        mu[p%m]+=1/p
    mu/=mu.sum()
    rows=np.array([[mu[(n*pow(x,-1,m))%m] for x in units] for n in range(m)])
    J=rows[allowed].T@rows[[(n-2)%m for n in allowed]]/len(allowed)
    assert abs(J.sum()-1)<1e-10
    return np.linalg.svd(len(units)*J-1/len(units),compute_uv=False)[0]


if __name__=='__main__':
    checks=sum(local(p,k) for p,top in [(2,7),(3,4),(5,3),(7,2),(11,2)]
               for k in range(1,top+1))
    print('Local character pairs checked',checks)
    for P in (32,128,512):
        print('P',P,'centered norm at M=120',round(mix(120,P),6))
