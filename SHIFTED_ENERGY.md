# Reflected energy with a rough neighbor

Research draft, 13 December 2026. This proposes a refinement of [REFLECTION.md](REFLECTION.md), §§3–4. It does not prove positivity. The transfer below uses classical prime distribution only. The application to twins additionally relies on the reduction in that note.

## Result

Keep $I,L,z=X^\theta,R,E,E_2,H,S$ and the bracket from REFLECTION. Use either $(J,h)=(I,-2)$ or $(I-2,2)$. Take $X\to\infty$ first at fixed sufficiently small $\theta$, then $\theta\downarrow0$. For any set of even factor counts at least two, let $B$ be $E$ restricted to those counts. Put

$$
A(B)=\frac3{XL}\sum_{n\in J}B(n)^2,\quad
D(B)=\frac3X\sum_{n\in J}B(n)^2R(n+h),\quad
V(y)=\prod_{2<p\le y}(1-1/(p-1)).
$$

I obtain, for every fixed $N>0$,

$$
D(B)=L V(z) A(B)+O_N(\theta^N)+o_\theta(1),\qquad
L V(z)\sim S e^{-\gamma}/\theta. \tag{1}
$$

In particular the limiting lower bound $4\log 2-2=0.7725887\ldots$ for the semiprime fraction of the energy survives conditioning on a rough neighbor. Precisely, the iterated lower limit of $D(E_2)/D(E)$ is at least this constant, by §4 of REFLECTION and disjoint support. Conditioning on a neighbor with **even** factor count would be a different assertion.

There is also a truncation. Set $T=\log(1/\theta)$ and $K=\lceil12T\rceil$. Let $C$ retain only counts at most $K$ in $E$. Then

$$
[E,E]=[C,C]+O(X\theta^{1/2})+o_\theta(X). \tag{2}
$$

Even the sum of the absolute contributions of pairs removed satisfies this error bound. In REFLECTION, $\theta=\delta^{5/4}$, so this fits inside the existing $O(X\delta^{1/2})$ error. The cutoff grows logarithmically instead of the trivial $1/\theta$. It still diverges.

## 1. Sieve the neighbor while varying one prime

Fix a count $k$ and write $n=aq$ with $q$ its largest prime. Sum over squarefree $a$ with $k-1$ factors above $z$. For each $a$, the conditions $aq\in J$ and $q>P^+(a)$ give an interval of primes up to $Y=X/a$. Ignore empty intervals. We have $Y\ge z$ and $Y^k\ge n>X/4$ for large $X$.

For odd squarefree $d$ supported on primes through $y\le z$, the condition $d\mid aq+h$ specifies one reduced class modulo $d$. There is no condition at 2 since $aq$ is odd. Give each prime the nonnegative weight $W(aq)^2$. Use as main mass the actual sum over those primes, with density $1/\varphi(d)$. As a function of real $q$ in the interval, use the extension

$$
\sum_{b\mid a}\mu(b)\big((\log(aq/b^2))_+-(\log(a/(b^2q)))_+\big)
$$

for $W(aq)$. Each summand has bounded variation $O(L)$ and size $O(L)$, so the square has supremum plus variation $O_\theta(L^2)$. Partial summation therefore bounds the sum of absolute remainders through level $Y^{1/3}$ by $O_{\theta,M}(Y L^{-M})$ for every $M$, by the maximal [Bombieri–Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf). The usual formulation with a logarithmic integral gives the actual prime count version by the prime number theorem and $\sum_{d\le Y}1/\varphi(d)\ll\log Y$. Here $\log Y\ge\theta L$. Summing over $a$ costs at most $\sum X/a\ll XL$.

Apply the dimension-one [fundamental lemma, Ford Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf) with $s=\log Y/(3\log y)$, or a smaller fixed parameter. The product condition follows from Mertens for $V$. For $k\le\theta^{-1/2}$ take $y=z$, so $s\ge1/(4\sqrt\theta)$ eventually. The sifted mass is the original mass times $V(z)(1+O(\exp(-c/\sqrt\theta)))$ plus the remainder above. For **all** $k$ we can instead take $y=z^{1/100}$, so $s\ge100/3$. This gives an upper bound for survival through $z$ since fewer primes were tested. As $V(y)\ll1/(\theta L)$, for any collection of counts

$$
D(B)\ll A(B)/\theta+o_\theta(1). \tag{3}
$$

The implied main constant is absolute. The number of counts is bounded at fixed $\theta$. The product asymptotic in (1) follows by factoring out $\prod_{p\le z}(1-1/p)$.

## 2. Control of large counts

Write $B_k$ for the single count and $p$ for the smallest factor of $n$. Pair each divisor without $p$ with its multiple by $p$. The positive part is 1-Lipschitz, so $|W(n)|\le 2^k\log p$. This pairing is separate from reflection at the square root.

For the largest prime $q$, the elementary upper bound $\pi(Y)\ll Y/\log Y\ll kX/(aL)$ gives, with $p=P^-(a)$,

$$
A(B_k)\ll k4^k\sum_a\frac{(\log p/L)^2}{a}.
$$

Enlarge the sum to all products of $k-1$ distinct primes in $(z,X]$. After selecting the minimum, prime harmonic summation gives the following upper bound for the limit superior, up to an absolute constant,

$$
\frac{k4^k}{(k-2)!}\int_\theta^1 t^2(\log(1/t))^{k-2}\frac{dt}{t}
=\frac{k4^k}{(k-2)!}\int_0^T e^{-2u}u^{k-2}\,du.
$$

Indeed the remaining unordered primes contribute at most the $(k-2)$nd power of their harmonic sum divided by $(k-2)!$. For $k\ge12T$ and $T$ large, the logarithmic derivative of the integrand is at least 1 throughout $(0,T]$. Thus the integral is at most $\theta^2 T^{k-2}$. The resulting bounds have successive ratio $4T(k+1)/(k(k-1))<1/2$. By Stirling, the tail starting at $\lceil12T\rceil$ is

$$
\ll \theta^2 T^{O(1)}(e/3)^{12T}\ll\theta^3,
$$

since $12(\log 3-1)>1$. Starting at $\lceil\theta^{-1/2}\rceil$ gives $O_M(\theta^M)$ for every $M$ by the same ratio bound. These estimates concern limit superiors at fixed $\theta$, so summing the individual errors involves only finitely many counts.

Now $A(E)\le1+o_\theta(1)$ by subtracting primes from the full square in REFLECTION §4. Combining the short-count asymptotic with (3) on the superpolynomial tail proves (1). For $U=E-C$, (3) gives $D(U)\ll\theta^2+o_\theta(1)$ and $D(E)\ll1/\theta+o_\theta(1)$. In a product of two supported weights both neighbors are rough. Cauchy–Schwarz bounds $3\sum_{m\in I}|U(m)E(m-2)|/X$ by the geometric mean of the two corresponding $D$ values, hence by $O(\sqrt\theta)+o_\theta(1)$. Reverse the roles to cover the other orientation. This proves (2).

## 3. Remaining obstacle and a test

For $H$ against $E_2$ the same inequality now costs $O(X/\theta)$, improving the $O(XL)$ bound but still too large as $\theta$ decreases. In particular, the parity model in [PARITY_TEST.md](PARITY_TEST.md) motivates checking what happens if the neighbor is forced to have odd count. Even an accurate rough-neighbor energy alone gives no sign control in that case.

One targeted sufficient estimate uses $C_+=\max(C,0)$ and $C_-=\max(-C,0)$. Seek a fixed $c>0$ with

$$
[E_2,E_2]-[C_+,C_-]-[C_-,C_+]\ge cX
$$

along the sequences required by REFLECTION. The other same-sign pairs can only help. This is stronger than necessary. A first test would isolate the two negative $(2,4)$ orientations using the explicit four-factor formula, keeping the determinant equation $pq-abcd=\pm2$ intact. Even a bound for those cells alone would leave the semiprime lower bound and the other counts open.

Run `python check_shifted_energy.py --x 1000000 --z 5` for a finite diagnostic. The script uses exact rational exponentials until the logarithms are taken. It prints energy, the fraction surviving the neighbor test and signed cells in units of $X/3$. Here the cutoff is a numerical input. A fixed numerical cutoff as $X$ increases is a different limit from (1).
