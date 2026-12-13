# Uniform absolute tails at shift two

Research draft, 13 December 2026. This proposes a fixed-count approximation for the reflected correlation. The estimates in §§1–4 use [REFLECTED_ENERGY.md](REFLECTED_ENERGY.md) and classical distribution results. The application to prime pairs in §5 additionally depends on the analytic reduction in [REFLECTION.md](REFLECTION.md). Independent review is needed, particularly for §§2–3.

## 1. Statement

Use $I=(X/3,2X/3]$, $L=\log X$. Let $B_k$ be the reflected weight on odd squarefree integers with exactly $k$ distinct prime factors and zero elsewhere. Use even $k\ge2$ throughout. Put $E_\theta=\sum_k B_k R_{X^\theta}$, where $R_y$ requires all factors to exceed $y$. Write $[A,B]=\sum_{m\in I}A(m)B(m-2)$.

For fixed $0<\theta\le\eta<1/4$, I obtain

$$
\limsup_{X\to\infty}\frac1X
\sum_{\substack{m\in I\\ P^-(m(m-2))\le X^\eta}}
|E_\theta(m)E_\theta(m-2)|\ll\eta^{1/50}. \tag{1}
$$

Here $P^-$ denotes the least prime factor. The constant is independent of both exponents. The key is that a small least factor accompanied by **few** factors has little squared weight, whereas with **many** factors there are many divisors of the shifted integer available to an upper sieve.

In particular, the total absolute correlation divided by $X$ has bounded limit superior uniformly in fixed $\theta$. Restricting to pairs where either count exceeds $K$ gives a bound $O(e^{-K/300})$ in the same normalization. This permits choosing $K$ from an error tolerance alone. No estimate here is uniform in $X$ as $\theta$ tends to zero.

## 2. A tilted energy bound for low counts

Use the positive simplex $\sum x_i=1$, $d\sigma_k=dx_1\cdots dx_{k-1}/(x_1\cdots x_k)$ and
$w(x)=\sum_{\epsilon_i=\pm1}(\prod_i\epsilon_i)(\sum_i\epsilon_i x_i)_+$.
Let $Q_k(D)$ be the integral of $w^2/k!$ on a region $D$ against $d\sigma_k$. For fixed count and fixed factor ranges this is the limiting energy $3\sum_{n\in J} B_k(n)^2/(XL)$ with corresponding restrictions, for $J=I$ or $I-2$. Write $Q_k$ for the full value.

For $s=3/4$ and $0<a\le1/2$ we claim

$$
\sum_k s^k Q_k(\min x_i\le 2a)\ll a^{3/2}. \tag{2}
$$

Mark every coordinate at most $2a$, overcounting the event. Pass to the positive orthant with measure $\prod_i e^{-x_i}dx_i/x_i$ and the same mark cutoff. This integral dominates the simplex expression times $\int_0^1 r e^{-r}dr$, by restricting the total scale $r$ to $(0,1]$ and using homogeneity.

For a marked coordinate $x$, the remaining odd count sums as in §3 of REFLECTED_ENERGY, now with $s\sinh(sH)$ in place of $\sinh H$, where

$$
H=\log\frac{1+(u+v)^2}{1+(u-v)^2}.
$$

Thus, up to absolute factors, the upper bound is $\int_0^{2a} J(x)dx/x$ with

$$
J(x)=\iint_{u,v>0}\frac{\min(1,ux)\min(1,vx)}{u^2v^2}\sinh(sH)\,du\,dv.
$$

This also justifies taking absolute values after integrating the unmarked coordinates at each count, by the fixed-count Fubini argument there and the following integrable majorant. Assume $u\ge v$.

* For $u\le1$, $H\le4uv$, giving $O(x^2)$.
* For $u\ge1$, $v\le u/2$, $\sinh(sH)\ll v/u$. The inner integral of $\min(1,vx)/v$ through $u/2$ is at most $ux/2$. The resulting bound is $O(x^2(1+\log(1/x)))$ after splitting at $u=1/x$.
* For $u\ge1$, $u/2<v\le u$, use $\sinh(sH)\ll u^{2s}(1+(u-v)^2)^{-s}$. Since $2s>1$, the integral is bounded by a constant times $\int_1^\infty \min(1,ux)^2u^{2s-4}du\ll x^{3-2s}$.

This proves (2). Put $t=\log(1/a)$. On counts $k\le 3t/2$, removing $s^k$ costs at most $a^{-(3/2)\log(4/3)}$. The resulting energy in the bin $a<\min x_i\le2a$ is $O(a^{1.05})$, since $3/2-(3/2)\log(4/3)>1.05$.

## 3. Distribution for the opposite side

Here is the specific upper sieve needed. Fix $\theta$ and take a bin $b<\log P^-(n)/L\le2b$ with $b\ge\theta$ on the weighted side. Let $V(n)$ denote $E_\theta(n)^2$ restricted to this bin and any subset of counts. Let $A$ be its limiting energy in the preceding normalization. For either $(J,h)=(I,-2)$ or $(I-2,2)$, and $0<a\le1/2$ fixed, we need

$$
\limsup_X\frac3X\sum_{n\in J}V(n) R_{X^a}(n+h)
\sum_{\substack{d\mid n+h\\d\in\mathcal D}}1
\ll \frac{A}{a}\limsup_X\sum_{d\in\mathcal D}\frac1{\varphi(d)}. \tag{3}
$$

Here $\mathcal D$ is any family of squarefree $d\le X^{1/5}$ with factors above $X^a$, including the choice $\{1\}$. We only use families of bounded reciprocal totient mass at fixed parameters.

### Rectangular majorant

Write $n=mp$ with $p$ largest, dyadically $P\le p<2P$. In each block use all primes in this interval above $X^\theta$. For $m$ take squarefree products with the required count minus one, the required minimum bin, largest factor at most $2P$, and $X/(8P)\le m\le X/P$. These ranges cover the original terms for large $X$. Give $m$ coefficient

$$
\alpha_m=\sup_{P\le y\le2P}\left|\sum_{d\mid m}\mu(d)
\left((\log(my/d^2))_+-(\log(m/(yd^2)))_+\right)\right|^2.
$$

This is $O_\theta(L^2)$. Use $\beta_p=1$ on the prime interval. The total mass $M$ of these product blocks satisfies $\limsup M/(XL)\ll A$ with absolute constant. Indeed the displayed unsquared expression varies by $O_\theta(1)$ on each block. Replacing its squared supremum by its value at $p$ costs $O_\theta(L)$ per pair. Distinct prime products here have bounded multiplicity for fixed $\theta$ and number $O_\theta(X/L)$ by the fixed-count prime sum. Repeats cost $O_\theta(X^{1-\theta}L^2)$ by counting prime squares. If $p$ is not largest there are two prime factors within a factor of 2, a vanishing normalized contribution by the same simplex argument (first enclose equal exponents in a fixed thin strip, then shrink it). The remaining products are counted once and lie in $[X/8,2X]$. The simplex limit scales with interval length, giving the asserted absolute constant.

### Mean distribution of these blocks

For odd squarefree $q\le X^{1/4}$ use main mass $M/\varphi(q)$ in the class $-h\bmod q$. The sum of absolute errors over these $q$ is $o_\theta(X)$. Here are details to make the level independent of the count.

The principal-character correction is negligible since for each product all its prime factors exceed $X^\theta$ and $\sum_{q\le X^{1/4},\,p\mid q}1/\varphi(q)\ll L/(p-1)$ for squarefree $q$. For nonprincipal characters work in one block of lengths $U\asymp X/P$, $P$, both $\gg X^\theta$ for nonempty blocks. Write $q=rf$ with primitive conductor $r>1$. At fixed $f$ insert the coprimality restriction to $f$ separately in both sequences. For $R\le r<2R$ the [multiplicative large sieve and Cauchy–Schwarz](https://personal.science.psu.edu/rcv4/Bombieri.pdf) bound the contribution, including the character normalization, by

$$
\ll_\theta \frac{L^4}{\varphi(f)R}
\sqrt{UP(U+R^2)(P+R^2)}.
$$

Indeed $1/\varphi(q)= (r/\varphi(r))/(r\varphi(f))$ and the coefficient norms are $O_\theta(L^2\sqrt U),O(\sqrt P)$. For $R\ge L^{30}$ the bound after omitting $L^4/\varphi(f)$ is $O(X/R+X^{1-\theta/2}+X^{3/4})$. Summing over $f$, dyadic conductors and prime blocks costs $O(L^3)$. For smaller conductors the prime sum has arbitrary log saving by Siegel–Walfisz, uniformly since $P\gg X^\theta$. Removing primes dividing $f$ costs $O(L)$ per character. The $O(L^{30})$ conductor sum after character normalization is absorbed by choosing the log saving large enough. This proves the stated error. See also [the convolution argument for products of primes, §3](https://link.springer.com/article/10.1007/s40993-017-0089-3).

### Upper sieve

Aggregate the blocks over $d\in\mathcal D$ with $d\mid n+h$. Sift $n+h$ by odd primes through $X^{\min(a,1/1000)}$ at level $X^{1/25}$. The modulus $de$ from a sieve divisor $e$ determines $d,e$ uniquely by the split at $X^a$ and is below $X^{1/4}$. Thus the preceding error is paid only once. Main densities for the sieve primes are $1/(p-1)$. The [dimension-one upper sieve, Ford Theorem 2.4](https://ford126.web.illinois.edu/sieve2023.pdf) and Mertens give (3), since the product is $O(1/(aL))$. Retaining only this smaller sifting range gives an upper bound.

## 4. Counts above the threshold and the shifted sum

Suppose the neighbor $n+h$ is squarefree, rough through $X^a$, with $k>3t/2$ factors, $t=\log(1/a)$. Set $j=\lfloor t/5\rfloor$ and take $\mathcal D$ to consist of all allowed $d$ with exactly $j$ prime factors. Among the $\binom{k}{j}$ subsets the average of $\log d/L$ is at most $j/k$ since $n+h<X$. Markov's inequality leaves at least a third of them with $d\le X^{1/5}$. Meanwhile

$$
\limsup_X\sum_{d\in\mathcal D}\frac1{\varphi(d)}
\le\frac{t^j}{j!}
$$

by relaxing the product constraint and summing prime reciprocals through $X$. For $j>0$, take $k_0=\lfloor3t/2\rfloor+1$ and divide (3) by $\binom{k_0}{j}/3$. This saves, up to an absolute constant,

$$
\frac{t^j}{k_0(k_0-1)\cdots(k_0-j+1)}
\le (1/1.3)^j\ll a^{1/20},
$$

as $\log(1.3)/5>1/20$. The same bound up to constants holds for $j=0$ by (3) alone.

Now split both least exponents into dyadic bins starting at $\theta$, orienting so their lower endpoints satisfy $a\le b$. Each unrestricted bin has energy $O(a)$ or $O(b)$ by the marked estimate in REFLECTED_ENERGY §3. On the side with smaller bin endpoint $a$, split at $3t/2$ factors. For the absolute shifted sum in a box, divide by $X$ and take limit superior. Cauchy–Schwarz with the two opposite roughness conditions gives

* low counts on side $a$, using §2 and (3) twice, at most $O(\sqrt{(a^{1.05}/b)(b/a)})$,
* high counts on side $a$, using (3) and the divisor saving on the **opposite** square, at most $O(\sqrt{(a/b)(b a^{1/20}/a)})$.

Both are $O(a^{1/40})$. For each $a$ there are $O(1+\log(1/a))$ choices of $b$. Summing for $a\le\eta$ proves (1) by geometric decay, absorbing the logarithm. All bins and counts are finite at fixed $\theta$ before taking the limit.

For the count tail take $\eta=e^{-K/6}$ for large $K$. If $\theta\le\eta$, (1) removes the small least factors at cost $O(e^{-K/300})$. For the remaining pairs both sides are rough through $X^\eta$, also true if $\theta>\eta$. On each side use (3) with $\mathcal D=\{1\}$ and sum the disjoint weighted bins, splitting the boundary bin if needed. By (2) of REFLECTED_ENERGY the energy of counts beyond $K$ is $O((2/3)^K)$ while the full energy is at most 1. Cauchy–Schwarz thus costs $O((2/3)^{K/2}/\eta)=O(e^{-K/300})$. Include both orientations.

## 5. A fixed, unsifted sum

Let $C_K=\sum_{2\le k\le K,\ k\ {\rm even}} B_k$, with only odd squarefree support and **no** growing least-prime restriction. Assuming the reduction of REFLECTION,

$$
\boxed{\limsup_{X\to\infty}\frac{|[P,P]-[C_K,C_K]|}{X}\ll e^{-K/300}.}
$$

Indeed truncate the rough sum first by §4, then apply (3a) of REFLECTED_CELLS to the finitely many retained cells. For each fixed $K$ their cutoff-removal errors tend to zero with $\theta=\delta^{5/4}$, as does the reduction error. Take $\delta$ to zero only after the limit superior in $X$. This does not give a simultaneous estimate for $K$ varying with $X$.

One consequence is a conditional route to the full weighted asymptotic. If **each fixed pair** satisfies $3[B_i,B_j]/(SX)\to M_i M_j$ with the signed masses of REFLECTED_CELLS, the display gives $3[P,P]/(SX)\to1$ by summing the limiting constants and letting $K$ increase. No uniformity in the fixed-pair asymptotics is required. This is a sufficient hypothesis, not an established distribution law. Even the $(2,2)$ lower bound at the required scale is unresolved here. The exponential estimate has an unspecified constant and is far too weak to certify a particular small $K$.

Run `python check_uniform_tail.py` for parameter and subset checks. These do not test the analytic distribution estimate or prove positivity.
