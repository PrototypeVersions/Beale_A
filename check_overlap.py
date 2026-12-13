"""Finite toy graphs and polynomial sign checks for OVERLAP.md."""
from fractions import Fraction as Q
from math import isqrt
from collections import defaultdict, deque
def graph(X,z,lo,hi):
    top=2*X//3
    sieve=bytearray([1])*(top//lo+1)
    primes=[]
    for p in range(2,z+1):
        if sieve[p]:
            if lo<=p<=hi: primes.append(p)
            sieve[p::p]=bytes((len(sieve)-1)//p)
    for d in range(z+1, isqrt(len(sieve)-1)+1):
        sieve[d*d::d*d]=bytes((len(sieve)-1)//(d*d))
    marked={}
    for p in primes:
        for q in range((X//3-2)//p+1,top//p+1):
            if sieve[q]:marked[p*q]=(p,q)
    adj=defaultdict(list)
    for n,(p,q) in marked.items():
        if n-2 in marked and n>X//3:
            r,s=marked[n-2]
            adj[q].append((s,p,r,2))
            adj[s].append((q,r,p,-2))
    return adj
def find(adj):
    parent={};depth={}
    for v in adj:
        if v in parent:continue
        parent[v]=None; depth[v]=0
        todo=deque([v])
        while todo:
            q=todo.popleft()
            for s,p,r,d in adj[q]:
                if s not in parent:
                    parent[s]=q;depth[s]=depth[q]+1;todo.append(s)
                elif depth[s]==depth[q]:
                    a,b=[q],[s]
                    while a[-1]!=b[-1]:
                        a.append(parent[a[-1]]);b.append(parent[b[-1]])
                    return a+b[-2::-1] if len(b)>1 else [q]
    return []

def verify(X, adj, cycle, maximum):
    # Walk q -> s means p*q - r*s = d. The mark pair can change on each edge.
    left = right = 1
    assert len(cycle) % 2 == 1
    for q, s in zip(cycle, cycle[1:]+cycle[:1]):
        _, p, r, d = next(edge for edge in adj[q] if edge[0] == s)
        assert p*q-r*s == d and abs(d) == 2
        assert X < 3*max(p*q,r*s) <= 2*X
        left *= p
        right *= r
        print(f'{p} * {q} - {r} * {s} = {d}')
    assert (left+right) % 4 == 0 and left != right
    # For X >= 24, the smaller product exceeds X/4.
    assert X < 4*len(cycle)*maximum**len(cycle)


def symbols():
    # Verify the polynomial sign rule on sample products and translations.
    def liouville(n):
        sign, d = 1, 2
        while d*d <= n:
            while n % d == 0:
                n //= d
                sign *= -1
            d += 1
        return -sign if n > 1 else sign

    def chi(n):
        while n % 2 == 0:
            n //= 2
        return 1 if n % 4 == 1 else -1

    for bit in (1,-1):
        def label(a, degree, value):
            return liouville(a)*chi(a)*bit**degree*chi(value)
        for a in range(1,20):
            assert label(a,0,a)==liouville(a)
            for t in range(1,20,2):
                for degree in (1,2):
                    value = a*t**degree + 1 + (a % 2)
                    assert label(a,degree,value+2)==-label(a,degree,value)
                    for p in (3,5,7):
                        assert label(a*p,degree,value*p)==-label(a,degree,value)


if __name__=='__main__':
    symbols()
    for X,z,lo,hi in [(100000,113,31,107),(300000,7,3,7)]:
        adj=graph(X,z,lo,hi)
        cycle=find(adj)
        print('X',X,'nonisolated vertices',len(adj),'edges',
              sum(map(len,adj.values()))//2,'odd cycle found',len(cycle))
        if cycle:
            verify(X,adj,cycle,hi)
        if X == 100000:
            assert len(cycle)==3


def finite_spectral_obstruction():
    # X=2^20 and theta=3/10 give mark endpoints 2^1.5 and 2^3.
    from math import log
    X, z = 2**20, 64
    marks = (3, 5, 7)
    adj = graph(X, z, 3, 8)
    top = 2*X//3
    allowed = bytearray([1])*(top//3+1)
    for d in range(2,z+1):
        allowed[d::d] = bytes((len(allowed)-1)//d)
    # This graph uses squarefree vertices. Remove squares of larger primes.
    for d in range(z+1, isqrt(len(allowed)-1)+1):
        allowed[d*d::d*d] = bytes((len(allowed)-1)//(d*d))
    mass = {}
    for q in range(1, len(allowed)):
        if allowed[q]:
            m = sum(X//3-2 < p*q <= top for p in marks)
            if m:
                mass[q] = m
    chosen = set()
    for q in sorted(mass, key=lambda v: (len(adj.get(v, [])), -mass[v], v)):
        if all(s not in chosen for s, *_ in adj.get(q, [])):
            chosen.add(q)
    assert all(s not in chosen for q in chosen for s, *_ in adj.get(q, []))
    # 3 log(X) / log(2) = 60 exactly.
    weight = Q(60*sum(mass[q] for q in chosen), X)
    c = log(2*(1-0.075)/(1-0.15))/log(2)
    print('Finite independent set', len(chosen), 'weight', weight, float(weight),
          'asymptotic benchmark', c)
    assert weight > Q(4,3) and Q(37,17)**3 < 16


if __name__=='__main__':
    finite_spectral_obstruction()
