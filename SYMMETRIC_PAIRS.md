# A symmetric divisor split for twin primes and binary Goldbach

Research note, December 13, 2026. This is a proposed reduction, with standard analytic inputs and no claim of priority. The one-sided inequality in Section 7 is open. The argument is independent of [the earlier asymmetric split](TWIN_LONG.md).

## 1. Statement

Take $X$ even, $I=(X/3,2X/3]$, and either $n=m-2$ with $h=2$, or $n=X-m$ with $h=X$. Write

$$
P_h=\sum_{m\in I,\ m,n\ {\rm prime}}\log m\log n,\qquad
S(h)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{p\mid h,\ p>2}\frac{p-1}{p-2}.
$$

Let $L=\log X$, $B=\log L$, $z=X^{1/B^2}$, $J=\lceil500B\rceil$, $D=X^{1/2}z^{-2J}$, and let $R(b)$ indicate that every prime factor of $b$ exceeds $z$. All statements are asymptotic, so $D=X^{1/2-o(1)}$. Fix $0<\sigma<1/38$, for instance $1/40$.

Use all positive integer factorizations

$$
m=kd\in I,\qquad n=ar,\qquad R(m)R(n)=1,\quad (m,h)=1,\qquad
k,a>1,\quad d,r>D,\quad dr>X^{1+\sigma}. \tag{1}
$$

Let $T_h$ be the sum of $\mu(d)\mu(r)\log k\log a$ over (1) and $U_h$ the sum of the absolute values of these individual terms. Define

$$
C_\sigma=e^{-4\gamma}\iint_{\substack{0<u,v<1/2\\u+v<1-\sigma}}uv\,du\,dv>0.
$$

**Proposition.** Uniformly for the two choices,

$$
P_h=\frac{X S(h)}3+T_h+o(X),\qquad
U_h\sim\frac{X S(h)}3 C_\sigma B^8. \tag{2}
$$

For fixed $k,a$ occurring in (1), $(k,a)=1$ since a common divisor divides both $m$ and $h$. The solutions have $d=d_0+at$ and $r=r_0\pm kt$, with plus for twins. Since $ka=mn/(dr)<X^{1-\sigma}$, the ambient interval for $t$ from $kd\in I$ has length at least $X^\sigma/3$. The other conditions are restrictions inside that interval. Nothing guarantees long consecutive runs of admissible $t$.

The main change is to expand both weights with exactly the same cutoff. This leaves only a product of two varying Möbius factors. We can sum the part with $dr\le X^{1+\sigma}$ by averaging the inverse residue phases first, before taking absolute values. The input is [Bettin and Chandee, Theorem 1](https://arxiv.org/pdf/1502.00769). The proof below tracks the multiplier when it grows with $X$.

## 2. Truncations and main terms

Let $Q=\prod_{p\le z}p$, $V=\prod_{p\le z}(1-1/p)$, and $\nu_p=1$ for $p\mid h$ and 2 otherwise. Write $V_h=\prod_{p\le z}(1-\nu_p/p)$. Euler factors give

$$
V_h/V^2=S(h)+o(1),\qquad
\prod_{p\le z,\ p\nmid h}\left(1-\frac1{p-1}\right)=V_h/V.
$$

Indeed primes above $z$ dividing $h$ have reciprocal sum $O(L/z)$, and the generic tail costs $O(1/z)$. Also $S(h)\ll L$ by Mertens and $S(h)\gg1$.

We record the error conventions.

1. For inclusion-exclusion of $R(b)$ use $e\mid Q$, $\omega(e)\le J$, with coefficient $\mu(e)$ and condition $e\mid b$. In our original sums the truncation costs $o(X)$ even after divisor expansions. A difference requires more than $J$ such prime factors, on at most
   $X(\sum_{p\le z}1/p)^{J+1}/(J+1)!\ll X L^{-2000}$
   integers up to $X$. The truncated and full summands are bounded by $O(L^2\tau(m)^2\tau(n)^2)$. Apply Cauchy–Schwarz twice and $\sum_{b\le X}\tau(b)^8\ll X L^{255}$, which follows from $\tau(b)^8\le\tau_{256}(b)$. Here $\tau_j$ counts ordered factorizations into $j$ positive factors. In particular every retained $e\le z^J=X^{o(1)}$.
2. In main terms, extending the smooth divisors to all $e,f\mid Q$ costs $O(L^{-1000})$ in the local factors. For a pair with $(e,f)\mid h$ the absolute weight is $1/[e,f]$, with brackets denoting lcm. Grouping by the union of the prime supports bounds the tail by $\sum_{j>J}(3\sum_{p\le z}1/p)^j/j!$. The same estimate covers a single weight $1/\varphi(e)$. Full signed products give $V_h$ for the two simultaneous exclusions $m\not\equiv0,h\bmod p$, and $V_h/V$ for the single prime-progression sieve above.
3. Any requirement excluding a prime $p>z$ dividing $h$ from $m$ or $n$ changes the sums by $o(X)$. The exceptional set has size $O(X L/z)$, so the same moment argument applies. Prime powers of exponent at least two on either side likewise cost $o(X)$ by the divisor bound. We may impose $(dr,h)=1$ on selected rough divisors before expansion, and restore $(m,h)=1$ in the final remainder. This avoids imposing a condition on the free complementary factors during Poisson summation.

The signed harmonic estimates used below, for $X^{1/3}\le y\le X$ and $t\asymp X$, are

$$
\sum_{d\le y}R(d)\frac{\mu(d)}d\ll_A L^{-A},\qquad
\sum_{d\le y}R(d)\frac{\mu(d)}d\log(t/d)=V^{-1}+O_A(L^{-A}). \tag{3}
$$

To prove them, convolve $\mu$ with the indicator of numbers supported on primes through $z$. The result is $R\mu$. The smooth factor $b>\sqrt y$ contributes negligibly because

$$
\sum_{b>\sqrt y,\ p\mid b\Rightarrow p\le z}1/b
\le y^{-1/(2\log z)}
\prod_{p\le z}(1-p^{-1+1/\log z})^{-1}
\ll \exp(-B^2/6)L^{O(1)}.
$$

For $b\le\sqrt y$, partial summation of the classical prime number theorem with its zero-free region error gives $\sum_{v\le y/b}\mu(v)/v=O_A(L^{-A})$ and $\sum_{v\le y/b}\mu(v)\log v/v=-1+O_A(L^{-A})$. The constants follow from the simple zero of $1/\zeta(1+s)$ at zero. Sum $1/b$ to obtain $V^{-1}$. Arbitrarily many log powers are available. We may replace $d$ by $\varphi(d)$ in denominators or add $(d,h)=1$, by the roughness and reciprocal prime bounds above. The corresponding unsigned harmonic sums with logarithmic weights are $O(L^2)$ by comparison with all integers.

## 3. Symmetric subtraction

Write

$$
F(b)=R(b)\Lambda(b)=G(b)+H(b),\quad
G(b)=R(b)\sum_{d\mid b,\ d\le D,\ R(d)=1}\mu(d)\log(b/d)
$$

with $H$ given by the complementary range, by Möbius inversion. Over $m\in I$ expand

$$
F(m)F(n)=G(m)F(n)+F(m)G(n)-G(m)G(n)+H(m)H(n). \tag{4}
$$

Each of the first three sums on the right, evaluated before the displayed subtraction, is $XS(h)/3+o(X)$.

For $G(m)F(n)$ count primes $n$ with logarithmic weight after ignoring proper prime powers. The roughness condition on $n$ is automatic. Open $G(m)$ and its truncated sieve. The modulus $de\le Dz^J=\sqrt X/z^J$ determines $d,e$ uniquely and the residue is $-2$ for twins or $X$ for Goldbach. Non-reduced residues give no prime since $n>de$. Apply the [Bombieri–Vinogradov theorem](https://pub.math.leidenuniv.nl/~evertsejh/ANT-Chapter11.pdf) and partial summation, including the factor $\log(m/d)$. For clarity, an endpoint estimate uniform in $x\asymp X$ suffices by integrating the sum of absolute errors. With arbitrary log savings the total error is $o(X)$. The main term is

$$
\frac{V_h}{V}\int_I\sum_{d\le D,\ (d,h)=1}
R(d)\frac{\mu(d)}{\varphi(d)}\log(t/d)\,dt+o(X),
$$

as claimed by (3). Reversing the two variables changes the twin residue to 2 and translates the interval, or reverses the Goldbach interval. The same estimate holds.

For $G(m)G(n)$ write $d,r$ for the two rough divisors, taken coprime to $h$, and $e,f$ for the sieve divisors. Compatibility of $de\mid m$, $rf\mid m-h$ requires and suffices that $(d,r)=1$ and $(e,f)\mid h$. In that case the progression density is $1/(dr[e,f])$. The total floor error after partial summation is $O(L^2 D^2 z^{2J})=o(X)$. In the main term we can drop $(d,r)=1$ at a cost $o(X)$ since common primes exceed $z$ and $\sum_{p>z}p^{-2}\ll1/z$. All other harmonic factors lose at most log powers. The smooth local product is $V_h$, and the two independent rough sums each give $V^{-1}$ by (3).

## 4. The remaining range near the square root

We prove that the part of $H(m)H(n)$ with $dr\le X^{1+\sigma}$ is $o(X)$. Keep $R(d)=R(r)=1$ and $(dr,h)=1$, and use the two truncated sieve sums on $m,n$. There are $X^{o(1)}$ choices of $e,f$. Write $g=(e,f)$. Terms with $g\nmid h$ vanish. For the other terms put

$$
u=de/g,\qquad v=rf/g,\qquad M=h/g.
$$

The congruences are compatible precisely for $(u,v)=1$. They give $m=gu j$ with $j\equiv M\bar u\bmod v$, where the bar means inverse modulo $v$. This holds also for $n=X-m$.

Replace the sharp interval in $m$ by a smooth cutoff in $m/X$ with transition width $L^{-1000}$ at both endpoints, bounded by 1 and derivatives of order $j$ bounded by $O_j(L^{1000j})$. This costs $o(X)$ by the moment estimate of Section 2. Expand the logarithms $\log(m/d)$ and $\log(n/r)$ into differences. Each term now has separate divisor weights of size $O(L)$ and a smooth weight $w(m/X)$ supported inside $[1/4,3/4]$ with derivatives $O_j(L^{1000j+2})$. Use $e(t)=\exp(2\pi i t)$ in Fourier expressions only. Poisson summation in $j$ gives

$$
\frac X{guv}\sum_{\ell\in\mathbb Z}
\widehat w\left(\frac{\ell X}{guv}\right)
e\left(\frac{\ell M\bar u}{v}\right). \tag{5}
$$

The zero frequency is $o(X)$ after summation. Indeed its density is $1/(dr[e,f])$. Drop $(d,r)=1$ in this main term as above. For fixed $r$ the inner sum over $D<d\le X^{1+\sigma}/r$ is a difference of two values in (3), with or without the logarithm. The constants cancel. The endpoints, whenever the interval is nonempty, lie between $X^{1/3}$ and $X$. The remaining absolute sums cost only powers of $L$.

## 5. Nonzero frequencies

Use dyadic blocks $u\asymp U$, $v\asymp W$, $|\ell|\asymp A$ with signs handled separately. Write $UW=X^{1+s}$, $A=X^b$. For any fixed sufficiently small $\epsilon>0$, integration by parts in (5) discards $A>X^\epsilon gUW/X$ with arbitrary power saving, since the derivative bounds cost just log powers for each fixed order. On contributing blocks,

$$
-o(1)\le s\le\sigma+o(1),\qquad
\max(U,W)\le X^{1/2+s+o(1)},\qquad
0\le b\le s+\epsilon+o(1).
$$

Here both rough divisors exceed $D$, and the smooth multipliers are $X^{o(1)}$. In particular $|M|A/(UW)\ll X^\epsilon$ even for Goldbach.

We explain the separation of the weights in (5) to avoid assuming a uniform bound for arbitrary coupled coefficients.

* For $dr\le X^{1+\sigma}$ use truncated Perron with threshold $\lfloor X^{1+\sigma}\rfloor+1/2$, real part $1/L$ and height $X^{10}$. The elementary truncation error for each pair is $O(X^{-8})$ since the threshold is half-integral and $dr\le X^2$. This is negligible even summed absolutely over the retained frequencies and divisors. The integral costs $O(L)$ and supplies separate twists in $d,r$.
* On $[1,2]^3$ in normalized dyadic variables, the remaining factor $\widehat w(\ell X/(guv))$ has all fixed order derivatives at most powers of $L$. Indeed $y^j\widehat w^{(j)}(y)$ is bounded this way by integration by parts. Extend with fixed smooth cutoffs on a larger box and use Fourier inversion. The integral of the absolute transform is bounded by a log power using two integrations by parts in each coordinate. This separates the variables at that cost. The factor $1/(uv)$ is already separable.

Apply [Bettin–Chandee, Theorem 1, equation (1.2)](https://arxiv.org/pdf/1502.00769) to the resulting trilinear sums with nonzero integer multiplier $\pm M$. Ignoring $X^{O(\epsilon)+o(1)}$ factors, the bound per block including the Poisson prefactor is

$$
\frac X{gUW}(UWA)^{1/2}
\left((AUW)^{7/20}(U+W)^{1/4}
+(AUW)^{3/8}(A(U+W))^{1/8}\right).
$$

The square root comes from the product of the three coefficient norms after normalization. The additional factor $(1+|M|A/(UW))^{1/2}$ is absorbed in the stated loss. Substituting $b\le s+\epsilon+o(1)$ gives the two upper exponents

$$
\frac{39}{40}+\frac{19s}{20},\qquad
\frac{15}{16}+s
$$

up to $O(\epsilon)+o(1)$. Both are below 1 by a fixed margin when $\sigma<1/38$ and $\epsilon$ is sufficiently small in terms of that margin. The dyadic blocks and smooth divisors cost $X^{o(1)}$. This proves the required cancellation in (5). Inserting this into (4) gives the signed identity in (2). No unproved correlation estimate was used in these steps.

**A larger region when the divisors are close in size.** For any fixed $0<\lambda<1$, one may also discard from the signed remainder in (2) the terms satisfying

$$
33\left(\frac{\log(dr)}L-1\right)+5\frac{|\log(d/r)|}{L}\le\lambda. \tag{6}
$$

Indeed set $w_0=|\log(U/W)|/L$. In the first exponent keep the actual maximum size $X^{(1+s+w_0)/2}$ in place of the upper bound $X^{1/2+s+o(1)}$. This gives $39/40+(33s+5w_0)/40$ up to the same losses. The second exponent is still at most $15/16+s$ up to those losses, and $s\le\lambda/33+o(1)$. The two inequalities in (6) are $d^{38}r^{28},d^{28}r^{38}\le X^{33+\lambda}$. Separate them by two more Perron integrals at half-integer thresholds with heights $X^{100}$, since both integer products are at most $X^{66}$. Keep only blocks intersecting the region before separation. For the zero frequency the allowed $d$ at fixed $r$ still form an interval after imposing $dr>X^{1+\sigma}$, so (3) still applies. For example $\lambda=0.99$ reaches $dr=X^{1.03}$ on the diagonal in logarithmic sizes. The normalization of $U_h$ below refers to the original domain (1).

## 6. How much cancellation is needed?

In $U_h$ we can replace both $\mu^2$ factors by 1 at cost $o(X)$. Any repeated prime must exceed $z$, giving $O(X/z)$ exceptions by summing over squares. The divisor moment estimate applies. Enforce $(ka,h)=1$ and $(k,a)=1$ and drop the remaining conditions on coprimality to $h$ at cost $o(X)$ as in Section 2.

For each pair $k,a>1$ with $R(k)R(a)=1$ under these coprimality conditions, the conditions $k\mid m$, $a\mid m-h$ define one class modulo $ka$. In this progression the two roughness tests have joint density $V_h$ relative to all its terms, with truncated inclusion-exclusion as follows. For $e,f\mid Q$ the additional conditions are independent of $ka$ and give density $1/[e,f]$ if $(e,f)\mid h$, zero otherwise. With both truncations the floor error per pair is $O(z^{2J})$. In any range $ka\le X^{1-\sigma}$ the sum of these errors including weights is $\ll X^{1-\sigma+o(1)}$. The aggregate truncation error is $o(X)$ by Section 2. The same computation applies to arbitrary subsets of these coefficient pairs independent of $m$.

Sandwich the original domain by taking $m$ over all of $I$ and using the two coefficient regions

$$
k,a\le cX/D,\qquad ka\le c^2 X^{1-\sigma}
$$

with $c=1/4$ for the inner region and $c=1$ for the outer. This works since $X/4<m,n<X$ for large $X$. Both bounds give

$$
\frac X3 V_h\sum_{k,a}\frac{R(k)R(a)\log k\log a}{ka}+o(X).
$$

Here the sum is over the indicated region. The coprimality conditions can be dropped in this main term at cost $o(X)$, by the same large-prime estimates as before.

For clarity, the positive measures with mass $R(k)\log k/(k V L^2)$ at $\log k/L$ on $[0,1]$ converge weakly to $u\,du$. Indeed for fixed $0<b<1$, uniformly on $X^b\le y\le X$, inclusion-exclusion gives

$$
\sum_{k\le y}R(k)=y(V+O(L^{-1000}))+O(z^J).
$$

This follows by the same factorial tail bound with $y$ replacing $X$. Partial summation gives the claim away from zero. To control the origin, the same estimate works down to $y=z^{2J}$, and a cleaner bound for the entire small range follows from the Euler product

$$
\sum_{k\le X^b}\frac{R(k)\log k}{k}
\le bL\prod_{z<p\le X^b}(1-1/p)^{-1}\ll b^2 L B^2
$$

for each fixed $b$ and sufficiently large $X$, by Mertens. Since $V L^2\sim e^{-\gamma}LB^2$, this is sufficient.

The boundaries of both limiting regions have measure zero. Their common integral is over $0<u,v<1/2$ and $u+v<1-\sigma$. Thus division by $XS(h)/3$ gives the unsigned asymptotic in (2) since $V^4 L^4\sim e^{-4\gamma} B^8$.

## 7. The exact remaining obstruction

With $C_\sigma$ as above, put $Z_h=C_\sigma B^8 T_h/U_h$. The denominator is eventually positive. An elementary upper sieve gives $P_h\ll X S(h)$ uniformly. For example apply the [fundamental lemma, Ford Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf) to the two forbidden classes $0,h$ through $X^{1/100}$ with level $X^{1/2}$. The local densities are $\nu_p/p$, and each squarefree modulus $q$ costs at most $2^{\omega(q)}$ in floor error, so the total error is $O(\sqrt X L)$ before the logarithmic weights. Mertens bounds the product by $O(S(h)/L^2)$. Consequently (2) implies

$$
\frac{T_h}{U_h}=O(B^{-8}),\qquad
\frac{P_h}{X S(h)/3}=1+Z_h+o(1).
$$

The first estimate is an unconditional scale check obtained by comparing with the sieve upper bound for prime pairs. It does not improve that upper bound. Merely proving that the weighted average sign goes to zero cannot resolve either problem by this route. An absence of prime pairs along a sequence would force $Z_h\to-1$ there, which is consistent with that decay rate.

A sufficient **unproved** estimate is $Z_h\ge -1+\epsilon$ for a fixed $\epsilon>0$, along an unbounded sequence of even $X$ for twins, or for every sufficiently large even $X$ for binary Goldbach. Goldbach still needs the finite range below a proved threshold checked. This condition would imply a positive proportion of the predicted weighted count and is stronger than mere existence. Even $Z_h\to0$ would give the full predicted asymptotic on these intervals. No such estimate, or implication from abc, is claimed.

The next analytic question concerns $\mu(d)\mu(r)$ on the surviving shifted factorizations with $dr>X^{1+\sigma}$. The phase estimate in Section 5 ceases to save a power throughout that range. For a first test, retain logarithmic sizes $u=\log k/L$, $v=\log a/L$ and average the signs within a fixed subregion. Any result on a subregion needs a separate bound on the complementary terms before it can give a lower bound for the whole count.

## Reproduction and scope

[check_symmetric.py](check_symmetric.py) uses small artificial cutoffs to compare the two decompositions, check the inverse congruence, and enumerate the local factors. This tests the algebra only. It provides no numerical evidence at the limiting parameter scales and cannot verify analytic estimates. The approach was motivated by [Lichtman's polynomial argument](https://github.com/primitiveprime/TwinGoldFqt) and the earlier [prime-pair calculation](PRIME_PAIRS.md).

