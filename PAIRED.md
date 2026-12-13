# Removing a further part of the determinant-two remainder

13 December 2026. Proposed deduction using the [symmetric split](SYMMETRIC_PAIRS.md) and the [one-coefficient argument](MOBIUS.md). Independent analytic review is still needed. The final signed lower bound is open.

## 1. Result

Fix $\lambda=999/1000$ in the one-coefficient argument. Keep the sum $T_{\rm out}$ there on
$$
m=kd\in (X/3,2X/3],\quad m-2=ar,\quad R(m)R(m-2)=1,\quad
d,r>D,\quad k,a>1,\quad 7s+3w>\lambda,
$$
where $s=\log(dr)/\log X-1$, $w=|\log(d/r)|/\log X$. The weight is $\mu(d)\mu(r)\log k\log a$. Here $R$ excludes all prime factors through $z=X^{1/(\log\log X)^2}$.

We specify an explicit subset $E$ of these factorizations, entirely in $7s+3w\ge1$. Write $T(E)$ for the signed sum there and $U(E)$ for the sum of absolute values of its **individual** terms. Then
$$
T(E)=o(X),\qquad \liminf_{X\to\infty} U(E)/U_{\rm out}>0.081. \tag{1}
$$
Here $U_{\rm out}$ is the analogous absolute sum on the former remainder. This is an asymptotic weight comparison, not a lower bound on the number of twins. With $T_{\rm left}=T_{\rm out}-T(E)$ we still need, for example, $T_{\rm left}\ge -(S(2)/3-\epsilon)X$ along an unbounded sequence with fixed $\epsilon>0$.

## 2. Selection rule

Write $u=\log d/\log X,\ v=\log r/\log X$. Use half-open grid cells $[u_0,u_1)\times[v_0,v_1)$ of side $1/1000$ in $[1/2,3/4)^2$ whose lower corner satisfies $7(u_0+v_0-1)+3|u_0-v_0|\ge1$. This expression increases in each coordinate. Put $s_1=u_1+v_1-1$.

For $d$ choose
$$
a_0=\max(s_1,u_1/4)+10^{-6},\qquad
b_0=\min(u_0/2,(1-s_1)/3,1-s_1-v_1,2-2u_1-s_1)-10^{-6}.
$$
Use the empty band if $b_0\le a_0$. Otherwise count prime factors in $(X^{a_0},X^{b_0}]$ with multiplicity, calling the count $N_d$. For $r$ swap the two coordinates in the recipe. Select a term for $E$ if **either** count is 1 or 2.

The key feature is the deliberate exclusion of count 3. Since $4a_0>u_1$ there are at most three such factors. The indicator is exactly
$$
F(d)=N_d-\binom{N_d}{2}.
$$
Also $2b_0<u_0$, so after removing any one or two marked primes a cofactor of size at least $X^{2\cdot10^{-6}}$ remains. This is what allows cancellation even in the overlap. With $G$ the corresponding indicator for $r$, use $F+G-FG$. The second coefficient matters both in the product term and in the additional terms selected only on the right.

## 3. Evaluation on one fixed cell

For each of $F,G,FG$ we show signed cancellation and compute the unsigned main term. Omit repeated prime factors when convenient. An integer in the original count with a repeated prime above $z$ on either side occurs on $O(X/z)$ inputs by summing squares, and the divisor moment argument of Section 2 of the symmetric split gives $o(X)$ including any fixed divisor powers. Thus in the unsigned calculation replace $\mu^2$ by 1. Below, on squarefree arguments, use $N_d$ and the unordered distinct pairs of marked primes, extending these formulas to nonsquarefree arguments where necessary. In zero-frequency harmonic sums the same square errors cost at most log powers times $\sum_{p>z}1/p^2$, by writing the affected divisor as $p^2j$ and using divisor bounds on average.

### Nonzero frequencies

For a term containing $F$ use $d$ as the inverse variable, even if smaller than $r$. For $G$ alone interchange the sides and translate the interval, changing the sign of the shift. Keep $R(d),R(r)$, and apply the sieve truncation, smoothing and Poisson summation of Sections 2 and 4 of the symmetric split. There is no smooth convolution here. The sieve variables $e,f$ are $X^{o(1)}$, $g=(e,f)\mid 2$, and the phase is
$$
e\left(\frac{\pm(2/g)\ell\,\overline{de/g}}{rf/g}\right)
$$
with coprime reduced moduli. The letter $e$ outside the parentheses denotes the exponential function of period one. For the purpose of separating coefficients use
$$
F(d)=\sum_{p\mid d,\ p\ {\rm marked}}(1-N_{d/p}/2)
$$
on squarefree $d$. Write $d=pj$. In the signed case replace $\mu(d)$ by $-\mu(j)$ in this sum. This changes only inputs divisible by a marked square, already accounted for **before** Poisson. In the unsigned case use coefficient 1. The roughness test separates and the other side may carry its entire bounded marker.

On a dyadic block use $u,v$ for the scale exponents up to $O(1/\log X)$, $s=u+v-1$, and $y$ for the exponent of $p$. Put $A\asymp X^y$, $C=X^{u-y+o(1)}$, $V=X^{v+o(1)}$ for the lengths of $p,je/g,rf/g$. Truncate frequencies at $H=X^{s+\eta+o(1)}$ with $\eta>0$ arbitrarily small. The cuts on $pj$ and the dyadic intervals separate by truncated Perron, and the smooth factors separate by Fourier inversion as in Section 5 of the symmetric split. The cuts involve only products of integers bounded by $X^2$, so half-integer thresholds and height $X^{10}$ suffice. The coefficient on $je/g$ is supported on multiples of $e/g$ for fixed $e,g$ and is bounded by a divisor power, as are the other coefficients. No dependence on $p$ remains in it.

Use [Pratt–Robles, Lemma 2.1](https://arxiv.org/pdf/1706.04593#page=5) with inner variables $p,2|\ell|/g$, outer variables $je/g,rf/g$, and parameter $\varrho=1$. As in Section 6 of the one-coefficient argument, the bound before the Poisson prefactor is, up to arbitrarily small exponent losses,
$$
(ACVH)^{1/2}\left((CV)^{1/2}
+[A\{CVA(V+A^2)+A^2C^2H\}]^{1/4}\right).
$$
Here $H\ll A$. The three excess exponents over $u+v$ at $\eta=0$ are bounded by
$$
(s-y)/2,\qquad (s+y+\max(v,2y)-1)/4,\qquad (y+2u+s-2)/4 .
$$
Every one is at most $-10^{-6}/4$ up to vanishing errors by construction. Take the frequency slack and the lemma's epsilon sufficiently small. The prefactor $X^{-s+o(1)}$ now leaves a power saving over $X$. The sieve choices and block counts cost $X^{o(1)}$. The number of cells is fixed.

### Zero frequency

The zero frequency has the factor $1/(dr[e,f])$ when $(d,r)=1$ and $(e,f)\mid 2$. Drop $(d,r)=1$ at a cost $o(X)$ by the common-prime square sum above. Extending the sieve factors gives $V_2$ as in the symmetric split. At each integration point $m$ the two remaining harmonic sums separate. The log factors are $\log(m/d)$ and $\log((m-2)/r)$.

For a marked side expand the marker into its one-prime sum minus half its ordered distinct two-prime sum. At fixed product $P$ of the selected primes, the residual variable $j=d/P$ ranges from $X^{u_0}/P$ to $X^{u_1}/P$. Both endpoints are above a fixed positive power of $X$. In the signed sum extract $\mu(P)$ and discard the coprimality restriction on $j$ at the square error cost. Apply (3) of the symmetric split to the difference of the two endpoints with logarithm $\log(m/P)-\log j$. The same proof works down to any fixed exponent $\kappa>0$: the Rankin tail is bounded by $\exp(-\kappa(\log\log X)^2/2)$ times log powers, and the Möbius prime number theorem still saves arbitrary log powers. The constant cancels in the difference. The shift in the logarithm adds only $O(\log X)$ times the plain harmonic sum. The prime harmonic sums in the band are bounded. This proves the signed assertion, including $FG$.

For unsigned sums write $L=\log X$, $V_z=\prod_{p\le z}(1-1/p)$. At fixed $P$ partial summation of the rough count from Section 6 of the symmetric split gives
$$
\sum_{X^{u_0}/P\le j<X^{u_1}/P}
\frac{R(j)}{j}\log\frac{m}{Pj}
=V_z L^2\left(\int_{u_0}^{u_1}(1-u)\,du+o(1)\right)
$$
uniformly, by the change of variable $u=\log(Pj)/L$. The outside harmonic weight is $1/P$. The prime harmonic sum formula therefore gives the multiplier $p_d=t-t^2/2$, $t=\log(b_0/a_0)$, or zero for an empty band. The diagonal in the ordered pair costs $o(1)$. The analogous formula gives $p_r$. For unmarked sides take $P=1$ and multiplier one. Thus the union contributes the fraction $p_d+p_r-p_dp_r$ of the cell's unsigned main term. This follows from the zero-frequency calculation, without any independence hypothesis on integer factorization.

## 4. Exact lower certificate

Normalize by $(XS(2)/3)e^{-4\gamma}(\log\log X)^8/64$. Since $V_2/V_z^2\to S(2)$ and $V_zL\sim e^{-\gamma}(\log\log X)^2$, the limiting cell weight in these units is
$$
64(p_d+p_r-p_dp_r)\int_{u_0}^{u_1}(1-u)\,du\int_{v_0}^{v_1}(1-v)\,dv .
$$
By Section 6 of the symmetric split the previous unsigned remainder in these units tends to one minus the reference integral on $7s+3w\le\lambda$. Indeed outside that triangle $s\ge\lambda/10-o(1)$, so the complementary-factor counting argument has a fixed power margin for floor errors. In its coordinates $\log k/L=1-u+O(1/L)$ and similarly for $a$. The polygon boundaries have limiting measure zero. This does not require estimating a strip at $s=0$.

[check_paired.py](check_paired.py) uses integer arithmetic on 17,473 nonempty cells. For $x=(b_0-a_0)/(b_0+a_0)<1/3$, the positive sum $2(x+x^3/3+x^5/5)$ bounds $t$ below. The function $t-t^2/2$ increases up to 1 and $t<\log 2$. Rounding downward and using the exact polygon integral proves a gain above 0.0736 reference units and above 8.1% of the former absolute remainder. The checks do not certify the analytic estimates.

## 5. Where this leaves the proof

For example, in the cell starting at $u=v=0.580$ a prime exponent near 0.21 works on either side. Terms with no such band factors on either side escape, as do counts of three on one side and zero on the other. The method does not give a power saving for the whole cell. In particular it does not increase the previous uniform exponent.

A next experiment is to replace the single marked prime by a product of several smaller primes whose combined size lies in the same admissible window. For a union of overlapping choices it is essential to preserve separation in the inverse sum and a sufficiently large residual cofactor for the harmonic estimate. The second condition is why simply adding the third binomial term in this proof would be unjustified.
