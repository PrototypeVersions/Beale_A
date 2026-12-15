# A common signed sum for twin primes and binary Goldbach

**Result and limitation.** A small-divisor calculation gives the full predicted main term in a weighted count for either problem. The entire remaining term is a signed sum over composite integers with no small prime factors. The lower bound needed for that sum remains open. This is a reduction, with no claim of priority.

**Twin prime follow-up.** [Long arithmetic progressions](TWIN_LONG.md) changes the cutoffs for shift 2 and gives a proposed reduction to signed sums with growing coefficients and a power-length interval before sieving. The required lower bound is still open.

**Follow-up for both problems.** [The symmetric split](SYMMETRIC_PAIRS.md) expands both sides, handles a range around the square root by a trilinear estimate, and computes the scale of the remaining signed average. Section 7 states the missing one-sided bound. [Finite checks](check_symmetric.py) test the identities separately for twins and Goldbach.

**Composite counts.** [Composite correlations](COMPOSITE_BANDS.md) gives a separate sieve argument and four sufficient inequalities. Two count only composites. The constants have [directed numerical checks](check_composite_bands.py). The sufficient bounds remain open and the analytic argument needs independent review.

**Fixed gap of two.** [A sharper composite criterion](FIXED_GAP.md) uses the fixed residue to narrow the interval allowed by zero prime mass. At the same cutoff the proposed lower bound for composite pairs is now 91.32% of the reference value, and 92.3% would suffice. [The parity test](PARITY_TEST.md) gives a model inside the interval with no prime pairs even though the ordinary Liouville correlation cancels. It relaxes the exact gap. [Numerical and finite checks](check_fixed_gap.py) accompany both notes. The analytic arguments still need independent review.

**Tests using the exact shift.** [Weighted primes and Dirichlet zeros](EXACT_SHIFT.md) constructs a sequence on the actual primes with no two positive weights at distance two. Its Euler products preserve the corresponding twisted zero sets on the right half-plane. The multiplicities change and the original functional equation fails. [Finite checks](check_exact_shift.py) test the construction.

**Limits of subtracting long prime pairs.** [A bound for the sieve score](GAP_OBSTRUCTION.md) studies a proposed extension of Allahyar and Yianni's criterion. Within the specified class of profiles and costs, it cannot yield a target at most 28 for any admissible tuple, or at most 30 for their 39 offsets. This leaves the paper's conditional bound of 180 untouched. The [certificate checker](check_gap_obstruction.py) verifies the graph inequalities and can read the authors' archived price table. Both new arguments require independent review.

**Large prime factor.** [Two shifted-prime tests](LARGE_FACTOR.md) isolate products of two or three primes and an average over growing multipliers. The note explains why the same subtraction stalls for semiprimes alone. [Directed checks](check_large_factor.py) cover the constants and finite identity. Both sufficient bounds remain open.

**Spectral estimate for twins.** [A larger cancellation region](SPECTRAL.md) applies Pascadi’s preprint to the symmetric split. The remaining signed bound is open. [Exact checks](check_spectral.py) verify the exponent calculations.

**Möbius coefficients.** [The determinant-two calculation](MOBIUS.md) uses the factorization of the larger divisor coefficient to go beyond the previous spectral range. [Exact checks](check_mobius.py) test the algebra. The complementary lower bound remains open.

**Both divisors.** [Paired factor selection](PAIRED.md) removes additional terms beyond the uniform region by counting prime factors on either side. [Integer checks](check_paired.py) certify the numerical lower bound. The remaining signed estimate is open.

**Grouped factors.** [A further disjoint selection](GROUPED.md) uses two smaller primes and complementary factors. [Integer checks](check_grouped.py) cover the overlap calculation and weight bounds. The signed lower bound remains open.

**Reflected divisor sum.** [An even-factor composite correlation](REFLECTION.md) uses a different weight with exact cancellation on odd-factor squarefree composites. [Exact checks](check_reflection.py) test the formulas. The required positive lower bound is open.

**Fixed factor counts.** [Removing the lower cutoff at fixed counts](FIXED_COUNTS.md) combines the two unrefereed papers and gives a conditional tail budget. The strict deficit in the shifted sum remains open. [Checker](check_fixed_counts.py).

## 1. Statement

Let $X$ tend to infinity through even integers and put $I=(X/3,2X/3]$. For $h=2$ use $p(m)=m-2$, and for $h=X$ use $p(m)=X-m$. Let $b(m)=\log p(m)$ when $p(m)$ is prime and 0 otherwise. All logarithms are natural. Take

$$
L=\log X,\quad B=\log L,\quad z=X^{1/B^2},\quad
Q=\prod_{\ell\le z}\ell,\quad D=X^{1/2-25/B}.
$$

Products indexed by $\ell$ run over primes. These are asymptotic parameters, in particular $D>z$ only for sufficiently large $X$. Define the positive singular series and a signed sum by

$$
S(h)=2\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\substack{\ell\mid h\\\ell>2}}\frac{\ell-1}{\ell-2},
$$

$$
T_h(X)=\sum_{\substack{kd\in I,\ (kd,Q)=1\\d>D,\ k>1}}\mu(d)(\log k)b(kd).
$$

**Proposition.** Uniformly for the two choices of $h$,

$$
\sum_{\substack{m\in I\\m\ \mathrm{prime}}}(\log m)b(m)
=\frac X3 S(h)+T_h(X)+o(X). \tag{1}
$$

Both $k$ and $d$ exceed $z$ in the sum. In particular every $kd$ there is composite. A **sufficient unproved estimate** for some fixed $\delta>0$ is

$$
T_h(X)\ge -(1-\delta)\frac X3 S(h).
$$

The singular series is bounded below by an absolute positive constant. Thus for twins the estimate would suffice along any unbounded sequence of even $X$, since the intervals escape to infinity. For binary Goldbach it would suffice for every sufficiently large even $X$, with a separate verification up to the threshold. The estimate asks for many centrally located representations, which is stronger than mere existence.

We may also assume $kd$ squarefree up to $o(X)$. Any repeated prime $\ell$ exceeds $z$. The weight of $m$ in absolute value is at most $L^2\tau(m)$, where $\tau$ counts divisors. Since $\tau(\ell^2 a)\le3\tau(a)$ and $\sum_{a\le y}\tau(a)\ll y\log(2y)$, repetitions cost $O(XL^3/z)=o(X)$. This leaves between 2 and $B^2$ prime factors per composite. The sign is the parity of the number assigned to $d$.

## 2. Divisor split and truncation

Replace the prime weight on $m$ in (1) by $\Lambda(m)$ and impose $(m,Q)=1$. All primes in $I$ exceed $z$, and higher powers cost $O(\sqrt X L^3)$. Split

$$
\Lambda(m)=\sum_{d\mid m}\mu(d)\log(m/d)
$$

at $D$. The part $d>D$ is exactly $T_h(X)$ since $k=1$ contributes zero. In the remaining sum retain $(d,Q)=1$. Expand the restriction on $m$ by inclusion-exclusion with $e\mid Q$, truncated at $r=\lceil20B\rceil$ prime factors.

The alternating binomial identity bounds the pointwise error by the number of divisors of $(m,Q)$ with exactly $r+1$ prime factors. As $(d,e)=1$, any simultaneous multiple is a multiple of $de$. Summing with $b(m)\log(m/d)\le L^2$ and $\sum_{d\le D}1/d\ll L$ bounds the error by

$$
O\left(XL^3\frac{(B+O(1))^{r+1}}{(r+1)!}\right)=o(X).
$$

Here $\sum_{\ell\le z}1/\ell\le B+O(1)$ and Stirling's estimate gives a saving more than sufficient for the factor $L^3$.

## 3. The progressions

For retained terms $de\le Dz^r\le X^{1/2-4/B}$ eventually. A nonzero contribution requires $(de,h)=1$ since $p(m)>de$ and $de\mid m$. For these coprime choices $p(m)$ runs in a reduced class modulo $de$. Each modulus has at most one decomposition, since $e$ is exactly its part on primes up to $z$.

Apply the [maximal Bombieri–Vinogradov theorem](https://kskedlaya.org/18.785/bombieri.pdf) to the prime weight $b$. The modulus range lies below $\sqrt X/L^A$ eventually for every fixed $A$. One may use the version for the Chebyshev prime sum with prime powers removed, since the per-modulus cost $O(\sqrt X L^2)$ summed up to $X^{1/2-4/B}$ still beats every fixed power of $L$. Partial summation with $\log(m/d)$ costs $O(L)$, also on the reversed interval for $h=X$. The total error is $o(X)$.

Restore the full $e$ sum in the main term by the same factorial estimate, with $\sum_{\ell\le z}1/(\ell-1)\le B+O(1)$. Its tail beyond $r$ is bounded by a geometric series with ratio below $1/10$ for large $X$. The squarefree $d$ sum of $1/\varphi(d)$ up to $D$ is $O(L)$ by the Euler product. With $J=hQ$ the resulting main term is

$$
\prod_{\substack{\ell\mid Q\\\ell\nmid h}}\left(1-\frac1{\ell-1}\right)
\int_I\sum_{\substack{d\le D\\(d,J)=1}}\frac{\mu(d)}{\varphi(d)}\log(t/d)\,dt.
$$

## 4. Uniform evaluation of the main term

For $\Re s>0$ the series with coefficients $\mu(d)/\varphi(d)$ restricted to $(d,J)=1$ is $G_J(s)/\zeta(1+s)$. Its numerator has Euler factors

$$
G_{J,\ell}(s)=\begin{cases}
(1-\ell^{-1-s})^{-1} & \ell\mid J,\\
(1-\ell^{-s}/(\ell-1))/(1-\ell^{-1-s}) & \ell\nmid J.
\end{cases}
$$

Write $g(a)$ for the Dirichlet coefficients of $G_J$. At $\eta=1/\log z$ one has $\sum_a |g(a)|a^\eta\ll L^C$ for an absolute constant $C$. Indeed, the factors off $J$ contribute $1+O(\ell^{-2+\eta})$ in absolute sum, by expanding the local quotient. Those up to $z$ cost $\exp(O(B))$ since $\ell^\eta\le e$. At most $B^2$ primes above $z$ divide $h$, each costing $1+O(1/z)$.

Convolve $g(a)$ with $\mu(b)/b$. In the integrand the part $a>\sqrt D$ costs $O(L^{C+2}D^{-\eta/2})=o(1)$, since $\eta\log D=B^2/2-25B$. For $a\le\sqrt D$ the classical prime number theorem bound $\sum_{b\le y}\mu(b)\ll_A y/(\log y)^A$ for arbitrary fixed $A$ and partial summation give, uniformly for $y\ge\sqrt D$,

$$
\sum_{b\le y}\frac{\mu(b)}b=O_A(L^{-A}),\qquad
\sum_{b\le y}\frac{\mu(b)\log b}{b}=-1+O_A(L^{-A}).
$$

The main terms follow from the simple zero of $1/\zeta(1+s)$ at 0 with derivative 1. Choose $y=D/a$ and $A>C+3$. Splitting $\log(t/(ab))=\log(t/a)-\log b$ therefore gives $G_J(0)+o(1)$ for the integrand, uniformly in $t$ and in both choices of $h$.

At $\ell\mid Q$ with $\ell\nmid h$ the local factor combines with the prefactor to give $1-1/(\ell-1)^2$. The same factor already holds off $J$. At $\ell\mid h$ the factor is $\ell/(\ell-1)$, including 2 at $\ell=2$. The prefactor is bounded by 1. This proves (1) since $|I|=X/3$. $\square$

## 5. Where the reported results enter the investigation

* The [reported two-point Chowla result](https://github.com/openai/math/tree/main/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026) concerns fixed affine forms. Here $k$ grows, the shifted product is required to be prime, and the variables have no small factors. The estimate needed after summing over $k$ does not come directly from the stated fixed-form bound.
* The [reported Poisson–Dirichlet result](https://github.com/openai/math/tree/main/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026) describes factors of $p-1$ for prime $p$. Its Theorem 3.1 uses a weight requiring at least one prime divisor in each of several bands below $\exp(2L^{0.2})$. Those bands all lie below $z$ eventually. If that weight were put on our rough composite $kd$, it would be identically zero. Also, the shifts differ. The argument would need a way to treat the unmarked integers.
* [Extended RH](https://github.com/openai/math/blob/main/lean/docs/384.md) provides access to individual prime progression bounds via Dirichlet GRH. Even an error of size $\sqrt X$ per modulus, summed absolutely up to $X/z$, would give a budget of order $X^{3/2}/z$ before logarithmic factors. This is too large. This observation only diagnoses the direct summation strategy.

A different argument using one of these hypotheses could still succeed. No logical nonimplication has been shown.
