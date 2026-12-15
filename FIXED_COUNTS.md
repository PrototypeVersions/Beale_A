# Removing the small-prime cutoff at fixed factor counts

14 December 2026. Research note for review. The deduction uses the mixed bracket of [Paper II](https://doi.org/10.5281/zenodo.25171117) and the absolute-mass argument of [Paper I](https://doi.org/10.5281/zenodo.25170706). Both are unrefereed. No priority claim or positive twin-prime lower bound is made.

## A test with no moving roughness threshold

Use $I=(X/3,2X/3]$, $L=\log X$, $\mathcal A=SX/3$ with $S=2\prod_{p>2}(1-(p-1)^{-2})$. Let $P(n)$ be $\log n$ on primes and zero otherwise. Put
$$
W(n)=\sum_{d\mid n}\mu(d)(\log n-2\log d)_+,\quad
T=\sum_{m\in I}P(m)P(m-2).
$$
For $k\ge2$ let $B_k$ be the sum of $P(m)W(m-2)$ over $m\in I$ with $m-2$ squarefree and having exactly $k$ distinct prime factors. There is **no lower bound on the smallest factor**. Define $B_k^+,B_k^-$ by using the positive and negative parts of $W$, both nonnegative. Odd $k$ give zero. For every fixed even $K\ge2$ the proposed result is
$$
\limsup_{X\to\infty}
\left|\frac{T+\sum_{2\le k\le K} B_k}{\mathcal A}-2\right|
\le 4\sum_{k>K}A_k
\le 40000(20/21)^K. \tag{1}
$$
Here $A_k$ is the absolute mass in Paper I. For example at $K=400$ the last bound is below $0.000134$. An upper bound $\sum_{k=2}^{400}B_k\le1.999\,\mathcal A$ along an unbounded sequence would suffice for infinitely many twins. The number 400 is illustrative. The proof supplies no effective starting $X$.

Only finitely many fixed counts enter any one test. In particular (1) does **not** justify summing unrestricted counts up to $\log X/\log 2$ before taking the limit. The distinction matters when unusually small prime factors occur.


## 1. Upper bounds on a fixed stratum

Write $w_k(t)=\sum_{J\subseteq\{1,\ldots,k\}}(-1)^{|J|}(1-2\sum_{i\in J}t_i)_+$ on $\sum t_i=1$. Write $A_k^\pm$ for the integrals of $w_k^\pm$ with measure $dt_1\cdots dt_{k-1}/(k!t_1\cdots t_k)$, and $A_k=A_k^++A_k^-$. For a subscript $\theta$ on a sum or integral restrict to factors exceeding $X^\theta$ or coordinates exceeding $\theta$, respectively. For each fixed $k,\theta>0$,
$$
\limsup_X B_{k,\theta}^\pm/\mathcal A\le4 A_{k,\theta}^\pm . \tag{2}
$$

To see this, partition the ordered prime tuples into fixed boxes in $\log p_i/L$ and divide by $k!$. On distinct products $W/L$ differs from the homogeneous subset formula at log sizes summing to one by $O_k(1/L)$ since $m-2\asymp X$. Use the continuous homogeneous formula (replace 1 by the sum of the coordinates) to take upper step approximations. Repeats cost $O_k(X^{1-\theta} L^2)$ in the shifted sum. The unweighted box counts are given by the simplex integral times $X/(3L)$ as in [COMPOSITE_BANDS.md, Section 2](COMPOSITE_BANDS.md). The same section's convolution distribution bound at $X^{1/2-\epsilon}$ applies box by box. All prime variables retain individual interval restrictions, so the Siegel–Walfisz prime sum is clipped to an interval, the dyadic coefficients remain bounded for fixed $k$, and the lower size $X^\theta$ is unchanged.

Sieve $n+2$ for $n$ in the box with odd prime densities $1/(p-1)$ and residue $-2$; parity is automatic. Choose sieve level $D=X^{1/2-\epsilon}$ and sift through $D^{1/2}$. The [linear sieve](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) at parameter 2 gives factor $e^\gamma$ times the local product, hence $(2S+o(1))/\log D$ in the limit of vanishing sieve accuracy error. Both log weights have scale $L$. Let the mesh and $\epsilon$ decrease after the large-$X$ limit to obtain (2). Summing the two signs bounds the absolute sum by $4A_{k,\theta}$ in these units.

## 2. Endpoint control with a fixed number of primes

We claim for each fixed $k\ge2$ that
$$
\limsup_X\frac{1}{\mathcal A}
\sum_{\substack{m\in I,\ n=m-2\ {\rm squarefree}\\
\omega(n)=k,\ P^-(n)\le X^\theta}} P(m)|W(n)|
\ll_k \theta(1+\log(1/\theta))^{k-2}. \tag{3}
$$
Pair subsets differing by the smallest prime $p$. The positive part is 1-Lipschitz, giving $|W(n)|\le 2^k\log p$. Write $n=bq$ with $q$ the largest prime, and $b$ the product of the other $k-1$ primes including $p$. Thus $q\ge(X/4)^{1/k}$, $Y=X/b\gg X^{1/k}$, and $q\le Y$. Only odd $b$ occur for large $X$.

At fixed $b$ count $q,bq+2$ both prime. An upper sieve gives
$$
\ll_k \frac{X}{bL^2}\prod_{\ell\mid b}\frac{\ell-1}{\ell-2}.
$$
Indeed sift through $Y^{1/(100k)}$ at level $Y^{1/2}$, with one forbidden class at 2, two at odd primes off $b$ and one at odd primes dividing $b$. Both target primes exceed the sifting threshold. Mertens and the dimension-two upper sieve give the bound, with total floor errors $O(Y^{1/2}\log Y)$ absorbed. The correction is at most $2^{k-1}$. This argument is only for fixed $k$.

Multiplying by $L2^k\log p$ and summing the other $k-2$ primes freely from $p$ to $X$ leaves, after normalization,
$$
\ll_k \sum_{p\le X^\theta}\frac{\log p}{pL}
\left(1+\log\frac L{\log p}\right)^{k-2}.
$$
On $\theta2^{-j-1}<\log p/L\le\theta2^{-j}$ the first factor sums to $O(\theta2^{-j})$ by the prime harmonic log sum, also when the interval reaches 2. Summing proves (3). Thus (2) holds without the cutoff for fixed $k$, by letting $\theta\downarrow0$.

## 3. The order of limits

Use only the mixed prime correlation in [REFLECTION.md](REFLECTION.md) or Paper II, with $\theta=\delta^{5/4}$. Rough nonsquarefree terms are negligible at fixed $\theta$. For fixed $K$ first take $X$ to infinity with $\delta$ fixed. The omitted rough counts above $K$ are a **finite** list at this stage, each bounded using (2). For counts through $K$ the cost of adding back the small primes tends to zero by (3) as $\delta$ decreases. The mixed correlation error $O(\sqrt\delta)$ vanishes as well. This proves the first inequality in (1). It also gives the directional refinement
$$
-4\sum_{k>K}A_k^+\le \liminf_X D_K(X)
\le\limsup_X D_K(X)\le 4\sum_{k>K} A_k^-,
\quad D_K=(T+\sum_{2\le k\le K} B_k)/\mathcal A-2 .
$$

## 4. An explicit conservative tail constant

Here are details for reproducing the constant in (1) from the absolute-mass proof of Paper I. Use $R=21/20$, $s=3/4$, $z=R^2/s=1.47$, $\beta=1.49$. In the notation of that proof $(\sum_{k\ge2}R^k A_k)^2\le UV$.
For $V$ use $E_1(x)\le1+\log^+(1/x)$, giving
$$
V\le z e^z\left((\beta-z)^{-1}+\int_1^\infty x e^{-x}dx\right)<400.
$$
For $U$ the integral there is bounded by
$$
\frac{2C_\beta}{\pi^2}\int_{0<v\le u}
(uv)^{\beta/2-2}s\sinh(sH)\,dv\,du,
\quad H=\log\frac{1+(u+v)^2}{1+(u-v)^2}.
$$
The prefactor is below 4 since $C_\beta\le4/(2-\beta)+4/\beta$. For $u\le1$ use $H\le4uv$ and $\cosh(3)<11$ to bound the integral on this piece by $33(2/\beta)^2$. For $u\ge1,v\le u/2$, use $H\le\log9$ and $H\le16v/u$ to bound it by $96(2/\beta)/(2-\beta)$. On the remaining piece use
$$
(uv)^{\beta/2-2}\le4u^{\beta-4},\quad
s\sinh(sH)\le5u^{2s}(1+(u-v)^2)^{-s}.
$$
The kernel integrates to at most 3 on the positive half-line by splitting at 1. This gives $60/(3-\beta-2s)$. In total $U<10^5$ and $\sum R^k A_k<10^4$. These bounds are deliberately loose. The [checker](check_fixed_counts.py) uses rational arithmetic for the last inequalities.

## 5. Parity test and research decision

At the limiting reference distribution with the factor-count multiplier $1-(-1)^{i+j}$ from [PARITY_TEST.md](PARITY_TEST.md), every even stratum next to a prime has twice its reference mass, and twins have zero mass. The limiting mixed composite score in that model is $2\sum_{k\ge2}(A_k^+-A_k^-)=2$ by Paper I. It obeys the upper bounds in (2). Thus the missing strict deficit is still parity sensitive. The useful change is that an estimate for finitely many unrestricted fixed counts would suffice; no uniformity in the number of factors is required at that step.

For the next attempt, keep the positive and negative strata separate. An estimate on the semiprime term alone needs a signed upper budget for the others. Ordinary one-variable energies cannot furnish it. A finite experiment should report the negative contribution alongside the positive one and the twin count separately; small residuals at finite $X$ do not verify (1).
