"""Directed bounds for LARGE_FACTOR.md. Run with assertions enabled."""
from fractions import Fraction as Q
from math import isqrt
import check_fixed_gap as g


def balanced():
    # Ordered exponents a <= b <= c <= 2/5 with a+b+c=1.
    # a runs from 1/5 to 1/3. Integrate b explicitly.
    # log((1-a-b0)/b0) with b0=max(a,3/5-a).
    # Use log(u)=2 sum t^(2j+1)/(2j+1), t=(u-1)/(u+1).
    low = high = 0
    scale = 10**13
    N = 30000
    for i in range(N//5, N//3):
        def logs(j):
            b = max(j, 3*N//5-j)
            t = Q(N-j-2*b, N-j)
            assert 0 <= t <= Q(1,3)
            s = 2*sum(t**k/k for k in range(1,16,2))
            return s, s+2*t**17/(17*(1-t*t))
        l, h = sorted([logs(i), logs(i+1)])
        low += (scale*N*l[0])//((i+1)*(N-i-1))
        high -= (-scale*N*h[1])//(i*(N-i))
    return Q(low,scale), Q(high,scale)


def certify():
    # Mesh 1/100 for the impossibility test, plus the original grid.
    mesh = [Q(i,100) for i in range(350,501)]
    g.V = mesh+[Q(6)]
    rows = g.grid()
    b,B = rows[6]
    lower = Q(7,2)*rows[Q(24,7)][0][1]
    tail = sum(B[3:])
    lo,hi = balanced()
    assert Q('.0928') < lo <= hi < Q('.0932')
    assert lower > Q('3.1055') and tail < Q('.0757')
    assert lower-4*tail-Q('1.22')*sum(B[1:3]) > Q('.004')
    assert lower-4*tail-B[1]-Q("1.70")*B[2] > Q(".03")
    assert lower-4*(tail+hi)-Q('1.10')*(sum(B[1:3])-lo) > Q('.008')
    for a,v in zip(mesh,mesh[1:]):
        lhs = Q(7,2)*rows[4*v/7][1][1]
        rhs = rows[a][0][1]+4*rows[a][0][2]
        assert lhs < rhs
    assert rows[5][0][2] > Q(1,3)
    print("Directed bounds passed", float(lower), float(tail), float(lo), float(hi))


def finite():
    X = 10**6
    spf = list(range(X))
    for p in range(2,isqrt(X)+1):
        if spf[p] == p:
            for j in range(p*p,X,p):
                spf[j] = min(spf[j],p)
    direct = set()
    cases = [0]*6
    for n in range(X//3-1,2*X//3-1):
        if spf[n+2] != n+2 or spf[n] < 10:
            continue
        f, m = [], n
        while m>1:
            f.append(spf[m])
            m //= f[-1]
        cases[len(f)] += 1
        if len(f) in (2,3) and f[-1]**5 > X**2:
            direct.add(n)
    hits = []
    for k in range(10,4000):
        a = spf[k]
        if a < 10 or (a != k and spf[k//a] != k//a):
            continue
        for q in range(max(a,k//a,252,(X//3-2)//k+1),(2*X//3-2)//k+1):
            if spf[q]==q and spf[k*q+2]==k*q+2:
                hits.append(k*q)
    assert set(hits)==direct and len(hits)==len(direct) and all(cases[1:5])
    print("Exact product counts passed", cases, len(hits))


if __name__ == '__main__':
    certify()
    finite()
