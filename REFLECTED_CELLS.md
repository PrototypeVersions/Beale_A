# Fixed factor counts in the reflected correlation

Research draft, 13 December 2026. This continues [SHIFTED_ENERGY.md](SHIFTED_ENERGY.md). Sections 1 and 2 are proposed unconditional estimates independent of the full reduction in [REFLECTION.md](REFLECTION.md). Section 3 gives a conjectural benchmark only.

## 1. A uniform bound for the two negative orientations

Use $I,L,R,z,S,W$ and the bracket from REFLECTION. Write $B_k$ for $W$ restricted to odd squarefree integers with exactly $k$ prime factors, without any further roughness cutoff. Thus $E_k=RB_k$ for $z\ge2$. For either orientation I get

$$
0\le -[B_2,B_4]\ll X,\qquad
0\le -[B_2,B_4]+[E_2,E_4]\ll X\theta
\quad(z=X^\theta,\quad 2\le z\le X^{1/16}). \tag{1}
$$

The same bounds hold with the indices reversed. The constants are absolute. This removes the $1/\theta$ loss for these terms. No useful sharp leading constant is claimed.

### Proof

Write $n=abcd$, $n+h=pq$, $h=\pm2$, with odd primes $a<b<c<d$ and $p<q$. Both numbers are between $X/4$ and $X$ for large $X$. The two products are coprime. By reflection a nonzero term has $d<\sqrt n$ and absolute weight at most $8\log a\log p$. Put $A=abc$, $Y=X/A$. Then

$$
Y\ge d\ge (X/4)^{1/4},\qquad
\sqrt X/2<A,\qquad c\le\sqrt X,\qquad c\ge A^{1/3}.
$$

For fixed $a,b,c$ bound the sum of $\log p$ over the admissible $d$ by

$$
\ll Y/L,\qquad
\ll \eta Y/L\quad\text{if also }p\le X^\eta,\quad 2\le X^\eta\le X^{1/16}. \tag{2}
$$

Here are details of the upper sieve. When $p\le X^{1/16}$, fix $p$ coprime to $A$. The condition $Ad+h\equiv0\bmod p$ puts $d$ in one class $d_0\bmod p$. In the variable $j$ with $d=d_0+pj$ sieve the two linear forms

$$
d_0+pj,\quad (Ad_0+h)/p+Aj
$$

on an interval of length at most $M=Y/p$. For $p>X^{1/16}$ instead sieve $d,Ad+h$ directly, once for the whole range, with $M=Y$ and use $\log p\le L$. In both cases the required values have no prime divisor through $X^{1/1000}$, since $d\gg X^{1/4}$ and $q\gg X^{1/2}$. At every odd prime outside $Ap$ in the first case or $A$ in the second there are two distinct roots since the determinant is $\pm2$. At the exceptional odd primes there is one root, and there is one at 2. The bounded number of exceptional primes changes the product by a bounded factor.

The dimension-two upper sieve ([Ford, Theorem 2.4](https://ford126.web.illinois.edu/sieve2023.pdf)) gives $O(M/L^2)$ in either case. For instance use level $X^{1/10}$, with total residue-count error $O(X^{1/10}L)$ absorbed since $M\gg X^{3/16}$. Summing the first estimate with $\sum_{p\le X^\eta}\log p/p\ll\eta L$ proves (2).

Crucially the remaining harmonic sum satisfies

$$
\sum_{a<b<c,\ abc>\sqrt X/2,\ c\le\sqrt X}
\frac{\log a}{abc}\mathbf1_{a\le X^\eta}\ll \eta L. \tag{3}
$$

Indeed $c\gg X^{1/6}$ and $c>\sqrt X/(2ab)$. Prime harmonic summation over $c$ costs $O(\log(2ab)/L)\ll\log b/L$, by partial summation with $\pi(t)\ll t/\log t$. The $b$ sum now costs $O(1)$ and the $a$ sum costs $O(\eta L)$. Use $\eta=1$ for the unrestricted bound. Combining (2) and (3) proves (1) by covering the discarded terms by $a\le z$ or $p\le z$. It also gives $O(X\theta^2)$ when **both** small-factor conditions hold. The sign is pointwise.

### Every fixed pair of counts

There is a less sharp extension to any fixed even $k,l\ge2$. In absolute value, pairs removed by the roughness cutoff contribute at most

$$
\ll_{k,l} X\theta(1+\log(1/\theta))^{k+l-3}. \tag{3a}
$$

In particular each fixed cell has total absolute weight $O_{k,l}(X)$ by allowing $\theta=1$ in (3a). This argument works for $\log 2/L\le\theta\le1$. It gives no uniform summability in the indices.

Orient the pair so the globally smallest prime $a\le X^\theta$ lies on the side with $k$ factors, interchanging indices if needed. Fix the product $A$ of all but the largest prime $d$ on that side. Thus $Y=X/A\ge d\gg_k X^{1/k}$. Let $p\ge a$ be the least prime of $Ad+h$ on the other side. Bound the absolute product by $2^{k+l}\log a\log p$. For $p>X^{1/(4k)}$ the direct two-form sieve above gives $O_k(Y/L)$ for the sum of $\log p$ over $d$, using sifting limit $X^{1/(100k)}$ and level $X^{1/(2k)}$.

For smaller $p$, fix it and use the same progression as in (2). The second form $(Ad+h)/p$ can be composite but has no prime factor below $p$. Sieve $d$ through $X^{1/(100k)}$ and the second form through $\min(p/2,X^{1/(100k)})$. The product is $O_k(1/(L\log p))$ by Mertens, since all but at most $k+1$ exceptional primes have two roots in the common range and one above it. The same upper sieve applies with dimension at most two. Its error $O_k(X^{1/(2k)} L)$ is absorbed by $Y/(p L\log p)$ since $Y/p\gg_k X^{3/(4k)}$. After weighting and summing over $p\ge a$ this costs $O_k((Y/L)(1+\log(L/\log a)))$.

Each of the $k-2$ primes other than $a$ in $A$ costs at most another $O(1+\log(L/\log a))$ in harmonic mass. Summing $\log a/(aL)$ times these factors over $a\le X^\theta$ gives $O_k(\theta(1+\log(1/\theta))^{k-1})$ by dyadic subdivision in $\log a/L$. This implies (3a) in either orientation. In fact the exponent $k+l-3$ can be replaced by $\max(k,l)-1$.

## 2. Signed first moments for every fixed even count

For fixed even $k\ge2$ and $J=I$ or $I-2$, put $M_k=\lim_{X\to\infty}(3/X)\sum_{n\in J}B_k(n)$. I obtain

$$
\boxed{M_k=\frac{(-1)^{k/2+1}}{\pi k!}
\int_0^{\pi/2}\frac{(2u)^k}{\sin^2 u}\,du},
\qquad \sum_{k=2,4,\ldots} M_k=1. \tag{4}
$$

These are first moments, distinct from the squared weights in SHIFTED_ENERGY. Alternation here concerns the integral and need not hold pointwise.

### From primes to a simplex

For positive $x_i$ put $w(x)=\sum_{\epsilon_i=\pm1}(\prod_i\epsilon_i)(\sum_i\epsilon_i x_i)_+$. This is continuous, homogeneous of degree one and bounded in absolute value by $2^k\min x_i$ by pairing at the smallest coordinate. Taking $x_i=\log p_i$ gives $W$ exactly.

First restrict every prime to exceed $X^\eta$ with fixed $\eta>0$. Label the primes and divide by $k!$. For fixed first $k-1$ primes of product $a$, sum the final prime in $J/a$ by the prime number theorem. With $t_i=\log p_i/L$, its exponent is $t_k=1-\sum_{i<k}t_i+O(1/L)$. Away from the cutoff boundary the count is $(1+o_\eta(1))X/(3aLt_k)$ using the limiting value of $t_k$. Multiply by $Lw(t)$ and use prime harmonic summation on the other variables. The boundary strip has vanishing harmonic mass by weak convergence to a density, and repeats cost $O_k(L X^{1-\eta})$ by counting multiples of prime squares. Hence the limit is

$$
\frac1{k!}\int_{\sum t_i=1,\ t_i>\eta}
w(t)\frac{dt_1\cdots dt_{k-1}}{t_1\cdots t_k}.
$$

Removing the cutoff is legitimate. For the integer sum fix all but the largest prime, whose count is $O_k(X/(aL))$ with $a$ now the product of the smaller primes. Bound the weight by $2^k\log p$ for the smallest prime $p$. The normalized omitted absolute mass is at most

$$
\ll_k \sum_{p\le X^\eta}\frac{\log p}{pL}
(1+\log(L/\log p))^{k-2}
\ll_k \eta(1+\log(1/\eta))^{k-2}.
$$

The last bound follows by dividing $\log p/L$ into dyadic ranges below $\eta$ and using $\sum_{p\le y}\log p/p\ll\log y$. The simplex integral has the same integrable majorant by choosing the largest coordinate as dependent variable.

### Evaluating the integral

Set $x_i=r t_i$ with $r=\sum x_i$. Homogeneity and $\int_0^\infty e^{-r}dr=1$ give

$$
k! M_k=\int_{(0,\infty)^k} w(x)\prod_i e^{-x_i}\frac{dx_i}{x_i}.
$$

The linear part of $y_+=(y+|y|)/2$ cancels for $k\ge2$. Use $|y|=(2/\pi)\int_0^\infty(1-\cos(sy))ds/s^2$ and sum the signs **before** integrating against the singular product measure. The constant cancels and the exponential sum factors as $\prod_i 2i\sin(sx_i)$. Interchange is justified since $\int_0^\infty e^{-x}|\sin(sx)|dx/x$ is $O(s)$ near zero and $O(1+\log s)$ for $s\ge1$. The signed integral without absolute values is $\arctan s$ by differentiation. Thus

$$
k! M_k=\frac{(-1)^{k/2+1}}{\pi}\int_0^\infty (2\arctan s)^k\frac{ds}{s^2}.
$$

Set $u=\arctan s$ to get (4). The series can be integrated absolutely after summing absolute coefficients, since $(\cosh(2u)-1)/\sin^2 u$ is bounded on this interval. The signed numerator sums to $1-\cos(2u)=2\sin^2u$. This sums the **limiting constants** only. It does not exchange a growing count cutoff with the integer limit.

## 3. A quantitative test for an approach to positivity

The first four constants are approximately $1.38629436,-0.47727747,0.10359696,-0.01375551$. As a heuristic only, suppose each normalized shifted cell $3[B_i,B_j]/(SX)$ behaves like $M_i M_j$. This predicts

| Cells | Benchmark in units of $SX/3$ |
|---|---:|
| $(2,2)$ | 1.921812 |
| $(2,4)$ and $(4,2)$ combined | −1.323294 |
| $(4,4)$ | 0.227794 |
| All four cells | 0.826312 |

In particular a proof that loses a factor of two on both negative terms could fail even with an accurate semiprime main term. The estimate in (1) has no sharp constant. A useful next target is a **joint** bound for these cells, preserving cancellation. For example, a lower bound of $0.5$ for their combined normalized contribution and a lower bound of $-0.4$ for the remaining normalized signed contribution would suffice with the reduction in REFLECTION, uniformly along the required sequences. These illustrative thresholds are unproved. The parity obstruction remains.

Run `python check_reflected_cells.py` with SciPy. It checks the formula numerically against a separate ordered four-prime integral using the explicit weight in REFLECTION. Numerical agreement is not a proof of any shifted asymptotic.
