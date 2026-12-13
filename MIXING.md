# Mixing for residue and size tests on the cofactor graph

Research draft, 13 December 2026. This addresses the trimmed graph of [BOUNDARY.md](BOUNDARY.md). The argument uses the actual shift 2 and is independent of the reflection identities. It proves a restricted form of the proposed set estimate subject to independent review. Section 5 explains why approximating the primes by these tests cannot finish the problem.

## 1. Statement

Keep $L=\log X$, $P=X^{\theta/4}$, marks $P<p\le P^2$ prime, $Z=X^\theta$, $H=\log2$ and $I=(X/3,2X/3]$. An oriented edge is $n=pq\in I$, $n-2=rs$, both cofactors squarefree and free of primes through $Z$. For large $X$ the two marks are unique and distinct. Delete vertices with $m_q\le\sqrt P$ as in BOUNDARY. Write $E$ for the remaining edge count, $a(U)$ for the fraction of all edge ends in $U$, and $e(U)$ for its internal edge count.

Fix any $C>0$ and sufficiently small fixed $\theta>0$. Partition the positive real line into at most $L^C$ intervals. In each interval allow an **arbitrary** subset of residue classes modulo a common integer

$$
1\le M\le X^{1-2\sqrt\theta}.
$$

Take $U$ to be the vertices passing this test. The partition, the modulus and all class choices can vary with $X$. Define a density by
$$
d_U=\frac1H\int_P^{P^2}\frac{\delta_U(X/t)}{t\log t}\,dt,
$$
where $\delta_U(x)$ is the fraction of reduced classes selected in the interval containing $x$. Use a single class for $M=1$. Define $V$ by another such test with the same modulus (different partitions allowed). Let $E(U,V)$ count oriented edges with $q\in U$, $s\in V$.

Uniformly for these tests, the proposed estimates are

$$
\frac{E(U,V)}{E}=(1+O(\epsilon_\theta))d_U d_V+o_{\theta,C}(1),\qquad
a(U)=(1+O(\epsilon_\theta))d_U+o_{\theta,C}(1),\tag{1}
$$

where $\epsilon_\theta\to0$ as $\theta\downarrow0$. In particular, at fixed small $\theta$ and for all sufficiently large $X$, $e(U)\ge a(U)^2 E/2$ whenever $a(U)\ge e^\gamma\theta/2$. Also any two-coloring given by such a test has at least $(1/2-O(\epsilon_\theta)-o_{\theta,C}(1))E$ same-color edges, by applying (1) to each color. No claim is made for arbitrary colorings.

## 2. A local estimate that uses the shift

Write $G=(\mathbb Z/M\mathbb Z)^\times$, $\mathcal R=\{x\bmod M:x,x-2\in G\}$. Define
$$
K(\chi,\psi)=\mathbb E_{x\in\mathcal R}\chi(x)\psi(x-2).
$$
For characters modulo $M$ of conductors $d,e$ we have
$$
|K(\chi,\psi)|\ll \operatorname{lcm}(d,e)^{-1/3}. \tag{2}
$$

Proof. Factor by CRT. A local factor at $\ell$ with maximum conductor exponent $k>0$ reduces to modulus $m=\ell^k$ since lifts have constant multiplicity. If $k=1$ then $\ell$ is odd. With only one nonprincipal character the unnormalized sum has absolute value 1 by deleting one unit. With both nonprincipal it is at most $\sqrt\ell$ by the Jacobi sum formula or the Gauss calculation below. Divide by $\ell-2$.

For $k\ge2$ and unequal exponents, sum over the lifts modulo $\ell^k$ of each allowed class modulo $\ell^{k-1}$. The primitive character sums to zero on those lifts and the other is constant. For equal exponents both characters are primitive. Extend by zero on nonunits. Their [finite Fourier transforms](https://homepage.univie.ac.at/Dietrich.Burde/papers/burde_81_annt_course.pdf) are conjugate characters times Gauss sums of magnitude $\sqrt m$. By Fourier inversion the unnormalized correlation has magnitude
$$
\left|\sum_{t\bmod m}^{*}\overline{\chi\psi}(t)\exp(2\pi i\,2t/m)\right|.
$$
A sign change in the additive frequency has no effect on the magnitude. For a character induced from conductor $f>1$, grouping lifts makes this zero unless $m/f$ divides 2. In the remaining case the bound is $(m/f)\sqrt f\le\sqrt{m\gcd(2,m)}$. For a principal product the sum is a Ramanujan sum, with the same bound (for $m=4$ its magnitude is 2). Divide by $m(1-2/\ell)$ for odd primes or $m/2$ at 2. These estimates imply a local bound $C_0 m^{-1/2}$ for an absolute $C_0$, as well as the trivial bound 1. Absorb $C_0$ into $m^{1/6}$ for large prime powers, leaving only finitely many possible exceptional primes. This proves (2).

For later use the bilinear form on functions on $G$ has norm $O(\log L)$ in the uniform probability $L^2(G)$ norm. Indeed each marginal on $\mathcal R$ has density at most $|G|/|\mathcal R|$ relative to uniform units. This ratio is $\prod_{2<\ell\mid M}(\ell-1)/(\ell-2)\ll\log L$ by Mertens through $L$ and the bound $O(L/\log L)$ on larger prime divisors. Apply Cauchy–Schwarz.

## 3. Why averaging the marks helps even when M is much larger

For a subinterval $J\subset(P,P^2]$ put
$$
b_J(\chi)=H^{-1}\sum_{p\in J,\ (p,M)=1}\chi(p)/p.
$$

Choose a fixed integer $k>4/\theta$. Orthogonality gives
$$
\sum_{\chi\bmod M}|b_J(\chi)|^{2k}\ll_\theta L. \tag{3}
$$

Indeed the $k$-fold multiplicative convolution of these positive mark weights has bounded total mass. The mass at one unit class is bounded by $k! H^{-k}$ times the reciprocal sum of integers in that class between $P^k$ and $P^{2k}$, since each prime product has at most $k!$ orderings. This is $O_\theta(L/M)$ since $P^k>X\ge M$. Multiply the squared-mass sum by $\varphi(M)$ to get (3).

For fixed real $n\in I$, split marks into intervals $J$ according to the interval of $n/p$ in the first test. Write $U_J\subset G$ for its selected classes. Put
$$
F_n(x)=\frac1H\sum_J\sum_{p\in J,(p,M)=1}\frac{\mathbf1_{U_J}(x/p)}p,
$$
with division in $G$. Define $G_{n-2}$ similarly for the second test. We claim uniformly
$$
\mathbb E_{x\in\mathcal R}F_n(x)G_{n-2}(x-2)=d_Ud_V+o_{\theta,C}(1). \tag{4}
$$

In the character expansion each interval multiplies the test coefficients by $b_J(\bar\chi)$. Keep the principal character and the characters where some interval on either side has $|b_J|>L^{-C-3}$. By (3) there are at most $O_{\theta,C}(L^B)$ retained characters for $B=C+1+2k(C+3)$. The discarded part of each function has $L^2$ norm at most $L^{-3}$ by Parseval on each indicator and the triangle inequality. The full functions have bounded supremum, hence by the bilinear norm in §2 this discarding costs $o(1)$.

For any fixed $D$, the [Siegel–Walfisz theorem](https://ford126.web.illinois.edu/sieve_notes_large_sieve.pdf) and partial summation give arbitrary log savings for nonprincipal characters of conductor at most $L^D$, uniformly in $J$. Primes dividing $M$ cost at most $O(L/P)$ extra. Thus for $D=6B+12$ every retained nonprincipal character has larger conductor for sufficiently large $X$. By (2), all terms except principal times principal contribute $O_{\theta,C}(L^{2B-D/3})$. This proof does not assume equidistribution of the marks modulo the full $M$.

Finally the principal coefficient is $H^{-1}\int_P^{P^2}\delta_U(n/t)\,dt/(t\log t)+o(1)$ by the prime number theorem with log savings on each interval. Changing $n$ to $X$ costs $O_\theta(1/L)$ **for the whole integral**, by a change of variable. In log coordinates the density $1/v$ on $[\log P,2\log P]$ is translated by a bounded amount, with $L^1$ change $O(1/\log P)$. This argument does not charge one error per boundary. The same holds on the other side and proves (4).

## 4. Counting the actual edges

It suffices to work before trimming since $O(X/\sqrt P)$ edges are deleted. Ignore marks dividing $M$ and endpoints with cofactor not coprime to $M$. Every discarded edge has $n$ or $n-2$ divisible by some prime dividing $M$ above $P$, so the number is $O(XL/P+L)$ by mark uniqueness. Dropping the squarefree condition on rough cofactors costs $O(X/Z)$ as in BOUNDARY.

For distinct remaining marks $p,r$ fix $x\in\mathcal R$ and count
$$
n\equiv0\bmod p,\quad n\equiv2\bmod r,\quad n\equiv x\bmod M.
$$
There is a single progression. Subdivide $I$ at the test boundaries for $n/p$ and $(n-2)/r$, costing $O(L^C)$ intervals per mark pair. For an interval of length $Y$ the unsifted mass is $Y/(prM)$. The selected residue classes of the cofactors are exactly $x/p$ and $(x-2)/r$ modulo $M$.

Sieve the cofactors through $Z$ at level $X^{\sqrt\theta}$. Outside $M$ the densities are $2/\ell$ at odd primes except $1/p,1/r$ at the marks and $1/2$ at 2. Primes dividing $M$ have already been dealt with. The dimension-two product condition is uniform because omitting factors decreases the inverse partial products. Let
$$
V_2(Z)=\tfrac12\prod_{2<\ell\le Z}(1-2/\ell).
$$
The remaining sieve product is $(1+o_\theta(1))V_2(Z) M/|\mathcal R|$. Indeed the mark corrections are $1+O(1/P)$ and primes of $M$ above $Z$ contribute $1+O_\theta(1/Z)$. By the [fundamental lemma, Ford Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf), the relative main-term error is bounded by $\epsilon_\theta\to0$ as the sieve parameter $1/\sqrt\theta$ grows. All lower and upper estimates here apply to nonnegative counts.

The sum of absolute CRT errors is
$$
\ll P^4 M L^C X^{\sqrt\theta}L
\le X^{1-\sqrt\theta+\theta} L^{C+1}=o_{\theta,C}(X/L^2),
$$
using at most $2^{\omega(d)}$ classes per squarefree sieve divisor $d$. This allowance is why a single common modulus appears in the theorem. In the main term only, reinsert the diagonal $p=r$ at reciprocal cost $O(1/P)$. Summation and integration now give the main term
$$
H^2 V_2(Z)\int_I\mathbb E_{x\in\mathcal R}F_n(x)G_{n-2}(x-2)\,dn,
$$
up to the stated relative and additive errors. By (4) and the same formula with both tests full, $E\asymp_\theta X/L^2$ and (1) follows. Taking one test full in each orientation gives the degree formula.

## 5. A limitation: prime vertices are sparse inside every test

Let $\mathcal P$ be the prime vertices. For the same class of tests,
$$
a(U\cap\mathcal P)\ll\sqrt\theta\, a(U)+o_{\theta,C}(1), \tag{5}
$$
with absolute implied constant. For a prime first endpoint continue sieving $q=n/p$ alone from $Z$ through $X^{\sqrt\theta/2}$, keeping the same level. Such a prime exceeds the new limit. The additional product contributes $O(\sqrt\theta)$ by Mertens (the ratio of the two log cutoffs is $2\sqrt\theta$). Primes of $M$ omitted in this extra range cost $1+o_\theta(1)$. The dimension-two **upper** sieve with parameter 2 has a bounded absolute constant by [Ford's upper-bound sieve, Theorem 2.4](https://ford126.web.illinois.edu/sieve2023.pdf). The CRT errors have the same bound as before. Repeat in the other orientation and use (1).

Thus every structured $U$ of degree mass $O(\theta)$ contains at most $O(\theta^{3/2})+o_{\theta,C}(1)$ prime degree mass. In contrast [BOUNDARY §4](BOUNDARY.md) gives $a(\mathcal P)\asymp\theta$ in the iterated limit. More strongly,
$$
a(U\mathbin{\triangle}\mathcal P)
=a(\mathcal P)+a(U)-2a(U\cap\mathcal P)
\ge a(\mathcal P)+(1-O(\sqrt\theta))a(U)-o_{\theta,C}(1).
$$
For sufficiently small fixed $\theta$, even the empty test is asymptotically as good as any test here in degree-weighted symmetric difference. Consequently no direct approximation of the prime indicator by these sets can close the argument. The theorem rules out obstructions described by one such residue and size test. It cannot be applied to a general function of the full prime factorization.

Run `python check_mixing.py` with NumPy for finite local checks and a mark-averaging example. Its matrix uses independent marks, with replacement, as in the main term of §4. It is not an enumeration of prime pairs or a proof of the estimates.
