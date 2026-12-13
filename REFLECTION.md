# Reflecting the divisor sum at the square root

13 December 2026. Proposed reduction for the integer shift two. The analytic argument needs independent review. This changes the weight, so the percentages in [GROUPED.md](GROUPED.md) do not apply here.

## 1. Statement

Use $I=(X/3,2X/3]$, $L=\log X$, $S=2\prod_{p>2}(1-(p-1)^{-2})$. Take $\delta>0$ sufficiently small and fixed, $\theta=\delta^{5/4}$, $z=X^\theta$. Write $R(n)$ for the indicator that all prime factors exceed $z$. Define
$$
P(n)=\mathbf1_{n\ {\rm prime}}\log n,\qquad
W(n)=\sum_{d\mid n}\mu(d)(\log n-2\log d)_+.
$$
Here $x_+=\max(x,0)$. Put $E(n)=W(n)$ on rough squarefree composites with an even number of prime factors and zero elsewhere. The claim is
$$
\boxed{\quad \sum_{m\in I}P(m)P(m-2)
=\sum_{m\in I}E(m)E(m-2)+O(X\delta^{1/2})+o_\delta(X).\quad} \tag{1}
$$
The big-oh constant is absolute. Take $X$ to infinity first. A positive lower bound $cX$ for the right-hand correlation on an unbounded sequence for each of arbitrarily small fixed $\delta$, with the same $c>0$, would prove infinitely many twin primes. No such bound is established.

### Exact support

For squarefree $n>1$ pair $d$ with $n/d$ in the full linear sum. This gives
$$
(1-\mu(n))W(n)=\sum_{d\mid n}\mu(d)(\log n-2\log d)=2\Lambda(n).
$$
Thus odd counts greater than one vanish. If $n=pq$ with primes $p<q$, then $W(n)=2\log p$. For squarefree $n$ with at least three factors and largest prime above $\sqrt n$, precisely the divisors of the complementary product lie below $\sqrt n$. Both their constant and linear Möbius sums vanish. In particular the higher-factor terms in (1) are supported only on integers with all factors below the square root.

For four distinct prime factors with ordered logarithms $a\le b\le c\le d$ and total $T$, the weight is
$$
-2\max(0,\min(2a,T-2d)).
$$
Indeed for $2d<T$ the constant and singletons contribute $-T$, and the complementary pairs contribute $T-2(a+b),T-2(a+c),|T-2(a+d)|$. For $2d>T$ use the preceding vanishing. In particular one cannot discard all the higher-factor terms to get a lower bound.

## 2. Three correlations

Write $[A,B]=\sum_{m\in I}A(m)B(m-2)$ and $F=RW$. We prove
$$
[F,P],\ [P,F]=2SX/3+O(X\delta^{1/2})+o_\delta(X),
\qquad [F,F]=4SX/3+O(X\delta^{1/2})+o_\delta(X). \tag{2}
$$
Each mixed bracket has the displayed estimate. Since $F=P+E$ except on rough nonsquarefree arguments, (1) follows by expanding $[F-P,F-P]$. The exceptions cost $o_\delta(X)$: there are $O(X/z)$ arguments divisible by a prime square above $z$ and all weights are $O_\delta(L)$ since there are at most $1/\theta$ prime factors on the support.

For computing (2) replace $W$ on rough arguments by
$$
L\sum_{d\mid n,\ d\le\sqrt X} \mu(d)f(t_d),\qquad
t_d=\log d/L,\qquad f(t)=1-2t.
$$
The pointwise change is $O_\delta(1)$ by the Lipschitz property of the positive part. A dimension-two upper sieve for $m(m-2)$ through $z$ gives $O_\delta(X/L^2)$ rough pairs, so this change costs $o_\delta(X)$. This approximation is used only for averages. The exact reflection above uses $\log n$.

For $B(d)=d$ or $\varphi(d)$ let $H_B=\sum_{d\le\sqrt X}R(d)\mu(d)f(t_d)/B(d)$. By [the harmonic calculation, Section 2](TWIN_LONG.md),
$$
H_B=2e^\gamma\theta+O_N(\theta^N)+o_\delta(1)
$$
for every fixed $N$. In fact the limiting signed cumulative mass is $\rho(t/\theta)$, so integration by parts gives $2\int_0^{1/2}\rho(t/\theta)\,dt$. Use factorial decay and $\int_0^\infty\rho=e^\gamma$. The absolute harmonic sum is $O(1/\theta)+o_\delta(1)$.

### Mixed brackets

Use [the fixed-residue calculation, Sections 2–3](TWIN_LONG.md) with the upper limit now $\sqrt X$. For clarity, call a squarefree rough $d$ exceptional if $X^{1/2-\delta}<d\le\sqrt X$ and its part supported on primes through $X^{1/40}$ is at most $X^{6\delta}$. Their reciprocal mass is $O(\delta^2/\theta)+o_\delta(1)$ by (3) there. The new weight is at most $2\delta$ throughout this strip.

For exceptional $d$ write the rough argument as $dk$. We need $k$ rough and $dk\pm2$ prime. Sieve $k$ against both forbidden classes through $z$ on an interval of length $X/(3d)$. There is one forbidden class at 2 and two at every odd prime through $z$, since $R(d)=1$. The upper sieve at level $X^{1/5}$ gives
$$
\ll X/(d\theta^2 L^2)+O(X^{1/5}L)
$$
by counting at most $2^{\omega(e)}$ classes per squarefree sieve divisor $e$. **This bound alone would lose one power of $\theta$.** Instead continue sieving $dk\pm2$ alone from $z$ to $X^{1/100}$. At primes dividing $d$ in this extra range there is no forbidden class. The omitted Euler factors cost $1+o_\delta(1)$ uniformly because $d$ has at most $1/\theta$ prime factors, all above $z$. The dimension-two upper sieve at the same level therefore gives $\ll X/(d\theta L^2)+O(X^{1/5}L)$. After weighting, the exceptional cost is $O(X\delta^3/\theta^2)+o_\delta(X)$, also sufficient for restoring these terms in the main sum.

For the other $d$ sieve the shifted prime at level $X^{\delta/2}$, sifting only by odd primes through $z$ with densities $1/(p-1)$. Use upper and lower bounds before multiplication by the signed coefficients. As in TWIN_LONG, each modulus $de$ occurs once. Below $d=X^{1/2-\delta}$ apply Bombieri–Vinogradov. Above it the small prime part supplies a divisor of $de$ in $(X^{6\delta},X^{6\delta+1/40}]$, so [Maynard, Corollary 1.2](https://arxiv.org/pdf/2006.06572#page=3) with parameters $2\delta,\delta$ applies at both endpoints with fixed residue $\pm2$. The modulus size is at most $X^{1/2+\delta/2}$ and the divisor exponents lie strictly between $5\delta$ and $\min(1/10-19\delta/5,1/2-39\delta)$. Prime logs can be replaced by $L$ at the cost already estimated. Thus each mixed main term is
$$
(X/3)L\prod_{2<p\le z}(1-1/(p-1)) H_\varphi.
$$
The fundamental lemma error is $O(X\theta^{-2}\exp(-c\delta/\theta))$ plus $o_\delta(X)$. Mertens gives the first part of (2) since $\delta^3/\theta^2=\delta^{1/2}$.

### The two divisor weights

Use a nonnegative sequence for each of the four sign choices on $\mu(d),\mu(r)$, weighted by $f(t_d)f(t_r)$. Here $d,r\le\sqrt X$ are squarefree and rough with $d\mid m,\ r\mid m-2$, hence coprime. Sieve $m(m-2)$ through $z$ at level $X^\kappa$, $\kappa=1/1000$. The density for a sieve prime is $1/2$ at 2 and $2/p$ otherwise. We justify the required sum of absolute remainders **after aggregation in each sign class**.

Smooth the interval from inside and outside with transitions of width $XL^{-100}$, with normalized derivatives of order $j$ bounded by $O_j(L^{100j})$. For a squarefree sieve divisor $h\le X^\kappa$, split its primes between $e\mid m$ and $g\mid m-2$ so $eg=h$, assigning 2 only to $e$ if present. Each split has main density $1/(drh)$ by CRT. The zero-frequency main term uses the integral of the smooth weight; its difference from $X/3$ is harmless in the final sifted main term. Apply the sieve to each smooth bound separately.

For each split use Poisson in the progression as in [Sections 4–5 of the symmetric split](SYMMETRIC_PAIRS.md). Here the moduli are $de,rg$, with frequency phase $e(2\ell\,\overline{de}/(rg))$, where $e(\cdot)$ is the additive exponential. For dyadic scales $U,V$ of the moduli we have
$$
UV\ll X^{1+\kappa},\quad \max(U,V)\ll X^{1/2+\kappa}.
$$
Integration by parts leaves $UV\gg X^{1-\kappa}$ and $1\le|\ell|\ll X^{2\kappa}$ up to arbitrary power savings. Fix each retained frequency separately. The transform at $\ell X/(de\,rg)$ separates at log-power cost by Fourier inversion on the normalized dyadic box, since all its fixed logarithmic derivatives are bounded by log powers. The coefficient sequences are supported on the required multiples of $e,g$ and have norms at most $O(\sqrt U),O(\sqrt V)$ after extracting the prefactor $X/(UV)$.

Apply [Bettin–Chandee, Theorem 1](https://arxiv.org/pdf/1502.00769) with third sequence supported at 1 and multiplier $2\ell$. The multiplier loss is bounded. Including the prefactor, the bound per block and frequency up to $X^\epsilon$ is
$$
X\left((UV)^{-3/20}(U+V)^{1/4}+(UV)^{-1/8}(U+V)^{1/8}\right).
$$
The two exponents after summing over frequencies and all $\sum_{h\le X^\kappa}2^{\omega(h)}\ll X^\kappa L$ splits are at most $39/40+3.4\kappa$ and $15/16+3.25\kappa$ before epsilon. Both are below 1. Thus even with the outside $L^2$ the remainders are $o(X)$.

The fundamental lemma now gives
$$
(X/3)L^2 V_2 H_{\rm id}^2+O(X\theta^{-4}\exp(-c\kappa/\theta))+o_\delta(X),
\quad V_2=\tfrac12\prod_{2<p\le z}(1-2/p).
$$
The coprimality restriction can be dropped in the main term with $o_\delta(X)$ loss by summing $1/p^2$ for $p>z$. We used the absolute harmonic bound for each side to price the sieve errors. The sieve applications above use [Ford, Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf) with fixed dimension at most two and Mertens product bounds. Since $L^2V_2\sim S e^{-2\gamma}/\theta^2$, this proves (2).

## 3. What remains

This argument bypasses the requirement of locating a divisor in a narrow exponent band. It does not prove that the signed even-composite correlation is positive on the scale $X$. For instance the parity model in [PARITY_TEST.md](PARITY_TEST.md) assigns no mass to a pair of rough numbers both having even factor count. The model relaxes the exact shift. A viable next estimate must use information beyond that model.

A more precise question is whether the positive contribution from two semiprimes survives the mixed terms involving four or more factors. The [finite checks](check_reflection.py) verify reflection and the signs on small inputs. They cannot verify any asymptotic estimate.

## 4. A bound on the higher-factor terms

Let $E_2$ denote the semiprime part, $H=E-E_2$. On either interval $J=I$ or $I-2$, in units of $XL/3$,
$$
\frac{3}{XL}\sum_{n\in J}E_2(n)^2
=4\int_\theta^{1/2}\frac{t}{1-t}\,dt+o_\delta(1),
\qquad
\frac{3}{XL}\sum_{n\in J}H(n)^2
\le 3-4\log2+O(\theta^2)+o_\delta(1).
$$
The limiting semiprime constant is about 0.77259 and the higher-factor upper bound about 0.22742. These are one-variable estimates only. Cauchy–Schwarz on the shifted cross term would cost order $XL$, a logarithm too large.

For the first estimate sum over the smaller prime $p$ and apply the prime number theorem to the larger prime in $J/p$, with weight $4\log^2 p$. The cutoff at equality affects only $p\asymp\sqrt X$, whose prime harmonic mass tends to zero. Prime harmonic summation gives the integral. The prime part of $W^2$ contributes $1+o(1)$ in these units.

For completeness here is a proof that the full $W^2$ contributes $2+o(1)$, allowing the square-root threshold to move with $n$. Expand the square and replace the sum over multiples of $[d,e]$ by an integral with density $1/[d,e]$. By monotonicity the total error is
$$
\ll \left(\sum_{d\le\sqrt X}\log(X/d^2)\right)^2\ll X.
$$
The integrand at $x$ is $4D(\sqrt x)$, where
$$
D(Y)=\sum_{d,e\le Y}\frac{\mu(d)\mu(e)}{[d,e]}\log(Y/d)\log(Y/e)
=\sum_{k\le Y}\frac{\mu^2(k)\varphi(k)}{k^2}
\left(\sum_{j\le Y/k,\ (j,k)=1}\frac{\mu(j)}j\log\frac{Y}{kj}\right)^2.
$$
Use $(d,e)=\sum_{k\mid d,e}\varphi(k)$ for the second equality. The inner sum equals
$$
\sum_{\substack{b\le Y/k\\p\mid b\Rightarrow p\mid k}}\frac{M(Y/(kb))}{b},
\qquad M(t)=\sum_{j\le t}\frac{\mu(j)}j\log(t/j).
$$
By the classical prime number theorem with zero-free-region error $M(t)$ is bounded and tends to one. The inner sum is thus $O(k/\varphi(k))$. For $k\le Y^{1-\epsilon}$ it equals $(1+o_\epsilon(1))k/\varphi(k)$ uniformly: split at $b=Y^{\epsilon/2}$, and bound the tail by
$Y^{-\epsilon/4}\prod_{p\mid k}(1-p^{-1/2})^{-1}=Y^{-\epsilon/4+o(1)}$
using $\sum_{p\mid k}p^{-1/2}\ll\sqrt{\log Y}$. Finally $\sum_{k\le Y}\mu^2(k)/\varphi(k)\sim\log Y$. Indeed factoring out the harmonic series leaves an absolutely summable convolution with local factors $1+(p^{-s}-p^{-2s})/(p(p-1))$ at Dirichlet variable $s$, of value one at zero. Letting $\epsilon$ decrease to zero gives $D(Y)\sim\log Y$. Subtract the disjoint prime and rough semiprime parts from the full square to obtain the bound for $H$.
