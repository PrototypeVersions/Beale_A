# Removing twin hits while retaining the zeros of all Dirichlet twists

Research note, December 13, 2026. This is a construction with **prime multiplicities**. The integers and the distance two are literal. The prime indicator is changed. No implication or non-implication between the ordinary Riemann hypothesis and the twin prime conjecture is asserted. This argument awaits independent review and a priority check.

## 1. Result

Let $P(n)$ be the ordinary prime indicator and $e(t)=\exp(2\pi i t)$. There is a single function $w$ on the positive integers, zero off the primes and taking values in $\{0,1,2\}$, with all the following properties.

**Exact gap and counts.** For every $n$ and every $X\ge5$,

$$
w(n)w(n+2)=0,\qquad
\left|\sum_{5\le n\le X}(w(n)-P(n))\right|\le1.
$$

We keep 2 and remove 3, so the discrepancy starting at 1 is at most 2.

**All Dirichlet characters.** For any Dirichlet character $\chi$ modulo $q$, including the character of modulus one, form the Euler product

$$
Z_w(s,\chi)=\prod_p(1-\chi(p)p^{-s})^{-w(p)}
\qquad(\Re s>1).
$$

It continues meromorphically to $\Re s>0$ with exactly the zeros and poles of $L(s,\chi)$ there, including their orders. In fact, in that half-plane,

$$
Z_w(s,\chi)=L(s,\chi)\exp G_\chi(s)
$$

for a holomorphic function $G_\chi$. Uniformly for $\sigma\ge1/2$ one can arrange

$$
|G_\chi(\sigma+it)|\ll\sqrt{\log(3+q+|t|)}. \tag{1}
$$

Consequently the quotient after cancellation, and its reciprocal, grow more slowly than any fixed positive power of $3+q+|t|$ in that range. For the trivial twist the Dirichlet coefficients are nonnegative integers. A retained prime of weight 2 contributes the factor $(1-p^{-s})^{-2}$ with coefficient $r+1$ at $p^r$.

**Waves and fixed patterns.** Fix a nonempty finite set $H$ of distinct nonnegative integers containing 0 and having no two members at distance 2. Write

$$
\Delta_H(n)=\prod_{h\in H}w(n+h)-\prod_{h\in H}P(n+h).
$$

Let $T(X)$ count twin starts $5\le p\le X$. For any fixed $A>0$, simultaneously for $1\le d\le X$, every residue $b$, every real $\alpha$ and $|t|\le X^A$,

$$
\left|\sum_{\substack{5\le n\le X-\max H\\ n\equiv b\bmod d}}
\Delta_H(n)e(\alpha n)n^{it}\right|
\ll_{H,A} 1+\sqrt{ \min\{1+T(X),1+X/d\}\log(2X)}. \tag{2}
$$

The constant may depend on the chosen realization. In particular, even at the exact integer shift, an additive Fourier estimate for one copy of the sequence can fail to determine the correlation of two copies. The construction also preserves, to the accuracy of (2), the counts of every fixed prime pattern with no difference two. For $H=\{0\}$ the wave error is $O_A(\sqrt{X/\log X})$ by the classical upper-bound sieve for twins.

These assertions require neither a conjectural prime-pair asymptotic nor an assumption that infinitely many twins exist. If there are only finitely many twins, the construction changes only finitely many prime weights.

## 2. Balancing twin pairs in arithmetic progressions

A prime belongs to at most one twin pair with lower member at least 5. Otherwise three numbers $p,p+2,p+4$ exceeding 3 would all be prime, contrary to reduction modulo 3. Write $\mathcal T$ for the set of such lower members. On a pair with start $p$ put

$$
w(p)=1+\varepsilon_p,\qquad w(p+2)=1-\varepsilon_p
$$

with $\varepsilon_p\in\{-1,1\}$. Put $w(3)=0$ and leave all remaining values equal to $P$. Every complete pair preserves total weight, and a prefix can cut at most one pair. This gives the count and gap assertions for any choice of signs.

The signs need two further properties. Within each band $2^k\le p<2^{k+1}$ of starts, let $W_k$ be the largest factorial at most $k$. Then $W_k\le k$, $W_k\to\infty$, and every fixed integer $q$ divides $W_k$ eventually. Within each band use the following rule separately in each residue class modulo $W_k$.

* Sort the starts in increasing order. Group consecutive entries in twos, with one singleton if necessary.
* Assign the two starts in each group opposite signs in a uniformly random order. Give a singleton an independent fair sign. Use independent choices across all groups and bands.

A group controls at most four prime weights. The balancing is by residue class of the **start**, separate from the transfer of weight between the two members of one twin pair.

## 3. Continuation and the zero sets

Write $\delta_p=w(p)-1$ on primes. For every fixed $q$ and every function $f$ of period $q$ with $|f|\le1$,

$$
\sum_{p\le X}\delta_p f(p)=O_q(1+\log^2 X). \tag{3}
$$

In a band with $q\mid W_k$, the signs of the starts in each class sum to at most 1 in absolute value on every prefix. For $f(p)$ the cutoff is $p\le X$, and for $f(p+2)$ it is $p\le X-2$. Each value of $f$ is constant in the corresponding class. This costs at most $2W_k$ in that band. Sum $W_k\le k$ and absorb the finitely many initial bands and the change at 3. The estimate is uniform over such $f$ and deterministic.

For $\Re s>1$, expand the logarithm of the quotient by the absolutely convergent Euler products. This gives

$$
G_\chi(s)=\sum_{r\ge1}\frac1r\sum_p\delta_p\chi(p)^r p^{-rs}. \tag{4}
$$

For each fixed $r$, (3) and partial summation give locally uniform convergence of the inner sum in $\Re s>0$. On a compact subset with $\Re s\ge\eta>0$, the tail with $r\eta\ge 2$ is absolutely and uniformly summable, by comparison with $\sum_{p}\sum_{r\eta\ge2}p^{-r\eta}$. Thus (4) is holomorphic throughout the open half-plane. Multiply its exponential by the classical continuation of [the Dirichlet L-function](https://dlmf.nist.gov/25.15). The exponential has no zeros or poles. This proves equality of the zero and pole sets with multiplicity for **every** choice of the group signs. No logarithm of a function across its zeros is being taken.

## 4. Uniform control on and to the right of the critical line

This part uses the random choices. Let

$$
\ell_p(s,\chi)=\sum_{r\ge1}\frac{\chi(p)^r}{r p^{rs}} .
$$

Apart from $-\ell_3$, (4) is the sum over starts of $\varepsilon_p(\ell_p-\ell_{p+2})$. The pairing is valid by (3), with at most one incomplete twin pair at a cutoff, of size tending to zero. Group the bands into blocks $U\le k<2U$ with $U=2^j$, $j\ge1$. Write $B_j(s,\chi)$ for the contribution of one block, using the entire pair for each start. This is a finite sum of independent fair signs times deterministic coefficients $a_g(s,\chi)$ indexed by the groups $g$ of Section 2.

For $\Re s\ge1/2$, the geometric series gives $|\ell_p|\ll p^{-1/2}$ and $|\ell_p'|\ll(\log p)p^{-1/2}$. Each group contains at most two starts and each of their logarithms is $O(U)$. The [classical upper-bound sieve](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/selberg%20sieve%20twin%20primes.pdf) gives $T(x)\ll x/\log^2 x$. In each individual band the reciprocal sum of its starts is therefore $O(k^{-2})$. Consequently, uniformly in the character,

$$
\sum_g |a_g(s,\chi)|^2\ll U^{-1},\qquad
\sum_g |a_g(s,\chi)-a_g(z,\chi)|^2
\ll U^{-1}\min\{1,U^2|s-z|^2\}. \tag{5}
$$

Here the segment from $s$ to $z$ lies in the same half-plane. The second estimate uses the derivative bound for short segments and the first estimate otherwise.

We give the uniformity argument because pointwise bounds alone would not establish (1). A sum of independent fair signs with complex coefficients of squared norm $V$ exceeds $u\sqrt V$ in modulus with probability at most $4\exp(-u^2/4)$. This follows from $\cosh x\le e^{x^2/2}$ applied separately to real and imaginary parts. Zero variance means that the sum vanishes.

Take $Y=2^l$, $l\ge1$. For $q\le Y$ there are at most $Y^2$ characters in total. In $1/2\le\sigma\le2$, $|t|\le Y$, use nested rectangular grids of mesh $1/(U2^m)$ for $m=0,1,\ldots$. There are $O(YU^2 4^m)$ points per grid. Every point on level $m\ge1$ has a parent on level $m-1$ at distance $O(1/(U2^m))$.

Apply the sign estimate and (5) on the initial grid and to every subsequent difference from a parent. The thresholds at level $m$ are

$$
C U^{-1/2}2^{-m}\sqrt{1+j+l+m}.
$$

For sufficiently large absolute $C$, the union bounds over characters and grid points are summable over $j,l,m$, since the prefactor is $O(Y^3 U^2 4^m)$ and the tail is exponentially small in $C^2(1+j+l+m)$. By Borel–Cantelli, almost surely a finite random enlargement of $C$ handles all levels. Summing along parent chains and using continuity of the finite sums gives

$$
\sup_{q\le Y,\ \chi\bmod q,\ 1/2\le\sigma\le2,\ |t|\le Y}
|B_j(\sigma+it,\chi)|\ll 2^{-j/2}\sqrt{1+j+l}.
$$

Sum over $j$ and take $Y$ the least dyadic number at least $\max(2,q,|t|)$. The correction at 3 is bounded. For $\sigma\ge2$ use absolute convergence directly. This proves (1).

## 5. Individual waves and higher correlations

Fix $H$ and write $h_*=\max H$, $r=|H|$. For sufficiently large $n$, two distinct sites of $n+H$ cannot use the same random sign. The two endpoints of a single twin pair would have distance 2. Endpoints from different starts in the same sign group are separated by at least $W_k-2$, eventually greater than $h_*$. The finitely many early products may fail this test and contribute $O_H(1)$ to the bias of any sum in (2). Every other product has expectation $\prod_{h\in H}P(n+h)$ by independence and the mean of each weight.

For fixed $X,d,b,\alpha,t$, at most $O_H(\min\{1+T(X),1+X/d\})$ coins occur in (2). Indeed a coin must supply one of the sites of an allowed translate. Changing a coin changes at most $4r$ terms, each by at most $2^r$ in absolute value. Apply the [bounded differences inequality](https://web.stanford.edu/class/stats300b/Slides/06-concentration.pdf) to both real and imaginary parts. At a large enough constant times the square-root expression in (2), the probability of failure is smaller than any prescribed inverse power of $X$.

For integer $X$, take grids in $\alpha$ modulo 1 and $t$ in the specified interval at spacing at most $X^{-4}$. The number of tests, including all residues and moduli, is polynomial in $X$ for fixed $A$. The derivatives of the sums with respect to the two parameters have bounds $O_H(X^2)$ and $O_H(X\log X)$ respectively, so interpolation costs $O_H(1)$. Choose the tail exponent to make the union bound summable over $X$. Borel–Cantelli and the countable intersection over finite $H$ and positive integer $A$ give (2) on a probability-one event, which also intersects the event of Section 4. For real $X$, round the summation limit down and increase the fixed exponent for the frequency range by one. Thus one sequence has all the claimed properties.

For instance, summing the maximal progression errors for $d\le X^{1-\epsilon}$ gives $O_{H,A,\epsilon}(X^{1-\epsilon/2}\sqrt{\log X})$ for $0<\epsilon<1$. This compares two sequences against one another. It gives no new distribution theorem for the primes themselves.

## 6. What distinguishes the sequences?

The Fourier coefficient of $|\sum_n P(n)e(\alpha n)|^2$ at frequency 2 counts actual twin pairs in a finite interval. With $w$ in both positions this coefficient is zero. The small error in an individual wave does not force the correct coefficient after squaring.

The modification has an unavoidable cost. On $[5,X]$ any sequence vanishing on at least one member of each twin pair differs from $P$ by at least 1 at one site of every complete twin pair. Those sites are distinct. Hence the sum of squared errors is at least the number of complete pairs. Our construction pays twice that number up to an endpoint error of 1. Parseval expresses this cost exactly as the integrated squared Fourier error.

There is also a sharp analytic distinction. The untwisted product cannot satisfy the same completed functional equation as $\zeta$. Otherwise the quotient $Q=\exp G_1$ would satisfy $Q(s)=Q(1-s)$ on $0<\Re s<1$ by cancellation and continuation. Reflection would then extend it to an entire function. By (1) and reflection it would be $O((1+|s|)^{1/2})$ everywhere. Cauchy's derivative estimates make it constant, and $Q(\sigma)\to1$ as $\sigma\to+\infty$. This contradicts the missing coefficient at 3. Here $G_1$ denotes the modulus-one twist. The ordinary functional equation is given in [DLMF 25.4](https://dlmf.nist.gov/25.4).

The example permits multiplicities at individual primes and changes the functional equation. It cannot be used to conclude that RH or GRH has no bearing on the ordinary twin prime problem. It explains what would be missing from a strategy that uses only the zero locations and the displayed error bounds. The identity expressing a prime indicator as the difference of rough and rough-composite indicators is also lost if those two indicators are kept fixed.

[Finite tests](check_exact_shift.py) exercise the transfer, progression balancing, shared-sign exceptions and finite Euler factors. The analytic continuation and uniform estimates rely on the arguments above.
