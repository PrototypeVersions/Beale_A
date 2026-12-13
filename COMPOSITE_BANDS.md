# Composite correlations sufficient for twin primes and binary Goldbach

Research note, December 13, 2026. These are proposed bounds and conditional criteria. The stronger bounds that would give prime pairs are open. No claim of novelty or independent verification is made.

## 1. Two tests that use only composites

Let $X$ tend to infinity through even integers. For $m$ in $I=(X/3,2X/3]$, use either

* $n=m-2$, $h=2$ for twins, or
* $n=X-m$, $h=X$ for binary Goldbach.

Both arguments are between $X/4$ and $3X/4$ for large $X$. Define $L=\log X$, $z=X^{1/8}$ and

$$
S(h)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{p\mid h,\ p>2}\frac{p-1}{p-2},\qquad
N_h=\frac{XS(h)}{3L^2}.
$$

For functions of an integer write $[B,C]=N_h^{-1}\sum_{m\in I} B(m)C(n)$. These are **unweighted** counts when the functions are indicators. Retain the order of the two arguments.

Let $P$ indicate primes and $R$ indicate integers with no prime factor below $z$. Define $C$ by complete multiplicativity, with

$$
C(p)=\mathbf1_{X^{1/8}\le p\le X^{7/8}}.
$$

On the intervals considered here $C=R-P$ exactly for sufficiently large $X$. Indeed a prime in either interval exceeds $X^{7/8}$. If a rough number there is composite, its largest prime factor is at most $X/z$. Thus $[C,C]$ counts only composite pairs. Each member has two to seven prime factors counted with multiplicity since $z^8=X$. Write $A=C\mathbf1_{\Omega\le4}$ and $H=C-A$, where $\Omega$ counts prime factors with multiplicity.

Define functions $b_1(t)=\mathbf1_{t\ge1}$ and, for $j\ge2$,

$$
b_j(t)=\int_j^t\frac{b_{j-1}(v-1)}{v-1}\,dv\quad(t\ge j),\qquad
b_j(t)=0\quad(t<j).
$$

Put $M=\sum_{j=1}^7 b_j(8)$, $c=M-1$, $a=\sum_{j=2}^4 b_j(8)$, $b=c-a$. These are the densities for $R,C,A,H$ respectively in units of $1/L$. For instance $M$ is about 4.49168 and $a$ is about 3.46437.

**Proposition.** In each of the two settings the following bounds hold. Each entry in the middle column is a separate sufficient condition. The model counts in the denominators are the products of the individual densities with the local correction $S(h)$ already in the bracket.

| Ratio | Sufficient bound | Bound derived here |
|---|---:|---:|
| $[C,C]/c^2$ | at least 0.935 | at least $0.901-o(1)$ |
| $[A,A]/a^2$ | at least 0.950 | at least $0.894-o(1)$ |
| $[P,C]/c$ | at most 1.250 | at most $1.315+o(1)$ |

With the sufficient bounds, $[P,P]$ is respectively at least $0.003-o(1)$, $0.005-o(1)$ or $0.029-o(1)$. A vanishing error in the sufficient condition is harmless. For twins it suffices to meet any one test along an unbounded sequence. For Goldbach the test is needed for every sufficiently large even target, with verification below an effective threshold still required for a full proof.

This differs from simply rescaling [the earlier signed remainder](SYMMETRIC_PAIRS.md). That remainder plus 1 after normalization equals the normalized prime count up to a vanishing error. Here there is genuine slack from estimating other correlations. The price is that failure to meet a test does not exclude prime pairs. None of the gaps in the table should be read as a percentage of a proof completed.

## 2. Distribution needed for the tests

On either interval $J$ occupied by an argument, of length $X/3$, each $B\in\{P,R,C,A,H\}$ has mass

$$
\sum_{t\in J} B(t)=(m_B+o(1))\frac{X}{3L},\qquad
(m_P,m_R,m_C,m_A,m_H)=(1,M,c,a,b).
$$

Here and below a change of a bounded number of endpoints is immaterial. To see the density formula for exactly $j$ prime factors, count ordered tuples of primes at least $z$ divided by $j!$. Repeats cost $O(X/z)$ since $j\le7$. Apply the prime number theorem to the last prime for fixed product $v$ of the others. The interval for the last prime has endpoints of order $X/v$, clipped below at $z$. The uniform PNT errors are summable since the prime harmonic sum from $z$ to $X$ is bounded. The transition $v\asymp X/z$ contributes $o(X/L)$ as it has vanishing harmonic mass. For $j=1$ use the ordinary PNT. For $j\ge2$, writing $t_i=\log p_i/\log z$, the limiting coefficient is

$$
\frac{8}{j!}\int_{\substack{t_1,\ldots,t_{j-1}\ge1\\
t_j=8-\sum_{i<j}t_i\ge1}}
\frac{dt_1\cdots dt_{j-1}}{t_1\cdots t_j}.
$$

With 8 replaced throughout by $t$, write the numerator $t=\sum t_i$ and use symmetry. This gives the integral of the product of $j-1$ prime harmonic densities over $\sum t_i\le t-1$, divided by $(j-1)!$. Differentiation gives exactly the recurrence for $b_j$.

For any fixed $\xi>0$ and $K>0$ we also use

$$
\sum_{q\le X^{1/2-\xi}}\max_{(l,q)=1}
\left|\sum_{\substack{t\in J\\t\equiv l\bmod q}}B(t)
-\frac{1}{\varphi(q)}\sum_{t\in J}B(t)\right|\ll_{\xi,K} XL^{-K}. \tag{1}
$$

For $P$ this follows from [Bombieri–Vinogradov](https://pub.math.leidenuniv.nl/~evertsejh/ANT-Chapter11.pdf). For the other functions this is the usual convolution argument. We give details to avoid relying on uniformity in the moving cutoff.

* It suffices to treat each $j\ge2$ separately. In a reduced residue class the contribution of repeats is bounded by a constant times $\sum_{z\le p\le\sqrt X}(X/(p^2q)+1)$, since $p$ is a unit modulo $q$. Summing this and the corresponding average costs $O(XL/z+X^{1-\xi})$. The principal-character coprimality condition can be dropped at cost $O(XL^2/z)$ in total because each excluded prime factor of $q$ is at least $z$.
* Split a tuple into one prime and the product of the other $j-1$ primes. Use dyadic blocks of lengths comparable with $U,V$ with $UV\asymp X$ and $U,V\gg z$. The two coefficient sequences are bounded by constants depending on $j$. For a nonprincipal character modulo $q=dr$ induced by a primitive one of conductor $r\le L^T$, fix the product of the other primes. Apply Siegel–Walfisz in the allowed prime subinterval. This saves arbitrary log powers, since the scale is at least a constant times $z$. Removing primes dividing $d$ costs at most $O(L)$ per product. There are $O(L^{2T})$ characters of these conductors per modulus, and $\sum_{q\le X}1/\varphi(q)\ll L$.
* For $r\asymp W>L^T$ fix $d$ and absorb coprimality to $d$ in both coefficients. Separate the product interval by truncated Perron at half-integer endpoints with real part $1/L$ and height $X^4$. The cutoff error is $O(X^{-3})$ per pair before summing, and the integral costs a log factor. The multiplicative twists preserve the coefficient norm bounds. By character orthogonality, $\varphi(dr)\ge\varphi(d)\varphi(r)$, Cauchy–Schwarz and the [multiplicative large sieve](https://www.renyi.hu/~gharcos/large_sieve.pdf), the block costs at most a fixed log power times

$$
\frac{\sqrt{(U+W^2)(V+W^2)UV}}{W\varphi(d)}
\ll\frac{X/W+X/\sqrt U+X/\sqrt V+W\sqrt X}{\varphi(d)}.
$$

Summing over $d$ and the logarithmically many blocks, then taking $T$ sufficiently large, proves (1). The maximum over reduced residues causes no loss because all nonprincipal character contributions were bounded in absolute value after orthogonality.

## 3. Comparable sieve weights on both arguments

The point of using two weights is to bound the error in $[R,R]$ by a **product** of individual sieve errors. We need uniformity even when $h=X$.

For fixed small $\xi>0$ use level $D=X^{1/2-2\xi}$, $s=\log D/\log z=4-16\xi$. Put $V(y)=\prod_{p<y}(1-1/p)$. Let $f,F$ be the lower and upper functions of the [linear sieve, Theorem 2 and equations (6)–(13)](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/), with local densities $1/p$. We use divisor-sum weights majorizing and minorizing $R$ pointwise, supported on squarefree divisors of $\prod_{p<z}p$ up to $D$. Their sums $\sum_d\lambda_d/d$ are respectively at most $(F(s)+O(\epsilon))V(z)$ and at least $(f(s)-O(\epsilon))V(z)$ for fixed arbitrarily small $\epsilon$.

For precision, this weight form follows directly from the cited bounds with absolute remainder terms. Put any probability distribution on subsets of the primes below $z$ and write $a_d$ for the probability that all primes dividing $d$ occur. Apply the sieve to this finite space. The supremum of
$\Pr(\text{selected subset is empty})-K_0\sum_{1<d\le D}|a_d-1/d|$
is at most the upper main term for a fixed remainder constant $K_0$, with divisors restricted as above. Express the negative penalty as the minimum of $-\sum_{d>1}\lambda_d(a_d-1/d)$ over $|\lambda_d|\le K_0$. Finite convex minimax interchanges the maximum and minimum. Taking $\lambda_1$ to be the maximum over subsets of the empty-set indicator minus the selected nonconstant divisor sum gives the pointwise upper weight. Apply the same argument to the negative indicator for the lower weight. Thus $|\lambda_1|\ll1+L$ and all other coefficients are bounded for fixed parameters. This argument uses only the sieve with $g(p)=1/p$.

We first separate the very small primes to ensure the correct local factors. Put $w=\exp(\sqrt L)$. Average the pointwise inequalities over the primes below $w$, independently including each such prime with probability $1/p$, keeping all other bits fixed. Divide by $V(w)$ and then multiply by the actual indicator $R_w(t)$ of no prime factor below $w$. This gives pointwise weights $W_-\le R\le W_+$ of the form

$$
W_\pm(t)=R_w(t)\sum_{d\mid t}\alpha_d^\pm,\qquad
\alpha_d^\pm=V(w)^{-1}\sum_{e\mid\prod_{p<w}p}\lambda^\pm_{ed}/e
$$

for squarefree $d\le D$ supported on $[w,z)$. Coefficients are bounded by a fixed power of $L$ by Mertens. Define
$x_\pm=L V(w)\sum_d\alpha_d^\pm/d=L\sum_j\lambda_j^\pm/j$.

We claim, for $B$ as in (1) and either choice of sign,

$$
[B,W_\pm]=m_B x_\pm+o(1),\qquad
[W_\pm,B]=x_\pm m_B+o(1),\qquad
[W_i,W_j]=x_i x_j+o(1). \tag{2}
$$

Here is the verification.

1. Truncate inclusion-exclusion for $R_w$ at $J=\lceil500\log L\rceil$ prime factors. The retained small divisors $e$ are at most $w^J=X^{o(1)}$. The exceptional set with more than $J$ small primes has size at most $X(\sum_{p<w}1/p)^{J+1}/(J+1)!\ll XL^{-2000}$. Each untruncated or truncated weight is bounded by $O(L^4\tau(t)^2)$ for fixed parameters. Thus exceptions are negligible even in products by Cauchy–Schwarz and $\sum_{t\le X}\tau(t)^8\ll XL^{255}$, from $\tau^8\le\tau_{256}$. In the main terms we may restore the small divisors. Grouping by the union of their prime supports gives tails bounded by $\sum_{j>J}(3\sum_{p<w}1/p)^j/j!\ll L^{-1000}$ for the absolute lcm weights of pairs, also sufficient for a single reciprocal totient weight.
2. In $[B,W_\pm]$, the modulus $ed$ determines its factors, is at most $X^{1/2-\xi}$ eventually, and requires a residue $\pm h$ on the $B$ argument. Non-reduced residues give zero because $B$ is supported on $z$-rough integers. By (1) the unnormalized main term is the mass of $B$ times

$$
\prod_{\substack{p<w\\p\nmid h}}\left(1-\frac1{p-1}\right)
\sum_{(d,h)=1}\frac{\alpha_d^\pm}{\varphi(d)}.
$$

The product equals $V(w)S(h)(1+O(L/w))$ by Euler factors, including the factor 2. The sum may use $1/d$ and all $d$ at a cost $O(L^{O(1)}/w)$, since prime factors are at least $w$ and $\sum_{p\mid h,\ p\ge w}1/p\le L/w$. The same main term works in reverse order.

3. For $[W_i,W_j]$ the total floor error is $O(L^{O(1)}D^2w^{2J})=o(X/L^2)$. The two small-prime exclusions give $\prod_{p<w}(1-\nu_p/p)=V(w)^2 S(h)(1+O(L/w))$ with $\nu_p=1$ if $p\mid h$ and 2 otherwise. For the two larger divisors the joint factor is the reciprocal lcm if their gcd divides $h$, zero otherwise. It may be replaced by the reciprocal product at a total cost $O(L^{O(1)}/w)$ before multiplying by the interval length. Indeed the product model with a shared prime costs a factor $\sum_{p\ge w}1/p^2$ and any compatible lcm with a shared prime costs $\sum_{p\mid h,\ p\ge w}1/p$. The other absolute Euler factors are bounded by $\prod_{p<z}(1+3/p)\ll L^3$ apart from the coefficient bounds.

Finally each $W_\pm$ itself has mass $(X/3L)(x_\pm+o(1))$ by the one-variable floor calculation. In particular $x_-\le M+o(1)$ and $x_+\ge M-o(1)$. Since $LV(z)\to 8e^{-\gamma}$, the linear sieve also bounds $x_-$ from below and $x_+$ from above by constants. This justifies using the asymptotic masses in (2). Take $X\to\infty$ first at fixed $\xi,\epsilon$, then let $\epsilon,\xi$ decrease to zero. The limiting lower and upper bounds are

$$
l=8e^{-\gamma} f(4)=4\log 3,\qquad
u=8e^{-\gamma} F(4)=4(1+b_3(4)).
$$

These follow by the delay equations of the linear sieve. Equivalently, for any fixed tolerance we can choose the parameters so that $l$ and $u$ give the required bounds within that tolerance for all sufficiently large $X$.

## 4. The product of the errors

By (2) and the pointwise bounds we have, in either order,

$$
m_B l-o(1)\le[B,R]\le m_B u+o(1).
$$

For $[R,R]$ we can do better. The two products $(W_+(m)-R(m))(W_+(n)-R(n))$ and $(R(m)-W_-(m))(W_+(n)-R(n))$ are nonnegative. Expanding and applying (2) gives

$$
M^2-(u-M)^2-o(1)\le [R,R]\le M^2+(M-l)(u-M)+o(1). \tag{3}
$$

For example the upper expression before taking limits is $M x_++x_- M-x_- x_+=M^2+(M-x_-)(x_+-M)$. No independence of the two unsieved arguments is assumed.

Use the exact identities

$$
[P,P]=[C,C]+[P,R]+[R,P]-[R,R]=[P,R]-[P,C].
$$

Set

$$
B_0=M^2-(u-M)^2-2u,\qquad B_1=M^2+(M-l)(u-M)-2l.
$$

Then

$$
B_0-o(1)\le [C,C]-[P,P]\le B_1+o(1). \tag{4}
$$

Also $0\le[C,C]-[A,A]\le[H,R]+[R,H]\le 2bu+o(1)$. The unconditional bounds follow from $[P,P]\ge0$ and $[P,C]\le[P,R]$. The conditional bounds follow from $[P,P]\ge [C,C]-B_1-o(1)$, $[C,C]\ge[A,A]$, and $[P,P]\ge l-[P,C]-o(1)$.

Thus absence of prime pairs along a sequence forces $[C,C]/c^2$ into a narrow interval, asymptotically between 0.901 and 0.9348. The tests ask whether this deficit in composite pairs can be excluded. The argument does not show that ruling it out is easier than the original problem.

## 5. Numerical certification

[check_composite_bands.py](check_composite_bands.py) uses integer rounding for the integrals and exact fractions for every comparison. With mesh $1/N$, the increment for $b_j$ on the cell beginning at $j+i/N$ is bounded below by the previous row's left lower value divided by $(j-1)N+i+1$ and above by its right upper value divided by $(j-1)N+i$. This follows just from monotonicity of the numerator and denominator separately. The code rounds each bound outwards on a scale of $10^{13}$ using $N=100000$.

The resulting strict bounds include

$$
4.49165<M<4.49170,\quad l>4.39443,\quad u<4.58890,
$$

$$
B_0/c^2>0.901,\quad (B_0-2bu)/a^2>0.894,\quad u/c<1.315,
$$

$$
B_1/c^2<0.9348,\quad B_1/a^2<0.9496,\quad l/c>1.2585,
$$

$$
0.935c^2-B_1>0.003,\quad 0.950a^2-B_1>0.005,\quad l-1.25c>0.029.
$$

The comparisons use the full rational intervals before rounding for display. The script also checks the pointwise algebra with elementary Bonferroni weights on small inputs satisfying $m,n>X^{7/8}$. Those finite checks do not certify the distribution estimates or any sufficient condition.

## 6. A test with only two or three factors on the composite side

A different cutoff gives a more restricted upper-bound question. In this section only, put $v=32/5$, $z_0=X^{1/v}=X^{5/32}$ and use $R_0$ for the corresponding roughness test. Define $T$ by requiring exactly two or three prime factors, with multiplicity, all at least $z_0$. Let $J_0$ indicate the remaining rough composites (four to six factors). Thus $R_0=P+T+J_0$ in our intervals. Put

$
t_0=b_2(v)+b_3(v),\qquad j_0=b_4(v)+b_5(v)+b_6(v).
$

The arguments of Sections 2 and 3 apply verbatim with the fixed exponent $1/v$ and linear sieve parameter tending to $v/2=16/5$. The density integral uses $v$ in place of 8. The limiting lower and upper constants for sieving one argument are $l_0=4b_2(v/2)$ and $u_0=4(1+b_3(v/2))$. In particular, sieving the partner of the four-to-six-factor sequence gives $[P,J_0]\le[R_0,J_0]\le u_0 j_0+o(1)$. Therefore

$
[P,P]=[P,R_0]-[P,T]-[P,J_0]\ge l_0-u_0j_0-[P,T]-o(1).
$

The same directed grid verifies $l_0-u_0j_0-1.08t_0>0.019$. So the **unproved** bound $[P,T]\le1.08t_0+o(1)$ would suffice. It involves just two kinds of products on the second side. At most a 25% excess is allowed in the broader prime–composite test in Section 1, and an 8% excess here. Neither bound follows from the other by dropping nonnegative terms.

## 7. A precise comparison for the shifted-prime approach

For twins one may try to bound a single nonnegative completely multiplicative test on $p-2$. Define $\Lambda_w(t)=R_w(t)/V(w)$ with $w=\exp(\sqrt L)$ or $w=\exp(\sqrt L/2)$. The proof of (2) with just the small-prime sieve gives

$$
\sum_{m\in I}\Lambda_w(m) C(m-2)=(c+o(1)) L N_2.
$$

For the primes the corresponding sum with $\log p$ is $([P,C]+o(1))L N_2$, since the logarithm varies by $O(1)$ and $[P,C]$ is bounded. An upper bound of 1.25 times the model, up to $o(X/L)$, would therefore suffice. With the second choice of $w$ the range is covered at both endpoints of $I$ by [Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815). Its stated general comparison error $O_\eta(X L^{-1/2+\eta})$ is larger than the required scale $X/L$. This comparison is context only and the preprint is not used in the proof.

There is a specific obstruction to a direct use of small prime divisors of $m-2$. On the support of $C(m-2)$ every band below $X^{1/8}$ is empty. The open task is a better one-sided estimate for this particular band of factors, or a lower correlation bound for $C$ or $A$ without a prime argument. The tests in Section 1 would give a positive fraction of the predicted prime count, a stronger conclusion than mere existence.
