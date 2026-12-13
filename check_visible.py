"""Exact finite identities for VISIBLE.md, standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt
from check_overlap import graph


def check_local():
    primes = [5, 7, 11, 13]
    observed = Counter()
    modulus = prod(primes)
    for n in range(modulus):
        d = prod(p for p in primes if n%p == 0)
        f = prod(p for p in primes if (n-2)%p == 0)
        observed[d,f] += 1
    predicted = {}
    for pattern in product(range(3),repeat=len(primes)):
        d = prod(p for p,t in zip(primes,pattern) if t==1)
        f = prod(p for p,t in zip(primes,pattern) if t==2)
        predicted[d,f] = prod(p-2 for p,t in zip(primes,pattern) if t==0)
    assert observed == predicted
    print('Exact CRT patterns',len(observed))


def check_graph():
    # Toy mark and cutoff choices. Keep the untrimmed finite graph.
    X=3000000
    adj=graph(X,7,3,7)
    def record(q):
        return (prod(p for p in [11,13,17,19,23] if q%p==0),
                int(all(q%d for d in range(2,isqrt(q)+1))))
    table=Counter()
    for q,edges in adj.items():
        for s,p,r,shift in edges:
            if shift==2:
                assert p*q-r*s==2
                table[record(q),record(s)]+=1
    mass=sum(table.values())
    prime=(1,1)
    other=(1,0)
    assert all(table[a,b]>0 for a,b in product((prime,other),repeat=2))
    def statistics(counts):
        visible, left, right=Counter(),Counter(),Counter()
        for ((d,i),(f,j)),w in counts.items():
            visible[d,f]+=w
            left[i,f]+=w
            right[d,j]+=w
        return visible,left,right
    def residual_check(counts):
        l=F(sum(v*i for ((d,i),b),v in counts.items()),sum(v for ((d,i),b),v in counts.items() if d==1))
        r=F(sum(v*j for (a,(f,j)),v in counts.items()),sum(v for (a,(f,j)),v in counts.items() if f==1))
        residual=sum(v*(i-l*(d==1))*(j-r*(f==1)) for ((d,i),(f,j)),v in counts.items())
        base=sum(v*(i*r*(f==1)+j*l*(d==1)-l*r*(d==1)*(f==1))
                 for ((d,i),(f,j)),v in counts.items())
        assert residual+base==counts[prime,prime]
        return base
    new=table.copy()
    h=table[prime,prime]
    for a,b in product((prime,other),repeat=2):
        new[a,b]+= h if a!=b else -h
    assert min(new.values())>=0 and sum(new.values())==mass
    assert statistics(new)==statistics(table)
    assert residual_check(table)==residual_check(new)
    assert new[prime,prime]==0
    print('Toy edges',mass,'prime pairs before/after reweighting',h,new[prime,prime])
    print('Visible joint counts and both prime-versus-list margins preserved.')


if __name__=='__main__':
    check_local()
    check_graph()
