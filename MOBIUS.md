# Using the Möbius coefficient in the determinant-two sum

13 December 2026. Proposed analytic deduction, pending independent review. This note uses the symmetric split and a classical estimate in the form stated by Pratt and Robles. It does not require the Pascadi preprint. The lower bound for the complementary sum remains open.

## 1. Statement

Take $h=2$ in [the symmetric split](SYMMETRIC_PAIRS.md), with the same $X,I,L,B,z,J,D,R,S$. In particular $D=X^{1/2-o(1)}$ and $z=X^{1/B^2}$ with $B=\log\log X$. Sum over

$$
m=kd\in I,\qquad m-2=ar,\qquad R(m)R(m-2)=1,\quad
d,r>D,\quad k,a>1.
$$

Put $s=\log(dr)/L-1$, $w=|\log(d/r)|/L$. For any fixed $0<\lambda<1$ the sum of $\mu(d)\mu(r)\log k\log a$ in the region

$$
7s+3w\le\lambda \tag{1}
$$

is $o(X)$. Thus with $T_{\rm out}$ the sum on the strict complement,

$$
\sum_{\substack{m\in I\\m,m-2\ {\rm prime}}}\log m\log(m-2)
=XS(2)/3+T_{\rm out}+o(X).
$$

This includes the test point $s=1/15,w=0$ of [the spectral calculation](SPECTRAL.md) for any $\lambda>7/15$. Since $w\le s+o(1)$ the uniform excess exponent can approach $1/10$ from below. For equal logarithmic sizes it can approach $1/7$. In particular (1) is equivalent to imposing both $d^{10}r^4\le X^{7+\lambda}$ and $r^{10}d^4\le X^{7+\lambda}$. At the limiting diagonal both divisors have exponent $4/7$. We make no endpoint claim.

## 2. Getting a usable convolution

The geometric parametrization is the modular inverse in the determinant equation $kd-ar=2$. The extra input is to split the larger divisor in that inverse. The model for the argument is [Pratt and Robles, Lemma 2.1 and pp. 17–19](https://arxiv.org/pdf/1706.04593), on mollifiers. We use the exponential sum estimate itself, not a transfer of the zeta moment asymptotic.

Partition into dyadic blocks of $d,r$ **before** applying Poisson summation. Name the variable in the larger dyadic scale $d$, interchanging the two sides if necessary. On interchange the interval translates and the shift changes sign. Write $U=X^u,V=X^v$ for these scales. Up to $O(1/L)$ errors,

$$
u=(1+s+w)/2,\qquad v=(1+s-w)/2,\qquad u\ge v\ge1/2-o(1).
$$

Take $s=u+v-1,w=u-v$ in block estimates. Only blocks meeting (1) are used. Put $\delta=(1-\lambda)/1000$. All implicit constants can depend on this fixed margin.

As in the symmetric split, insert $R(d),R(r)$ redundantly before sieving. For the larger variable use the exact convolution

$$
R(d)\mu(d)=\sum_{t j=d,\ P^+(t)\le z}\mu(j)
$$

including $t=1$. This follows prime by prime. Truncate to $t\le X^\delta$ **in the original count**, before taking absolute values on Fourier frequencies. The omitted terms require a smooth divisor $t>X^\delta$ of one of the two integers. Their exceptional set has size at most

$$
2X\sum_{t>X^\delta,\ P^+(t)\le z}1/t
\ll X\exp(-\delta B^2)L^{O(1)}
$$

by the Rankin bound of Section 2 of the symmetric split. The summands per integer are bounded by $O(L^2\tau(m)^2\tau(m-2)^2)$ even with the extra convolution, so the same moment argument gives $o(X)$. The identical bound applies to the zero Fourier frequency by absolute harmonic summation, with one detail explained below.

After expansion there is no separate $R(d)$ indicator. We must account for overlaps between $d$ and the small sieve divisors.

Sieve $m,m-2$ by the truncated inclusion-exclusion of Section 2 of the symmetric split, on $e,f$ respectively. This truncation is valid also for the modified coefficient. Indeed the earlier moment argument with one extra divisor factor needs a larger truncation constant. Use $J'=10^6\lceil B\rceil$ for these two sieve sums only, leaving $D$ unchanged. The exceptional set where either sum is inexact is $\ll X L^{-10^6}$ by the factorial bound. The summands are $\ll L^2\tau(m)^3\tau(m-2)^3$, and $\sum_{n\le X}\tau(n)^{12}\ll XL^{4095}$ suffices by Cauchy–Schwarz. Here $e,f\le z^{J'}=X^{o(1)}$. Keep $d$ odd throughout as originally allowed, so that we may restrict $j,t$ to odd values. The divisor $r$ remains rough.

The actual two moduli are now $l=[d,e]$ and $rf$, brackets meaning lcm. The zero frequency has density either zero or at most $2/(lrf)$. Replacing the truncated convolution by the full one here costs $o(X)$ since $1/l=(d,e)/(de)$ and
$$
\sum_{e\mid Q}(d,e)/e\le 2^{\omega(d)}\prod_{p\le z}(1+1/p)
\ll \tau(d)L^{O(1)},\qquad Q=\prod_{p\le z}p.
$$
Indeed write $d=tj$, use $\tau(tj)\le\tau(t)\tau(j)$, and in the smooth harmonic tail above square the Euler product to allow $\tau(t)$. All other harmonic sums lose only log powers. After restoration $d$ is rough and the zero frequency is $o(X)$ by Section 4 of the symmetric split. For fixed $r$ the two monomial cuts and block cuts leave an interval for $d$, so the harmonic constants cancel. There are only logarithmically many blocks in each variable.

## 3. Nonzero frequencies and separation

Partition by $c=(d,e)$, hence $l=de/c$. For fixed $t,e,c$ impose $c\mid tj$ and $(tj,e/c)=1$. These are exact since $e$ is squarefree. Set $g=(l,rf)$. As $r$ is rough and $e,f$ smooth, compatibility requires $g\mid 2$. More explicitly, take $g=1$ unless $e,f$ are both even, in which case take $g=2$, since $d,r$ are odd. Enforce $(l/g,rf/g)=1$ in the exponential sum. This excludes every incompatible odd common divisor, including any from the temporary nonrough $d$. The case $g=2$ has exactly one factor of 2 in both moduli.

Write $P=l/g,\ Q'=rf/g$. Poisson as in (5) of the symmetric split gives prefactor $X/(gPQ')$ and phase

$$
e\left(\frac{\pm(2/g)\ell\,\overline P}{Q'}\right),
\qquad P=\frac{e}{cg}\,t j .
$$

Here $cg\mid e$ since $c$ is odd. The frequency length is at most $H=X^{s+\delta+o(1)}$ by smooth truncation. If this is below 1 there is no block. The dyadic scales of $P,Q'$ are $X^{u+o(1)},X^{v+o(1)}$ because $l/d=e/c$. The prefactor contributes $X^{-s+o(1)}$. It suffices to beat $X^{u+v}$ by a fixed power in the sums before this prefactor. The $e,f,c$ choices cost $X^{o(1)}$. Summing $t$ separately costs at most $X^\delta$.

## 4. Splitting the coefficient

Let $W=X^{s+6\delta}$, and write $\mu_0,\mu_1$ for the restrictions of $\mu$ to arguments at most $W$ and greater than $W$. With $1$ the constant sequence,
$$
\mu=2\mu_0-\mu_0*\mu_0*1+\mu_1*\mu_1*1.
$$
Expand the last term using $\mu*1$ to verify the identity. In a nonempty block $s\ge-o(1)$ because $d,r>D$. We have $j\asymp U/t\gg W^3$ by (1), so $2\mu_0$ vanishes.

* In the negative term write $j=xyF$. If $xy<W$ keep $F$ free (Type I). Otherwise group $xy$ against $F$, both at least $W$ since $xy\le W^2$.
* In the positive term group $x$ against $yF$, both greater than $W$. These grouped sums and the previous grouped case are Type II.

For both types the factors of $c$ not in $t$ must divide the product of the two grouped variables. Assign each such prime to the first if it divides the first, and otherwise require it in the second and exclude it from the first. This gives $X^{o(1)}$ disjoint choices with separate divisibility and exclusion conditions. Oddness and coprimality to $e/c$ also separate.

## 5. Type I

Fix $xy,t,Q',\ell$ and the sieve choices. The free variable lies in an interval from the dyadic and monomial cuts. Its divisibility conditions are handled by substitution and its exclusions by inclusion-exclusion with $X^{o(1)}$ terms. Nonunits of the fixed multiplier modulo $Q'$ give no terms. For the other terms we have an incomplete inverse sum with length at most $O(U)$. The smooth weight after removing the prefactor has total variation at most a log power by the Fourier derivative bounds in the symmetric split. No Perron twist is needed here.

Completion into full periods and one partial period gives, up to $X^{o(1)}$,
$$
(1+U/V)H+V^{1/2}H^{1/2}.
$$
Indeed the full period is a Ramanujan sum bounded by $(2\ell,Q')$, and Fourier completion on the remaining interval uses the classical Weil bound for Kloosterman sums with gcd factor at most $(2|\ell|)^{1/2}$. We can remove the $H^{1/2}$ loss by summing over frequencies first, since
$\sum_{1\le l\le H}(2l,Q')\ll H\tau(Q')$
by expanding the gcd over divisors. This also suffices for its square root. Consequently the total before the prefactor is bounded by
$$
X^{\delta+o(1)}W V H(1+U/V+V^{1/2}).
$$
This saves a power because $2s+v/2-u=(7s-3w-1)/4\le-250\delta+o(1)$ and $v\ge1/2-o(1)$, $s\le1/7+o(1)$.

## 6. Type II

Use dyadic blocks for the two groups. Fold $te/(cg)$ into the larger group, so $P=ab$ with scales $A=X^y$ and $C=X^{u-y+o(1)}$ respectively, where
$$
s+6\delta-o(1)\le y\le u/2+o(1).
$$
The coefficients are divisor bounded. Separate the two monomial inequalities and dyadic product cuts by truncated Perron at half-integer thresholds as in [the spectral note](SPECTRAL.md), and the smooth transform by Fourier inversion on normalized variables. This costs $X^{o(1)}$ and leaves independent coefficients on $a,b,Q'$ and the frequency. There is no coprimality requirement between $a,b$. Put $n=2|\ell|/g$ and use zero coefficients off the requisite multiples. Conjugation handles the sign.

Apply [Pratt–Robles, Lemma 2.1](https://arxiv.org/pdf/1706.04593#page=5) with their $\varrho=1$, inner variables $a,n$, outer variables $b,Q'$, and length parameters $O(A),O(C),O(H),X^{v+o(1)}$. Take absolute values over the outer variables as permitted there. Including the cost of summing $t$ gives the bound
$$
X^{\delta+o(1)}(UVH)^{1/2}
\left((CV)^{1/2}+
\left[A\{CVA(V+A^2)+A^2 C^2 H\}\right]^{1/4}\right),
$$
where $H\ll A$ and the arbitrarily small epsilon loss in the lemma may be taken below $\delta/100$ in the final exponent.

For the first term the excess over $u+v$ is at most
$\delta+(s+\delta-y)/2\le-3\delta/2+o(1)$ before that epsilon loss.
For the other terms put $H=X^s$ temporarily. Four times the excess, excluding the external $X^\delta$, is at most the maximum of
$$
s+y+\max(v,2y)-1,\qquad 3y+2(u-y)+s-2.
$$
The first is at most $s+3u/2-1=(7s+3w-1)/4$. The second is at most $s+5u/2-2$, even smaller since $u<1$. Restoring the frequency slack and external loss costs at most $7\delta$ in this fourfold exponent. This proves the saving and completes the reduction.

## 7. Remaining problem

The [exact checks](check_mobius.py) test the coefficient identities, exponent inequalities and reference integral. The limiting polygon in $(s,w)$ has vertices $(0,0),(1/7,0),(1/10,1/10)$. It covers about 9.64% of the unsigned reference integral defined in the spectral note, up from 2.41%. This does not measure the fraction of a proof completed.

A sufficient open estimate is $T_{\rm out}\ge-(S(2)/3-\epsilon)X$ on an unbounded sequence for a fixed $\epsilon>0$. At $s=1/7,w=0$ the Type I inequality and the Type II endpoint $y=u/2$ are both tight in this calculation. Improving only one would leave the other. A next question is whether splitting both Möbius coefficients can remove the loss when the two groups are nearly equal. No uniform Goldbach conclusion follows because the numerator used in the exponential sum would then grow with $X$.
