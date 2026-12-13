# Degree-preserving changes at the exact shift

Research draft, 13 December 2026. This tests the reweighting in [VISIBLE.md](VISIBLE.md) when every cofactor must keep its degree. The finite calculations are exact. The asymptotic arguments below, particularly the four-cycle count, require independent review.

## 1. Two finite answers

Orient an edge from $q$ to $s$ when $pq-rs=2$, $pq\in I=(X/3,2X/3]$. Keep the original graph support. Weights must be nonnegative and start at 1. A degree is the sum of incident weights. Preserving the outgoing and incoming degrees separately is stronger than preserving their sum.

**The original example is rigid.** For $X=3000000$, marks $3,5,7$ and cofactor cutoff 7, the untrimmed graph used in VISIBLE has 69,169 nonisolated vertices and 45,362 edges. Repeated undirected leaf removal leaves no edges. A leaf forces its edge weight to remain 1, after which that edge can be subtracted from the remaining degree constraints. By induction every weight is forced, even if only total degrees are given. All 5,509 prime–prime weights survive. This explains exactly why the earlier table change cannot preserve degrees in this example.

**A different graph permits a switch.** Take $X=7886558$, the prime marks from 41 through 59, cofactor cutoff 59, and visible primes in $(59,89]$. Put $q=80489$, $s=55933$ (both prime), $x=49601=193\cdot257$, $y=71377=137\cdot521$. The following four identities all have upper product in $I$:

$$
41q-59s=2,\quad 47q-53y=2,\quad
53x-47s=2,\quad 59x-41y=2.
$$

With rows $q,x$ and columns $s,y$ change the four weights by
$$
\begin{pmatrix}1&1\\1&1\end{pmatrix}\longmapsto
\begin{pmatrix}0&2\\2&0\end{pmatrix}.
$$
Leave every other edge unchanged. Both directed degrees at every vertex are preserved. All four lists are empty so the joint list table and both prime-versus-list tables are preserved too. Exactly **one** unit of prime-pair weight is removed. This says nothing about removing all prime pairs in the larger graph. Both examples use finite toy ranges.

## 2. A cut test on any graph

Make a bipartite graph with separate copies of the upper and lower cofactors. Use either all edges for a directed-degree test alone or just the empty–empty list block, freezing all other weights. For the latter, directed degrees inside the block automatically preserve the tables of VISIBLE. Let $d_L,d_R$ be the original degrees **inside the chosen graph**. Delete prime–prime links from the allowed transport routes, but keep the original prescribed degrees. Write $N_0(U)$ for the remaining neighbors of a left subset $U$.

The exact test for whether all prime-pair mass can be removed by this procedure is
$$
\Delta=\max_{U}\left(\sum_{u\in U}d_L(u)-\sum_{v\in N_0(U)}d_R(v)\right)=0.
$$
Indeed join the source to the rows and the columns to the sink with their prescribed capacities. Give every allowed link capacity one more than the total edge count. The minimum cut never cuts such a link, and for a fixed source-side row set the cheapest column choice is its neighborhood. Max-flow min-cut proves the test and integrality gives integer weights when feasible.

If $\Delta>0$, every feasible weighting on the original edges must put at least $\Delta$ on prime pairs by the same row-supply inequality. Equality need not follow from this argument. On the original toy graph the full directed test gives $\Delta=5509$, certified by a flow and a matching cut value. The four-edge example gives zero. A positive deficit inside a frozen block applies to weight changes confined to that block. In particular the original unit weighting is always feasible **before** forbidding prime pairs.

## 3. Why four-edge changes alone cannot decide the asymptotic count

Use the window of [BOUNDARY.md](BOUNDARY.md), $L=\log X$, $P=X^{\theta/4}$, primes $P<p\le P^2$, $Z=X^\theta$ and squarefree cofactors rough through $Z$. Fix sufficiently small $\theta>0$. We claim the number of four-cycles in the oriented bipartite graph is $O_\theta(X/L^3)$. This is below the determinant target scale $X/L^2$.

### Classifying the marks

Use distinct rows $q,x$ and distinct columns $s,y$. Denote the prime marks by capital letters in
$$
Aq-Bs=2,\quad Cq-Fy=2,\quad
Ix-Es=2,\quad Gx-Hy=2.
$$
Marks on the two ends of an edge are different. At a common vertex its two multipliers also differ. Otherwise the opposite integer is fixed and mark uniqueness would give the same edge.

Compare $(Aq)(Es)(Fy)(Gx)$ with $(Cq)(Hy)(Bs)(Ix)$. Pair the four factors across the determinant edges. Each ratio is $1+O(1/X)$, so after cancelling $qsxy$ we have $AEFG/(CHBI)=1+O(1/X)$. Both mark products are at most $P^8=X^{2\theta}$ and thus equal for large $X$.

Match the prime occurrences of $(C,H,B,I)$ to a permutation of $(A,E,F,G)$. The restrictions are $C\notin\{A,F\}$, $H\notin\{F,G\}$, $B\notin\{A,E\}$ and $I\notin\{E,G\}$. Only two permutations remain, even allowing coincidences between nonadjacent labels.

* $(C,H,B,I)=(G,E,F,A)$ is impossible. Substituting $s=(Aq-2)/B$, $y=(Cq-2)/B$ into the two equations for $x$ gives $(C-A)(B-E)=0$.
* $(C,H,B,I)=(E,A,G,F)$ yields, on putting $D=F$,
$$
Aq-Bs=Cq-Dy=Dx-Cs=Bx-Ay=2,\qquad A+B=C+D.
$$
The sum relation follows by equating the two expressions for $BDx$. The four primes are distinct. The only additional possible coincidence $A=D$ would force $B=C$ and $x=q$, and conversely.

### Counting

Take dyadic sizes $A\asymp C\asymp U$, $B\asymp D\asymp V$, as forced by the common row products. There are $O_\theta(UV^2/L^3)$ choices by choosing $A,B,D$ as primes and then using $C=A+B-D$.

For each choice $Aq\equiv2\bmod B$, $Cq\equiv2\bmod D$ fix $q$ modulo $BD$. Its interval has length $O(X/U)$, so the progression length is $O(X/(UV^2))$. Sieve only $q,s$ for an upper bound. In progression coordinates their slopes are $BD,AD$. At every odd prime outside $ABD$ the two forbidden roots are distinct by $Aq-Bs=2$. Omitting the three exceptional primes changes the product by a bounded factor. By the [dimension-two upper sieve, Ford Theorem 2.4](https://ford126.web.illinois.edu/sieve2023.pdf) through $Z$ at level $X^{1/3}$, the count is
$$
\ll_\theta X/(UV^2 L^2)+O(X^{1/3}L)\ll_\theta X/(UV^2 L^2),
$$
since $UV^2\ll P^6$. The residue error uses the sum of $2^{\omega(d)}$ over sieve divisors. Each $q$ fixes the other three cofactors. Multiplying and summing over $O(L^2)$ dyadic boxes gives the claim.

Thus the union of four-cycle edges has size $O_\theta(X/L^3)$. Changes generated by these switches leave all weights outside this union unchanged. Even unbounded nonnegative new weights cannot remove more prime-pair mass than the original number of edges in the union. Parallel edges do not cause an exception: two different representations at a fixed pair would give $(p-p')q=(r-r')s$, impossible by coprimality and the cofactor sizes.

## 4. The finite forest does not persist

In the large graph, each side has $O(X/P)$ vertices. A bipartite forest therefore has $o(X/L^2)$ edges. Even restricting to edges with **both** lists empty in VISIBLE leaves $\gg_\theta X/L^2$ edges. This last fact also follows directly by upper and lower sieving the two cofactors through $X^\delta$ with level $X^{1/3}$ as in BOUNDARY, for small fixed $\delta\ge\theta$. The count is of order $X/(\delta^2 L^2)$ for small enough $\delta$. Standard trimming costs $o(X/L^2)$.

There is substantial freedom even after deleting the four-cycle edges. On the remaining empty–empty block, hold both directed degrees fixed and allow weights in $[0,2]$. One can also hold the **total prime-pair mass** fixed as an extra equation. The unit weighting is feasible. At a vertex of this bounded polytope at most $O(X/P)+1$ coordinates are strictly between 0 and 2. Otherwise the interior columns of the constraint matrix have a linear dependence, allowing a small perturbation of either sign. Total weight is fixed, so half the edges up to $O(X/P)+1$ can be given weight zero and about half weight two, preserving every table above. The count of zero weights here is a statement about all edges of this block, not specifically prime pairs.

For directed-degree changes, a nonzero difference from the unit weighting is a circulation: direct increases from rows to columns and decreases the other way. Conservation decomposes it into alternating cycles by following positive flow and subtracting the minimum around each cycle. With four-cycle edges deleted the remaining simple cycles have length at least six. The open issue is how the prime indicators are distributed on those longer cycles. High dimension alone gives no control over the prime-pair objective.

Run `python check_degrees.py` with [check_overlap.py](check_overlap.py) alongside it. The script checks the two permutation possibilities, the four-edge switch, the forest and the exact cut deficiency. It does not certify the asymptotic sieve estimates.
