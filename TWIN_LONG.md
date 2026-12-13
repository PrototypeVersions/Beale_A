# Twin primes on long arithmetic progressions

Research note, December 13, 2026. This is a proposed unconditional reduction for the fixed shift 2. The final bound remains open. No priority or independent verification is claimed.

Can one use [Lichtman's Proposition 2 and equation (5)](https://github.com/primitiveprime/TwinGoldFqt/blob/main/TwinGoldFqt.pdf) over the integers without leaving sums of bounded length? The direct split in [our earlier note](PRIME_PAIRS.md) allows both coefficients to be about the square root of the scale. We change the cutoffs and bound the problematic part separately. We also remove most of the terms in which only one Möbius sign varies along the progression.

## 1. Statement

Write $I=(X/3,2X/3]$, $L=\log X$, and $R_y(b)=1$ if every prime dividing $b$ exceeds $y$, zero otherwise. In particular $R_y(1)=1$. Factorizations use positive integers. Put

$$
S=2\prod_{p>2}(1-(p-1)^{-2}),\qquad
P(X)=\sum_{m\in I,\ m,m-2\ \mathrm{prime}}\log m\log(m-2).
$$

Take a sufficiently small fixed $\delta>0$ and put

$$
\theta=\delta^{5/4},\quad \eta=\delta^{1/10},\quad \beta=\sqrt{\eta},
\quad z=X^\theta,\quad Y=X^\eta,\quad D_\pm=X^{1/2\pm\delta}.
$$

Take $X$ to infinity **first**. The little-oh errors may depend arbitrarily on $\delta$. Take $\delta$ small enough that $\eta<10^{-4}$ and $2\delta<\beta<1/10$. These scales are asymptotic and impractical for numerical evidence.

For squarefree $d$ let $u(d)$ be the product of its prime factors at most $X^{1/40}$. Use the following sets of squarefree integers.

* $E$ consists of $D_-<d\le D_+$ with $u(d)\le X^{6\delta}$.
* $G$ consists of $d\le D_+$ outside $E$.
* $H$ consists of $E$ together with all squarefree $d>D_+$.

In the following sum impose

$$
m=kd\in I,\quad n=m-2=ar,\quad d\in H,\quad k>1,\quad
R_z(m)R_Y(n)=1,\quad a\le r,\quad ka\le X^{1-\delta}.
$$

Define

$$
\mathcal R_\delta(X)=
\sum \mu(d)\log k
\left(
\mathbf1_{a>X^{1/2-\beta}}\mu(a)\log r+
\mathbf1_{a<r}\mu(r)\log a
\right).
$$

**Proposition.** For the above parameters,

$$
P(X)=SX/3+\mathcal R_\delta(X)+O(X\delta^{3/10})+o_\delta(X), \tag{1}
$$

with an absolute constant in the big-oh term. For every contributing coefficient pair $(k,a)=1$ since both are odd and their gcd divides 2. Hence

$$
d=d_0+at,\qquad r=r_0+kt,\qquad k d_0-a r_0=2.
$$

The ambient interval for $t$ from $kd\in I$ has length $X/(3ka)\ge X^\delta/3$. Additional factor and range restrictions act as weights. This gives **no** lower bound on the number of surviving terms. The second weight has two varying signs. The first has one and is confined to $X^{1/2-\beta}<a\le\sqrt X$.

## 2. Harmonic measures

At fixed $b>0$, assign masses $\mu(d)/d$ to $t=\log d/L$ for $R_{X^b}(d)=1$ on $[0,1]$. These measures converge weakly to

$$
\nu_b=\delta_0+\sum_{j\ge1}\frac{(-1)^j}{j!}
\left(\mathbf1_{[b,1]}(t)\frac{dt}{t}\right)^{*j}
$$

restricted to $[0,1]$. This follows from the prime harmonic sum formula applied to ordered distinct primes, divided by $j!$. Only finitely many $j$ occur and repeats have vanishing mass. Replacing $d$ by $\varphi(d)$ in the denominator has no effect since all factors exceed $X^b$ and their number is bounded for fixed $b$. The unsigned analogue with $\mu^2$ has positive signs throughout and total mass on $[0,c]$ at most $\max(1,c/b)$ for $0<c\le1$, by the exponential series. Its density away from zero is bounded for fixed $b$.

The signed cumulative mass on $[0,t]$ is $\rho(t/b)$, the Dickman function. Indeed multiplying a convolution density by $t$ and summing over the choice of one coordinate gives $t\,d\nu_b/dt=-\nu_b([0,t-b])$ for $t>b$. Below $b$ the cumulative mass is 1. Equivalently $\rho=1$ on $[0,1]$ and $s\rho'(s)=-\rho(s-1)$ for $s>1$. The identity $s\rho(s)=\int_{s-1}^s\rho(v)\,dv$ for $s\ge1$ gives positivity, monotonicity and $\rho(j)\le1/j!$ at integers. For the normalization extend the convolution expression for $b=1$ to the full half-line with prime density $\mathbf1_{t\ge1}dt/t$. Its Laplace transform gives

$$
\int_0^\infty e^{-wt}\rho(t)\,dt=w^{-1}\exp\left(-\int_w^\infty e^{-v}dv/v\right)\to e^\gamma
$$

as $w\downarrow0$ by the exponential integral expansion. Thus with $t_d=\log d/L$ and $B(d)=d$ or $\varphi(d)$, integration by parts including the upper endpoint and factorial decay give, for every fixed $N>1$,

$$
\sum_{d\le D_+}R_z(d)\frac{\mu(d)(1-t_d)}{B(d)}
=\theta e^\gamma+o_\delta(1)+O_N(\theta^N). \tag{2}
$$

For $d\in E$ write $d=uv$ with $u=u(d)$. Since $6\delta<1/40$, the limiting signed measures for $u,v$ are respectively $\nu_\theta$ on $[0,6\delta]$ and $\nu_{1/40}$ away from zero. For fixed $s=\log u/L$, the $v$ integral runs over $1/2-\delta-s<t\le1/2+\delta-s$. Its density is bounded and Lipschitz near $1/2$ by the differential equation. Translating by $s$ shows the integral including $1-s-t$ equals its value at zero of size $O(\delta)$ plus $O(\delta^2)$ uniformly. The constant multiplies $\rho(6\delta/\theta)$ and the error multiplies unsigned mass $O(\delta/\theta)$. Hence

$$
\left|\sum_{d\in E}R_z(d)\frac{\mu(d)(1-t_d)}{B(d)}\right|
\ll \delta\rho(6\delta/\theta)+\delta^3/\theta+o_\delta(1),
\qquad
\sum_{d\in E}\frac{R_z(d)}d\ll \delta^2/\theta+o_\delta(1). \tag{3}
$$

The latter uses the unsigned density. The moving strip boundaries have limiting mass zero.

## 3. Evaluating G

Write $F_J(m)=R_z(m)\sum_{kd=m,\ d\in J}\mu(d)\log k$ for $J=G,H$. Their sum is $R_z(m)\Lambda(m)$ by inversion. Terms with $k=1$ vanish. We claim

$$
\sum_{m\in I,\ m-2\ \mathrm{prime}} F_G(m)\log(m-2)
=SX/3+O(X\delta^{1/2})+o_\delta(X),\qquad
\sum_{m\in I}F_G(m)=X/3+O(X\delta^{1/2})+o_\delta(X). \tag{4}
$$

For fixed $d$ with $R_z(d)=1$ sieve $m=kd$ by odd primes through $z$ in the first sum (parity is automatic), and by all primes through $z$ in the second. Use the fundamental lemma at level $X^{\delta/2}$ with relative error $O(\exp(-c\delta/\theta))$ in the sieve main term, plus the sum of absolute distribution errors. Apply upper and lower bounds **before** multiplication by signed coefficients. We use [Ford, Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf) throughout. Local densities below are bounded by $3/p$ for odd primes with each local survival factor bounded away from zero, giving the required product bound by Mertens.

For the first sum the residue is $-2\bmod de$ for a squarefree odd sieve divisor $e$ supported on primes at most $z$. Each $de$ occurs at most once. For $d\le D_-$ use Bombieri–Vinogradov since $de\le X^{1/2-\delta/2}$. For $d>D_-$ in $G$, multiplying the factors of $u(d)$ until first exceeding $X^{6\delta}$ gives a divisor of $de$ between $X^{6\delta}$ and $X^{6\delta+1/40}$. Also $de\le X^{1/2+3\delta/2}$. Apply [Maynard, Corollary 1.2](https://arxiv.org/pdf/2006.06572) at each endpoint or partial summation point $x\asymp X$ with his parameters $2\delta,\delta$. The allowed divisor exponents run from $5\delta$ to $\min(1/10-19\delta/5,1/2-39\delta)$, strictly containing our range. The power margins absorb constant factors. The summed errors are $O_{\delta,A}(X/L^A)$ for any fixed $A$, including after partial summation against $\log(m-2)\log(m/d)$. The prime main measure can be replaced by $dt/\log t$ by the prime number theorem since the sum of reciprocal totients costs only logarithms. For the second sum the floor errors cost $O(D_+ X^{\delta/2}L)$.

The main terms in order are

$$
\frac X3 L V\sum_{d\in G}R_z(d)\frac{\mu(d)(1-t_d)}{B(d)},\qquad
(V,B)=
\left(\prod_{2<p\le z}(1-1/(p-1)),\varphi\right)
\ \text{or}\
\left(\prod_{p\le z}(1-1/p),\mathrm{id}\right).
$$

Replacing $\log(m/d)$ by $L(1-t_d)$ in the integrals costs $o_\delta(X)$. Absolute sieve main terms sum to $O(X/\theta^2)$ by the unsigned bound in Section 2 and $LV\ll1/\theta$. Mertens gives $LV\sim S e^{-\gamma}/\theta$ or $e^{-\gamma}/\theta$, respectively. Equations (2) and (3) now give (4) since $\delta^3/\theta^2=\delta^{1/2}$.

We also have

$$
\sum_{m\in I} F_H(m)=O(X\delta^{1/2})+o_\delta(X),\qquad
\sum_{m\in I}F_H^*(m)\ll X/\theta^2+o_\delta(X), \tag{5}
$$

where the star replaces $\mu$ by $|\mu|$. The first follows by the prime number theorem. For the second, for each $d$ count rough $k>1$ up to $X/d$ by $O(X/(d\log z))$ when $X/d\ge z$ (sieve to $z^{1/3}$ with level $z^{2/3}$), and use the unsigned harmonic bound.

## 4. Removing short progressions

The remaining sum is $\sum_{m\in I} F_H(m) R_Y(n)\Lambda(n)$, up to $o_\delta(X)$ from proper prime powers in either position. Indeed there are $O(\sqrt X L)$ such arguments and divisor bounds cost $X^{o(1)}$. For $n=ar$ group divisors in complementary pairs to write

$$
\Lambda(n)=\sum_{ar=n,\ a\le r}
\left(\mu(a)\log r+\mathbf1_{a<r}\mu(r)\log a\right).
$$

Consider $ka>X^{1-\delta}$. Since $a\le\sqrt X$, this implies $d\in E$, $k<X^{1/2+\delta}$ and $X^{1/2-2\delta}<a\le\sqrt X$. For fixed $d$ cover $a$ by $O(1+\delta L)$ dyadic intervals $[A,2A)$, with $r\le X/A$. We show that the number per box with $d\mid ar+2$, $R_Y(ar)=R_z((ar+2)/d)=1$ is

$$
\ll \frac{X}{d(\log Y)^2\log z}+O(X^{0.30}). \tag{6}
$$

Ignore 2 in this upper bound. In the box the base mass is $M\asymp X\varphi(d)/d^2$ (area times $\varphi(d)/d^2$). Here we restrict to $R_z(d)=1$. For each odd prime $p\le Y$ exclude $p\mid ar$, and for $p\le z$ also exclude $p\mid k$. If $p\mid d$ neither exclusion is needed since $p>z$ and $ar\equiv-2\bmod p$. Otherwise the bad density is

$$
g(p)=2/p-1/p^2+\mathbf1_{p\le z}(p-1)/p^2.
$$

Indeed $p\mid a$ or $p\mid r$ gives the first two terms by inclusion-exclusion. The disjoint event $p\mid k$ lifts the modulus from $d$ to $dp$. For intersections over distinct primes the densities multiply. Explicitly, each squarefree sieve divisor $h$ gives at most $4^{\omega(h)}$ signed conditions $f\mid a,g\mid r,e\mid k$ where $e$ is coprime to $fg$, $efg\mid h^2$, and $(h,d)=1$. On writing $a=fa',r=gr'$ the condition becomes

$$
a'r'\equiv-2(fg)^{-1}\pmod{de}.
$$

The box main term is $M\varphi(e)/(e^2fg)$. For the error use the classical modular hyperbola box estimate [Shparlinski, (10)](https://arxiv.org/pdf/1103.2879) in the rectangular case for a unit residue modulo $q=de$. For sides $U,V$ it gives area times $\varphi(q)/q^2$ with error $O((1+U/q)(1+V/q)q^{1/2+o(1)})$ by splitting into boxes of sides at most $q$. Rounding real endpoints is absorbed here. Both sides are $\ll X^{1/2+2\delta}$, $X^{1/2-\delta}<q\le X^{1/2+\delta+0.01}$ at level $h\le X^{0.01}$. Thus even after summing over $h$ the error is $\ll X^{0.30}$. The upper sieve at this level yields (6) since $\prod(1-g(p))\ll1/((\log Y)^2\log z)$ by Mertens. Omitted primes dividing $d$ cost a factor $1+o_\delta(1)$ uniformly.

Using the second bound in (3), multiplying by at most $2L^2$ and summing the boxes, the contribution discarded in absolute value is

$$
\ll X\frac{\delta^3}{\theta^2\eta^2}+o_\delta(X)
=X\delta^{3/10}+o_\delta(X). \tag{7}
$$

This uses both the restriction to $E$ and the different roughness scales. For comparison, the elementary upper sieve for all rough $d$ in this strip gives a harmonic bound $O(\delta/\theta)$ by partial summation. Using this weaker bound instead of (3) would cost a factor $1/\delta$.

## 5. Distribution of the remaining convolution

We include details to specify the uniformity used in the next step. For either sign choice $W(m)=(F_H^*(m)\pm F_H(m))/2$ and $Q=X^{1/2-\beta/2}$,

$$
\sum_{q\le Q}\max_{(b,q)=1}\left|
\sum_{m\in I,\ m\equiv b\bmod q}W(m)-
\frac1{\varphi(q)}\sum_{m\in I} W(m)
\right|\ll_{\delta,A} X L^{-A} \tag{8}
$$

for every fixed $A$. This is the usual bilinear Bombieri–Vinogradov argument. The restriction $d\in H$ can be arbitrary in this step.

In the principal character term, dropping $(m,q)=1$ costs $O_\delta(X L^3/z)$ per modulus before division by $\varphi(q)$, since all primes of $m$ exceed $z$ and $W(m)\ll_\delta L$. Summing costs at most one further logarithm. Decompose $k,d$ in dyadic blocks $K,D$ with $KD\asymp X$, $K\gg X^\theta$, $D\gg X^{1/2-\delta}$. Here $F_H^*$ denotes the unsigned version in (5). The coefficients factor as $R_z(k)\log k$ for $k>1$ and a sequence bounded by 1 on $d$.

Write $q=bc$ where $c$ is the conductor of a nonprincipal character and $b$ its complementary factor. For $1<c\le L^B$, fix $d$. The sum of the primitive character over the allowed $k$ in any subinterval is $O_{\delta,B,J}(K L^{-J})$ for every $J$, including the logarithmic weight. To see this, expand the rough integers into ordered prime tuples of length at most $1/\theta$ and divide by the factorial. Repeated factors cost $O_\delta(KL/z)$ by summing over prime squares. Fix all but the last prime with product $v$. Its upper limit is at most $2K/v$ and is at least $z$ whenever the interval contributes. Siegel–Walfisz for the nonprincipal primitive character gives an arbitrary log saving on $K/v$ since $\log z=\theta L$. Summing $1/v$ costs a bounded factor for fixed $\theta$ by Mertens. Removing $k$ with $(k,b)>1$ costs $O(KL^2/z)$. There are at most $O(L^{2B})$ such characters per modulus, hence this range suffices on taking $J$ large.

For $c\asymp C>L^B$ (with a truncated first block), fix $b$ and put coprimality to $b$ into both coefficients. Separate the interval $kd\in I$ by truncated Perron at half-integer endpoints, real part $1/L$, height $X^4$. Each cutoff error per pair is $O(X^{-3})$ before the logarithmic weight, and the integral costs $O(L)$ times a supremum over multiplicative twists of modulus at most one. Using $\varphi(bc)\ge\varphi(b)\varphi(c)$, Cauchy–Schwarz and the [multiplicative large sieve](https://www.renyi.hu/~gharcos/large_sieve.pdf) on the two primitive character sums gives a bound

$$
\ll \frac{L^2}{C\varphi(b)}
\sqrt{(K+C^2)(D+C^2)KD}
\ll \frac{L^2}{\varphi(b)}
\left(X/C+X/\sqrt K+X/\sqrt D+C\sqrt X\right).
$$

Sum over $b\le Q/C$ and dyadic blocks. Since $C\le Q$, large enough $B=B(A)$ proves (8). The only Siegel–Walfisz input here is for ordinary primes, applied to the unrestricted rough $k$ variable.

## 6. Removing the small a terms with one varying sign

Let $A_0=X^{1/2-\beta}$. For $a\le A_0$ the conditions $a<r$ and $ka\le X^{1-\delta}$ are automatic for large $X$. We evaluate just the term with $\mu(a)\log r$. For $R_Y(a)=1$ sieve $n=m-2$ through the odd primes up to $Y$ subject to $a\mid n$, using (8) on nonnegative $W$ separately. Parity follows from $R_z(m)=1$. The moduli $q=ae$ with $e$ the sieve divisor are unique across the sum and do not exceed $Q$ at level $X^{\beta/2}$. The local density is $1/(p-1)$ since $(a,e)=1$. Write $V_Y=\prod_{2<p\le Y}(1-1/(p-1))$. Thus

$$
\sum_{m\in I,\ a\mid n}W(m)R_Y(n)=
\frac{V_Y}{\varphi(a)}\sum_{m\in I}W(m)
\left(1+O(e^{-c\beta/\eta})\right)+O(E_a),
\quad \sum_{a\le A_0,\ R_Y(a)=1} E_a\ll_{\delta,J} X L^{-J}.
$$

Here $E_a$ is the sum of the absolute discrepancies from (8) for the relevant moduli. Since $L V_Y\ll1/\eta$ and $\sum_{a\le A_0}R_Y(a)/\varphi(a)\ll1/\eta$ by the Euler product, replacing $\log r$ by $\log(X/a)$ costs $o_\delta(X)$ by the same upper bound. Multiply by $\mu(a)\log(X/a)$ and subtract the two choices of $W$. By (5) the total has absolute value

$$
\ll X\left(\frac{\delta^{1/2}}{\eta^2}
+\frac{e^{-c\beta/\eta}}{\theta^2\eta^2}\right)+o_\delta(X)
\ll X\delta^{3/10}+o_\delta(X).
$$

Together with (4) and (7) this proves (1).

## 7. What would suffice

It would suffice, for arbitrarily small fixed $\delta$ and some fixed $\epsilon>0$, to have

$$
\mathcal R_\delta(X)\ge -(S/3-\epsilon)X
$$

along an unbounded sequence of $X$ for each such $\delta$. Choose $\delta$ small enough first and then let $X$ grow. This would imply infinitely many twin primes. A two-sided $o(X)$ estimate in the iterated limit would give the full predicted main term on these intervals.

The remaining sums have a fixed determinant of 2 and growing coefficients. For example, the second contains $\mu(d_0+at)\mu(r_0+kt)$ with both arguments sifted, and $k>X^\theta$ and $a>X^\eta$ whenever this weight is nonzero. A fixed-form result such as [Hughes, abstract](https://arxiv.org/abs/2612.15815) cannot simply be applied uniformly here. Even a bound of order length divided by one logarithm for each unrestricted correlation would have to contend with the two logarithmic weights. Lichtman's step of adding a polynomial $p$th power without changing a derivative has no direct counterpart in this calculation.

A next test is to average over $k,a$ before estimating the signs, retaining the restrictions on both arguments. Discarding those restrictions after taking absolute values loses the density savings in (7). The fixed residue in Section 3 is essential to this proof. No uniform assertion about Goldbach follows here.

## Reproduction

Run [check_twin_long.py](check_twin_long.py) with Python 3.8 or newer and assertions enabled. Artificial cutoffs exercise the decomposition including the $a=r$ case. A separate enumeration checks the local products used in (6). These finite tests do not certify the analytic estimates.
