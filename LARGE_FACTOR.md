# A shifted-prime test with a large prime factor

Research note, 13 December 2026. Both sufficient estimates below are open. The deductions use the sieve arguments in this repository and need independent review. No novelty claim is intended.

## Two sufficient upper bounds

Use the bracket of [Fixed gap](FIXED_GAP.md). Thus $[P,B]$ counts primes $p$ in $(X/3,2X/3]$ with $B(p-2)=1$, divided by $N=SX/(3\log^2 X)$, where $S=2\prod_{\ell>2,\ \ell\text{ prime}}(1-(\ell-1)^{-2})$.

Let $T$ consist of products of two or three primes, all at least $X^{1/6}$, with multiplicity. Let $U$ be the subset with largest prime factor greater than $X^{2/5}$. Write $t=b_2(6)+b_3(6)$ and $u=t-d$, where $d$ is calculated below. Numerically $t\approx2.2931$ and $u\approx2.2001$.

Either row along an unbounded sequence of $X$ implies infinitely many twin primes.

| Open estimate | Consequence on the same sequence |
|---|---|
| $[P,T]\le 1.22t+o(1)$ | $[P,P]\ge 0.004-o(1)$ |
| $[P,U]\le 1.10u+o(1)$ | $[P,P]\ge 0.008-o(1)$ |

The first row allows more excess over its reference value than [Composite bands, Section 6](COMPOSITE_BANDS.md), at a different cutoff and only for twins. The second row isolates the following sum with no prime-pair term of multiplier one.

$$
N[P,U]=\sum_k\sum_{\substack{q\ \mathrm{prime},\ q>X^{2/5}\\
q\ge P^+(k),\ kq+2\in (X/3,2X/3]}} P(kq+2).
$$

Here $P^+(k)$ denotes the largest prime factor. The outer sum takes each prime or semiprime $k$ once, with every factor at least $X^{1/6}$ and $k<X^{3/5}$. Removing one copy of the largest factor proves the identity even with ties. For each fixed $k$ the inner range is an interval. In particular these are growing multipliers, with the same additive shift throughout.

## Proof and error budget

Put $R=R_6$ and let $J$ count members of $R$ with four or five factors. Six factors would give a product at least $X$. By [Fixed gap, Section 2](FIXED_GAP.md), using $s\to24/7$ and the lower linear sieve,

$$
[P,R]\ge l-o(1),\qquad l=\tfrac72\log(17/7)>3.1055.
$$

This is the fixed-residue step, using Theorems 2.2 and 2.10 of [Lichtman](https://arxiv.org/pdf/2109.02851). For the tails we need only the ordinary level $1/2$. If $B$ is $J$ or $T\setminus U$ with density coefficient $m_B$, then
$[P,B]\le [R,B]\le 4m_B+o(1)$.
Indeed sieve $n+2$ for $n$ counted by $B$ on the translated interval, using odd primes below $X^{1/6}$ and the residue $-2$ with density $1/(\ell-1)$. The sieve product is asymptotic to $6Se^{-\gamma}/\log X$ and $s\to3$ from below gives $6e^{-\gamma}F(3)=4$.

The distribution estimate needed here is (1) of [Composite bands](COMPOSITE_BANDS.md). For $T\setminus U$ there are no semiprimes for large $X$ since $X^{4/5}<X/3-2$. The ordered triple sum has the additional individual limit $p_i\le X^{2/5}$ on every prime variable. This simply clips the prime interval in the small-conductor argument and restricts each coefficient before applying the large sieve. The treatment of repeated factors and principal characters is unchanged. In computing the mass by the same ordered-tuple integral, the new limiting boundaries have measure zero.

In detail, order the three log sizes $a\le b\le c$, measured in units of $\log X$, with $c=1-a-b$ in the limiting integral. The ordering cancels the factorial. Since $c\le 2/5$, automatically $a\ge1/5$. Thus

$$
d=\int_{1/5}^{1/3}\int_{\max(a,3/5-a)}^{(1-a)/2}
\frac{db\,da}{ab(1-a-b)}
=\int_{1/5}^{1/3}\frac{\log((1-a-b_0)/b_0)}{a(1-a)}\,da,
\quad b_0=\max(a,3/5-a).
$$

Set $j=b_4(6)+b_5(6)$. Subtraction now gives

$$
[P,P]\ge l-4j-[P,T]-o(1),\qquad
[P,P]\ge l-4(j+d)-[P,U]-o(1).
$$

The [checker](check_large_factor.py) verifies both rows by outward bounds, including $j<0.0757$ and $0.0928<d<0.0932$. For the last integral the numerator is monotone on each side of the mesh point $3/10$, and the denominator is increasing. The checker encloses logarithms by the positive series for twice the inverse hyperbolic tangent with a geometric tail. It also compares a direct count with the multiplier sum at $X=10^6$.

## Can we leave just semiprimes?

There is a limitation to this particular subtraction. At any fixed $v\ge 2$, suppose we use only the lower sieve at level $4/7$ for $[P,R_v]$ and charge every product of three or more factors at four times its density (sieve the other argument at cutoff $X^{1/6}$). Even an exact reference upper estimate for the semiprimes alone would give no positive constant by this rule. Indeed

$$
l^*_v\le b_2(v)+4\sum_{i\ge3}b_i(v).
$$

Through $v=7/2$ the lower function vanishes. From $7/2$ to 5 the checker compares the right endpoint of $l^*_v=(7/2)b_2(4v/7)$ with the left endpoint of $b_2+4b_3$ on every cell of width $1/100$. Thereafter $b_3(v)\ge b_3(5)>1/3$, so the right side dominates $M_v$. To see $l^*_v\le M_v$, apply the lower linear sieve to ordinary integers on the interval at level $X^{4/7}$ with densities $1/p$ and floor errors $O(1)$ per divisor. The actual rough density coefficient is $M_v$.

This does not exclude different weights or sharper tail estimates. In fact at $v=6$ a semiprime reference bound plus a triple bound of $1.70 b_3(6)$ would suffice, since $l-4j-b_2(6)-1.70 b_3(6)>0.03$.

## Next analytic question

For the second row, separate the sum into prime and semiprime multipliers. The reference masses are $b_2(6)$ and $b_3(6)-d$. The [parity model](PARITY_TEST.md) would already place $2b_2(6)>3.21$ in the first part and zero in the second, exceeding the entire allowed budget of about 2.42. All the rough semiprimes have their largest factor above the cutoff. A bound only on the second part cannot exclude this model.

A concrete first target is therefore an upper bound below $2b_2(6)$ for the prime-multiplier part, averaged over both prime variables with $kq+2$ prime. This is a diagnostic target, insufficient by itself. Any proposed use of distribution in progressions should account for the additional primality constraint on the quotient $(p-2)/k$. Counting all primes in the class $2\bmod k$ loses that constraint. No such improvement is proved here.
