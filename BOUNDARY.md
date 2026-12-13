# Isolated edges rule out the full spectral bound

Research note, 13 December 2026. This corrects the proposed route in [OVERLAP.md](OVERLAP.md) §4. The sufficient implication there is valid, but its hypothesis fails even asymptotically. This analysis is independent of the reflection reductions. The sieve arguments are a draft for review.

## 1. Setup and conclusion

Put $L=\log X$, $P=X^{\theta/4}$, $Z=P^4$, $H=\log 2$, $I=(X/3,2X/3]$. Marks are primes in $(P,P^2]$. Take $\theta>0$ sufficiently small and fixed, then let $X$ grow. Vertices are squarefree integers $q>1$ with all factors above $Z$ and some marked multiple in $I\cup(I-2)$. An edge joins $q,s$ when $pq-rs=2$, $pq\in I$ for marks $p,r$. Use the weights and normalization

$$
m_q=\#\{p:pq\in I\cup(I-2)\},\quad
w_q=\frac{3L m_q}{HX},\quad
S=2\prod_{\ell>2}(1-(\ell-1)^{-2}),\quad B_0=\frac{SH^2X}{3L^2}.
$$

Here and below $p$ in $m_q$ runs only through marks. The graph has
$$
\gg_\theta \frac{X}{P^3 L^6}
$$
isolated two-vertex components with endpoint mark counts 1 and 2. Consequently the least Rayleigh quotient for the centered form of OVERLAP is at most $-L/(2\sqrt2 SH)$. In particular **no fixed lower bound works** for all vertex functions. Ordinary degree normalization also has eigenvalue $-1$, even on the mean-zero space.

## 2. Constructing the components

Let $p<r$ be the two least marks. By the prime number theorem both are $(1+o(1))P$. Restrict
$$
2X/3-X/(12p)<n=pq=rs+2\le 2X/3.
$$
Then $q$ has only mark $p$ and $s$ has exactly $p,r$. Indeed the next larger multiplier increases either endpoint by at least $\min(q,s)\sim 2X/(3P)$, more than the distance to the top, while $ps=(1+o(1))2X/3$ lies in the interval.

To block the other marked multiple $ps$, choose two distinct primes $\ell_-,\ell_+$ between $L$ and $L^2$ avoiding $p r (p+r)(p-r)$. They exist by the prime number theorem and are below $P$. Impose
$$
ps-2\equiv0\bmod\ell_-,\qquad ps+2\equiv0\bmod\ell_+.
$$
Neither $s$ nor $q=(rs+2)/p$ vanishes modulo these primes by the exclusions. Both alternative neighbors are impossible as marked products since they have a prime factor below the smallest mark.

The conditions $n=0\bmod p$, $n=2\bmod r$ and the two extra congruences give one progression of step $pr\ell_-\ell_+$. Its length in progression coordinates is
$$
Y=\frac{X}{12p^2r\ell_-\ell_+}\gg\frac{X}{P^3 L^4}.
$$
Sieve the two linear forms $q,s$ in this coordinate through $Z$. At 2 there is one forbidden class, at $p,r$ one each, at $\ell_\pm$ none, and at every other odd prime two distinct classes since the original difference is 2. The product is $\asymp1/\log^2 Z$ with absolute constants. At level $X^{1/3}$ the sum of residue errors is $O(X^{1/3}L)$ by $\sum_{d\le D}2^{\omega(d)}\ll D\log(2D)$. The dimension-two [fundamental lemma, Ford Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf) gives $\gg Y/\log^2 Z$ survivors since the sieve parameter $1/(3\theta)$ can be taken sufficiently large.

Discard either cofactor divisible by a prime square above $Z^2$. Even counting over the full cofactor ranges costs $O(X/(PZ))$ by summing the reciprocal squares, negligible compared with $X/(P^3 L^6)$ because $Z=P^4$. Both factors are now eligible.

For large $X$, 3 is below every mark. Since $n,n-2$ are nonzero modulo 3 we have $n\equiv1\bmod3$. Thus $n+2$ and $n-4$ cannot be marked products. The only remaining possibility for a second edge would be through $ps$, already blocked. Mark uniqueness excludes parallel representations. Each survivor therefore gives a separate isolated edge.

## 3. Why this destroys the test

For the form
$$
\mathcal Q(f)=B_0^{-1}\sum_{\{q,s\}}f(q)f(s)
-\left(\sum_q w_q f(q)\right)^2
$$
take $f(q)=1$, $f(s)=-1/\sqrt2$ on one constructed edge and zero elsewhere. The edge term is $-1/(\sqrt2 B_0)$ and the denominator $\sum w_q f(q)^2$ is $6L/(HX)$. Dropping the nonpositive centering term gives the bound in §1. Taking opposite copies on two such edges cancels the weighted mean exactly. The obstruction has dimension at least the number of constructed edges minus one even after imposing mean zero. For degree normalization, the opposite signs $1,-1$ on a single isolated edge give the claimed eigenvalue.

This is a failure of a universal spectral inequality, not evidence against prime solutions. In fact, for any $0<\delta<1$, deleting all vertices with $m_q\le P^{1-\delta}$ removes $O(X/P^\delta)=o(B_0)$ edges. There are $O(X/P)$ vertices and the degree is at most $m_q$ because at most one of $pq\pm2$ survives modulo 3 for any marked product. This deletes all the exhibited components. It does not imply expansion of the remaining graph.

## 4. An alternative target on large vertex sets

Use the graph after the deletion in §3, for example $\delta=1/2$. Write $E$ for its edge count, $e(U)$ for the count inside a vertex set $U$, and $a(U)=\sum_{q\in U}\deg(q)/(2E)$. Let $\mathcal P$ denote the prime vertices. In the order $X\to\infty$ first, then $\theta\downarrow0$, the following ratios tend to one (meaning limit superior of the absolute discrepancy tends to zero):
$$
\frac{E}{B_0 e^{-2\gamma}/\theta^2}\longrightarrow1,\qquad
\frac{a(\mathcal P)}{c_\theta e^\gamma\theta}\longrightarrow1,
\quad c_\theta=\frac1H\int_{\theta/4}^{\theta/2}\frac{dt}{t(1-t)}.
$$

For the first estimate count $n$ for fixed distinct marks $p,r$ in the progression modulo $pr$, then sieve the cofactors through $Z$. The densities are those of §2 without the extra congruences. The product is asymptotic at fixed $\theta$ to $Se^{-2\gamma}/(\theta L)^2$. The level $X^{1/3}$ CRT remainder sums to $O(P^4 X^{1/3}L)$, negligible. The mark sums give $H^2+o(1)$ by prime harmonic summation, with negligible diagonal. Squares above the cutoff cost $O(X/Z)$ by counting integers $n$ or $n-2$ divisible by such squares and using mark uniqueness on sifted pairs.

For one specified prime endpoint fix $p$ and take $q$ prime in $I/p$. Require $r\mid pq-2$ and sieve $s=(pq-2)/r$ through $Z$. The prime mass is asymptotic to $X/(3p\log(X/p))$, with main progression factor $1/(r-1)$. For odd sieve primes use density $1/(\ell-1)$ except zero at $p$ and $1/r$ at $r$ from modulus $r^2$. The product is asymptotic to $Se^{-\gamma}/(\theta L)$. The [maximal Bombieri–Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf) handles the remainders for fixed $p$ through moduli $r d\le P^2 X^{1/3}$, a fixed power below $(X/p)^{1/2}$ for small $\theta$. Multiplicity is bounded at fixed $\theta$ since $r>P$. Summing the errors over $p$ uses $\sum 1/p=O(1)$. Reversing orientation changes the residue sign and shifts endpoints by 2. Each orientation gives $B_0 c_\theta e^{-\gamma}/\theta$ up to relative errors vanishing in the iterated limit. Count edges with two prime endpoints twice as required for the degree sum. Both applications use the fundamental lemma with relative error going to zero as $\theta$ decreases. The deletion changes counts by $o(B_0)$ at fixed $\theta$.

Consequently, a sufficient **open** target is that for a fixed sufficiently small $\theta$ and arbitrarily large $X$,
$$
e(U)\ge c\,\theta^2 E\quad\text{for every }U
\text{ with }\tfrac12 e^\gamma\theta\le a(U)\le 2e^\gamma\theta
$$
for some $c>0$. Here $\theta$ must be small enough for the prime degree fraction to be in this range. Applying it to $\mathcal P$ gives $\gg_\theta X/L^2$ all-prime determinants. This condition tests only sets of the relevant degree mass and is insensitive to the exhibited small components. A mere positive fraction of same-sign edges for every two-coloring would not suffice. All those edges might lie in the much larger complementary class.

Run `python check_boundary.py` to verify example isolated edges at $X=2^{30},2^{34},2^{38}$ using $P=4,Z=256$. The examples vary $\theta$ and test the local construction only. They do not verify an asymptotic sieve estimate.
