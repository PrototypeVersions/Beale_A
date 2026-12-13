"""Directed integer bounds for GROUPED.md. All probabilities scaled by R."""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations
from check_paired import D, H, N, R, mass


def up(x,y=R):
    return (x+y-1)//y


def logs(a,b):
    if b<=a:
        return 0,0
    # 2 atanh((b-a)/(b+a)) with a geometric tail
    x,y=b-a,b+a
    assert 2*x<=y
    lo=0
    for k in range(1,26,2):
        lo+=2*R*x**k//(k*y**k)
    return lo,lo+13+up(2*R*x**27,27*y**25*(y*y-x*x))


K=256
weights=[(0,0)]+[logs(i,i+1) for i in range(1,K)]


prefix=[(0,0)]
for x,y in weights:
    a,b=prefix[-1]
    prefix.append((x+a,y+b))


@lru_cache(None)
def edges(k):
    # Accepted iff K <= i+j <= k. t,degree are scaled by R.
    low=high=shared=0
    for i in range(1,K):
        start=K-i
        stop=max(start,min(K,k-i+1))
        dl=prefix[stop][0]-prefix[start][0]
        dh=prefix[stop][1]-prefix[start][1]
        l,h=weights[i]
        low+=l*dl
        high+=h*dh
        shared+=h*dh*dh
    return low//(2*R),up(high,2*R),up(shared,R*R)


def data(i,j):
    u,v=i*H,j*H
    U,V=u+H,v+H
    s=U+V-D
    a=max(s,U//4)+12
    b=min(u//2,(D-s)//3,D-s-V,2*D-2*U-s)-12
    l=s+12
    if b<=l:
        return (0,)*4
    assert b<u//2 and s+b+max(V,2*b)<D and b+2*U+s<D*2
    t,T=logs(a,b)
    z,Z=logs(l,min(a,b))
    h,H1=logs(U-b,u-l)
    assert T<R and T+Z+H1<2*R
    p=t-up(t*t,2*R)
    P=T-T*T//(2*R)
    extra=h*(R-T)//R+z*max(0,2*R-2*T-Z-2*H1)//(2*R)
    m,M,J=edges(K*b//l-2)
    first=m*max(0,R-T-Z-H1)//R
    second=first+up(M*M)+J
    group=first*first//second if second else 0
    return p,P,extra,group


def grid():
    base=extra=group=both=0
    for i in range(N//2,3*N//4):
        for j in range(N//2,3*N//4):
            if 7*(i+j-N)+3*abs(i-j)<N: continue
            p,P,c,d=data(i,j)
            q,Q1,e,f=data(j,i)
            # Prefer the left side on an exact tie.
            a,b=max([(c*(R-Q1),d*(R-Q1)),(e*(R-P),f*(R-P))],key=sum)
            weight=16*(2*N-2*i-1)*(2*N-2*j-1)
            base+=weight*(R*(p+q)-p*q)
            extra+=weight*a
            group+=weight*b
            both+=b>0
    den=N**4*R**2
    prev,one,two=(Q(w,den) for w in (base,extra,group))
    lam=Q(999,1000)
    old=mass([(Q(0),Q(0)),(lam/7,Q(0)),(lam/10,lam/10)])
    assert prev>Q('0.0736') and one>Q('0.0155') and two>Q('0.0071')
    assert old+prev+one+two>Q('0.1925')
    assert (one+two)/(1-old-prev)>Q('0.0273')
    print("Cells with positive pair certificate",both)
    for name,x in [('paired',prev),('single and complement',one),('pairs only',two),
                   ('total',old+prev+one+two),('increment over remaining',(one+two)/(1-old-prev))]:
        print(name,x,float(x))


def finite():
    # Distinct vertices may lie in the same bin.
    bins=[3,6,12,16,16,17,20,24,27,30]
    for k in (32,39,50):
        for mask in range(1<<len(bins)):
            vertices=[i for i in range(len(bins)) if mask>>i&1]
            pairs=[(i,j) for i,j in combinations(vertices,2) if 32<=bins[i]+bins[j]<=k]
            degrees={i:sum(i in p for p in pairs) for i in vertices}
            disjoint=sum(set(a).isdisjoint(b) for a in pairs for b in pairs)
            assert len(pairs)**2==len(pairs)+sum(t*(t-1) for t in degrees.values())+disjoint
            mult=sum(Q(1,len(pairs)) for p in pairs)
            assert mult==int(bool(pairs))
    print("Finite pair and overlap tests passed")


if __name__=='__main__':
    finite()
    grid()
