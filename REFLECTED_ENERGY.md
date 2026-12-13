# Two frequencies, squared weights and the shifted tail

Research draft, 13 December 2026. Continue [REFLECTED_CELLS.md](REFLECTED_CELLS.md) and [SHIFTED_ENERGY.md](SHIFTED_ENERGY.md). Use $I,L,E,W,\theta$ from [REFLECTION.md](REFLECTION.md). Take $X\to\infty$ first with $\theta>0$ fixed. All logarithms are natural.

The results proposed here are an exact energy distribution, an absolute shifted bound $O(X(1+\log(1/\theta))^2)$ in the iterated limit, and a replacement of the previous factor-count cutoff $12\log(1/\theta)$ by $5\log(1/\theta)$ at the same error scale. There is no claimed lower bound for the signed correlation.

## 1. What the two frequencies measure

For squarefree $n$ with even $k\ge2$ factors set $x_i=\log p_i/L$ and

$$
G_s(n)=(-1)^{k/2+1}\prod_{i=1}^k 2\sin(sx_i).
$$

Set $G_s$ to zero off the support of $E$. The positive-part identity in REFLECTED_CELLS gives

$$
E(n)=\frac{L}{\pi}\int_0^\infty G_s(n)\frac{ds}{s^2},
\quad
[E,E]=\frac{L^2}{\pi^2}\iint_{(0,\infty)^2}
[G_s,G_t]\frac{ds\,dt}{s^2t^2}.
$$

These identities converge absolutely for finite $X$. At shift two the prime factors on the two sides are disjoint for $z=X^\theta\ge2$, but constrained by the difference equation. The following exact evaluation uses the **same** factors in both sine products. We then transfer upper bounds to the shift by sieving.

## 2. Energy by factor count

Write $w(x)=\sum_{\epsilon_i=\pm1}(\prod_i\epsilon_i)(\sum_i\epsilon_i x_i)_+$. Let $Q_k$ be the limiting value of $3\sum_{n\in J}B_k(n)^2/(XL)$, with $B_k$ the odd squarefree count-$k$ weight before roughness and $J=I$ or $I-2$. For even $k\ge2$ I get

$$
Q_k=\frac8{\pi^2 k!}\int_0^\infty
\frac{e^{-y}\operatorname{arctanh}(e^{-y/2})}{(1-e^{-y})^2}y^k\,dy,
\quad
\sum_{k=2,4,\ldots}Q_k=1. \tag{1}
$$

In particular $Q_2=4\log 2-2$, $Q_4\approx0.13760121$, $Q_6\approx0.05121578$.

The simplex argument in REFLECTED_CELLS §2 gives $Q_k=\int w(x)^2\,d\sigma_k/k!$, where $d\sigma_k=dx_1\cdots dx_{k-1}/(x_1\cdots x_k)$ on the positive simplex $\sum x_i=1$. Indeed $w$ is bounded there at fixed $k$, so the small-coordinate majorant for the first absolute moment also works for its square. Restrictions on the minimum coordinate with fixed positive endpoints pass to this limit since the boundaries have measure zero. Homogeneity replaces the simplex integral by the integral on the positive orthant against $\prod e^{-x_i}dx_i/x_i$, as $\int_0^\infty r e^{-r}dr=1$.

Square the sine representation for $w$ and separate the coordinates. At fixed $k$ the interchange is absolute. The integral of $4|\sin(sx)\sin(tx)|e^{-x}/x$ is $O(st)$ for both frequencies small, $O(\min(s,t))$ for one small and $O(1+\log(1+\min(s,t)))$ otherwise. The signed integral equals

$$
H(s,t)=\log\frac{1+(s+t)^2}{1+(s-t)^2}
$$

by the cosine difference formula and differentiation. Thus $Q_k=\iint H^k\,ds\,dt/(\pi^2 k! s^2t^2)$. Put $u=s+t$, $v=|s-t|$. The two halves together give $ds\,dt=du\,dv$ on $u>v>0$. Change $u$ to $y=H$. The density of $ds\,dt/(s^2t^2)$ becomes

$$
\frac{8 e^y}{(e^y-1)^2}
\int_0^\infty\frac{dv}{(1+v^2)\sqrt{e^y(1+v^2)-1}}.
$$

Substituting $v=\tan b$ and then $\sin b$ gives the inverse hyperbolic tangent in (1). To sum, use Tonelli and
$(\cosh H-1)/(s^2t^2)=8/((1+u^2)(1+v^2))$. The triangle integrates to half the quadrant, giving 1 after division by $\pi^2$.

Expanding the positive density also gives

$$
Q_k=\frac8{\pi^2}\sum_{m\ge1,\ j\ge0}
\frac{m}{(2j+1)(m+j+1/2)^{k+1}}
=\frac8{\pi^2}(2/3)^{k+1}+O((2/5)^k). \tag{2}
$$

Separate $(m,j)=(1,0)$ and bound the rest using the convergent $k=2$ series. All sums here are of limiting simplex energies.

## 3. Mark one prime factor

Under the measure $w(x)^2d\sigma_k/k!$ summed over positive even counts, count **every** coordinate in a measurable interval, with multiplicity. Its intensity is

$$
4\min(x,1-x)\frac{dx}{x},\qquad 0<x<1. \tag{3}
$$

Thus $\sum kQ_k=4\log2$ and the energy of configurations with minimum at most $b$ is at most $4b$. This last inequality counts configurations with multiple small factors more than once. In particular the limiting rough energy lies between $1-4\theta$ and $1$. Its semiprime fraction therefore tends to $4\log 2-2$ as $\theta$ decreases to zero.

Here is a derivation. Fix the marked coordinate $x>0$ and let $r$ be the sum of the remaining coordinates. Define $F_x(r)$ by integrating $w(x,x_1,\ldots,x_j)^2$ over $\sum x_i=r$ against $dx_1\cdots dx_{j-1}/(x_1\cdots x_j)$ and summing with $1/j!$ over odd $j\ge1$. For $j=1$ the measure has mass $1/r$. Choosing the mark accounts for replacing $1/k!$ by $1/j!$.

For the Laplace transform in $r$ with parameter $\lambda>0$ use the preceding calculation on the unmarked coordinates, replacing 1 in $H$ by $\lambda^2$ to give $H_\lambda$. The transform is

$$
\frac4{\pi^2}\iint \sin(sx)\sin(tx)\sinh(H_\lambda)\frac{ds\,dt}{s^2t^2}.
$$

The original count sum uses nonnegative squares. After each count is integrated, summation in frequency space is justified by absolute domination using

$$
\sinh H_\lambda=2st\left(\frac1{\lambda^2+(s-t)^2}+
\frac1{\lambda^2+(s+t)^2}\right).
$$

Indeed $|\sin(sx)|/s$ is square integrable and the convolution kernel is integrable. By the cosine transform the result is

$$
\frac{16}{\lambda\pi^2}\int_0^\infty e^{-\lambda v}
\left(\int_0^\infty\frac{\sin(sx)}s\cos(sv)\,ds\right)^2dv
=\frac4{\lambda^2}(1-e^{-\lambda x}).
$$

Use a finite frequency cutoff first and pass in $L^2$ by Plancherel. The inner transform is $(\pi/2)\mathbf1_{0<v<x}$ almost everywhere. Inversion gives $F_x(r)=4\min(x,r)$ almost everywhere in $r$. Since $F_x(r)=x F_1(r/x)$, the identity also holds for almost every $x$ on $r=1-x$. Multiplication by $dx/x$ proves (3).

## 4. Applying this to the actual shift

Use dyadic bins $a<\min_i\log p_i/L\le2a$ with $a=\theta,2\theta,4\theta,\ldots$ through $1/2$. Write $E_a^*$ for the weight in that bin and $A_a$ for its limiting energy, $D_a$ for the same energy weighted by factor count. Then

$$
A_a\le 8a,\quad \sum_a D_a\le4\log2.
$$

The sums at fixed $\theta$ have finitely many counts. The same notation with a superscript $U$ restricts to $k>K$. By (2), with $q=2/3$,

$$
\sum_a A_a^U\ll q^K,\qquad
\sum_a D_a^U\ll (K+1)q^K. \tag{4}
$$

For a bin on one side and roughness through $X^b$ on the other, the upper sieve of SHIFTED_ENERGY §1 gives, for either orientation $h=\pm2$ with corresponding $J$,

$$
\limsup_{X\to\infty}\frac3X\sum_{n\in J}
E_a^*(n)^2 R_{X^b}(n+h)\ll A_a/b+D_a. \tag{5}
$$

Here $R_y$ means all factors exceed $y$. To see the dependence on $k$, write $n=dp$ with $p$ largest. Sift at fixed count through $X^{\min(b,1/(100k))}$ with level $(X/d)^{1/3}$. Since $X/d\gg X^{1/k}$ this suffices for the dimension-one upper sieve. Omit primes dividing $d$ since they cannot divide $dp+h$ for odd $d$. They exceed $X^\theta$ and cost $1+o_\theta(1)$ uniformly. The minimum bin depends only on $d$. Partial summation and maximal Bombieri–Vinogradov as in SHIFTED_ENERGY give negligible remainders, with constants allowed to depend on $\theta$. Mertens gives the main multiplier $O(1/b+k)$ with an absolute constant. This also proves (5) for the restricted bins.

Put $T=1+\log(1/\theta)$. Cauchy–Schwarz on bins $a,b$ bounds the normalized absolute shifted sum on that box by

$$
\ll\sqrt{(A_a/b+D_a)(A_b/a+D_b)}\ll 1.
$$

This proves the $O(T^2)$ normalized absolute bound. To remove pairs with $k>K$ on the first side use

$$
\sqrt{(A_a^U/b+D_a^U)(A_b/a+D_b)}
\ll \sqrt{A_a^U/a}+\sqrt{A_a^U D_b/b}
+\sqrt{D_a^U b/a}+\sqrt{D_a^U D_b}.
$$

Sum the four terms separately. Using (4), $\sum_a 1/a\ll1/\theta$, $\sum_a\sqrt a\ll1$ and Cauchy–Schwarz, their sums are bounded respectively by an absolute constant times

$$
T\sqrt{q^K/\theta},\qquad
\sqrt{T q^K/\theta},\qquad
\sqrt{(K+1) q^K/\theta},\qquad
T\sqrt{(K+1) q^K}.
$$

Reverse the orientation to cover either count exceeding $K$. Thus for $K=O(T)$ the total discarded absolute contribution divided by $X$ has limit superior $O(T\sqrt{q^K/\theta})$. Taking $K=\lceil5\log(1/\theta)\rceil$ gives $O(\sqrt\theta)$ since $5\log(3/2)>2$. With $C$ retaining counts through this new $K$,

$$
\boxed{[E,E]=[C,C]+O(X\sqrt\theta)+o_\theta(X).}
$$

If only a vanishing normalized error is needed, **any** fixed coefficient greater than $1/\log(3/2)=2.4663\ldots$ in place of 5 works. For example 2.5 suffices, with slow convergence.

## 5. Limits of the argument

The two frequencies at shift zero gave a positive logarithmic kernel. At shift two there is no justification for replacing the joint prime-factor distribution by that calculation or by independent marginals. Equations (4)–(5) control absolute errors without making either replacement. The resulting count cutoff still diverges. Proving a positive signed contribution from the retained bins remains open.

Run `python check_reflected_energy.py` with SciPy for quadrature, including an independent four-factor calculation, the total energy, and the first moment of the count under the squared weight. The finite checks do not verify the asymptotic sieve input.
