"""Exact degree constraints for DEGREES.md. Standard library only."""
from collections import Counter, deque
from itertools import permutations
from math import isqrt, prod
from check_overlap import graph


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))


def peel(g):
    """Repeatedly remove leaves from the undirected graph."""
    deg = {v: len(adj) for v, adj in g.items()}
    queue = deque(v for v in deg if deg[v] == 1)
    while queue:
        v = queue.popleft()
        if deg[v] == 0:
            continue
        for w, *_ in g[v]:
            if deg[w]:
                deg[w] -= 1
                if deg[w] == 1:
                    queue.append(w)
        deg[v] = 0
    return sum(deg.values())//2


def hall(edges):
    """Maximum degree deficiency after forbidding prime-prime edges.

    Orient upper endpoints as rows and lower endpoints as columns. Positive
    nodes denote rows, negative nodes columns, source 0 and sink -1. Return
    an integer obstruction certificate or a verified feasible transport.
    """
    rows = Counter(q for q,s in edges)
    cols = Counter(s for q,s in edges)
    flags = {t: prime(t) for t in rows.keys() | cols.keys()}
    allowed = {(q,s) for q,s in edges if not(flags[q] and flags[s])}
    cap = {}
    def add(u,v,c):
        cap.setdefault(u,{})[v] = c
        cap.setdefault(v,{})[u] = 0
    for q in rows:
        add(0,q,rows[q])
    for s in cols:
        add(-s,-1,cols[s])
    for q,s in allowed:
        add(q,-s,len(edges)+1)
    cap.setdefault(0,{})
    flow = 0
    while True:
        dist = {0:0}
        queue = deque([0])
        while queue:
            u = queue.popleft()
            for v,c in cap[u].items():
                if c and v not in dist:
                    queue.append(v)
                    dist[v] = dist[u]+1
        if -1 not in dist:
            break
        nxt = {u:iter(cap[u]) for u in dist}
        def augment(u,lim):
            if u == -1:
                return lim
            for v in nxt[u]:
                if cap[u][v] and dist.get(v)==dist[u]+1:
                    f = augment(v,min(lim,cap[u][v]))
                    if f:
                        cap[u][v] -= f
                        cap[v][u] += f
                        return f
            return 0
        while (f := augment(0,len(edges))):
            flow += f
    subset = {q for q in rows if q in dist}
    neighbors = {s for q,s in allowed if q in subset}
    deficit = sum(rows[q] for q in subset)-sum(cols[s] for s in neighbors)
    assert deficit == len(edges)-flow
    if not deficit:
        transport = {(q,s):cap[-s][q] for q,s in allowed}
        left,right = Counter(),Counter()
        for (q,s), w in transport.items():
            left[q] += w
            right[s] += w
        assert left==rows and right==cols
    return deficit


def toy_forest():
    adj = graph(3000000,7,3,7)
    edges = [(q,s) for q in adj for s,_,_,d in adj[q] if d==2]
    flags = {q:prime(q) for q in adj}
    count = sum(flags[q] and flags[s] for q,s in edges)
    core = peel(adj)
    assert (len(adj),len(edges),count,core)==(69169,45362,5509,0)
    print('Toy forest: vertices, edges, PP, edges after peeling',
          len(adj),len(edges),count,core)
    print('Oriented Hall deficiency',hall(edges))


def switch():
    X = 7886558
    q,s,y,x = 80489,55933,71377,49601
    assert x==193*257 and y==137*521
    assert all(map(prime,[193,257,137,521,q,s,41,59,47,53]))
    assert min(193,137,q,s)>89
    labels = [(q,s,41,59),(q,y,47,53),(x,s,53,47),(x,y,59,41)]
    for u,v,p,r in labels:
        assert p*u-r*v==2 and X < 3*p*u <= 2*X
    edges = [(u,v) for u,v,_,_ in labels]
    assert hall(edges)==0
    def records(weights):
        a,b,t,l,r = [Counter() for _ in range(5)]
        def visible(v):
            return prod(i for i in range(60,90) if prime(i) and v%i==0)
        for (u,v),w in zip(edges,weights):
            a[u]+=w
            b[v]+=w
            t[visible(u),visible(v)]+=w
            l[prime(u),visible(v)]+=w
            r[visible(u),prime(v)]+=w
        return a,b,t,l,r
    assert records([1]*4)==records([0,2,2,0])
    assert [prime(u)*prime(v) for u,v in edges]==[1,0,0,0]
    print('Switch: PP weight 1 -> 0, both degrees and all tables exact')


def classify():
    # Match right-side occurrences (C,H,B,I) to left-side (A,E,F,G).
    out = [(c,h,b,i) for c,h,b,i in permutations('AEFG')
           if c not in 'AF' and h not in 'FG' and b not in 'AE' and i not in 'EG']
    assert set(out)=={tuple('EAGF'),tuple('GEFA')}
    print('Admissible product matchings',out)


if __name__ == '__main__':
    classify()
    switch()
    toy_forest()
