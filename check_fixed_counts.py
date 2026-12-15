"""Rational tail budget and finite shifted strata. Python 3, assertions enabled."""
from fractions import Fraction as Q
from math import log, prod
from itertools import combinations
from collections import defaultdict
import sys


def budget():
    R,s,b=Q(21,20),Q(3,4),Q(149,100)
    z=R*R/s
    assert z==Q(147,100) and b>z and b+2*s<3
    # e < 11/4 (sum through 1/3!, then a geometric bound).
    assert Q(8,3)+Q(1,24)*Q(5,4)<Q(11,4)
    assert Q(11,4)**3<25 and (Q(11,4)**3+1)/2<11
    assert z*5*(1/(b-z)+1)<400
    assert 2*(4/(2-b)+4/b)/9<4
    U=4*(33*(2/b)**2+96*(2/b)/(2-b)+60/(3-b-2*s))
    assert U<10**5 and U*400<10**8
    assert 40000/R**400<Q(134,10**6)
    print('K=400 tail budget',float(40000/R**400))


def run(X):
    assert X>=100
    top=2*X//3
    spf=list(range(top+1))
    for p in range(2,top+1):
        if p*p>top: break
        if spf[p]==p:
            for n in range(p*p,top+1,p):
                if spf[n]==n: spf[n]=p
    rows=defaultdict(lambda:[0,0.,0.])
    twins=0
    for m in range(X//3+1,top+1):
        if spf[m]!=m: continue
        n=m-2
        k=n
        primes=[]
        while k>1:
            primes.append(spf[k])
            k//=spf[k]
        if len(set(primes))!=len(primes): continue
        count=len(primes)
        num=den=1
        for j in range(count+1):
            for subset in combinations(primes,j):
                d=prod(subset)
                if d*d>=n: continue
                if j%2: den*=n; num*=d*d
                else: num*=n; den*=d*d
        W=Q(num,den)
        if count==1:
            assert W==n
            twins+=1
        if count>=3 and count%2: assert W==1
        if count==2: assert W==primes[0]**2
        if count==4: assert W<=1
        assert Q(1,primes[0]**(2**count))<=W<=primes[0]**(2**count)
        row=rows[count]
        row[0]+=1
        row[1 if W>=1 else 2]+=abs(log(W))*log(m)
    assert twins==sum(spf[m]==m and spf[m-2]==m-2 for m in range(X//3+1,top+1))
    print('X',X,'unsigned components in units X/3 (not divided by S)')
    print('factors squarefree_hits positive negative_magnitude')
    for k,(hits,pos,neg) in sorted(rows.items()):
        print(k,hits,round(3*pos/X,8),round(3*neg/X,8))


if __name__=='__main__':
    budget()
    for x in sys.argv[1:] or [100000,1000000,3000000]:
        run(int(x))
