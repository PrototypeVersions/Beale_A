# A parity test for the composite-pair argument

Research note, December 13, 2026. This is an obstruction for specified types of information. It gives no counterexample to the twin prime conjecture. Its key limitation is that it preserves a congruence and a short relative distance while relaxing the exact shift.

## 1. What can survive when prime pairs disappear?

In the notation of [Fixed gap](FIXED_GAP.md), one can make a nonnegative probability model on pairs of actual integers in $I$ and $I-2$ with the following properties.

1. It gives zero probability to two primes.
2. At every fixed roughness cutoff, the normalized factor counts on the two sides have the same one-variable densities as in the sieve calculation. Their **joint** table, in the units of the bracket, is

$$
Q_{ij}(v,w)=\big(1-(-1)^{i+j}\big)b_i(v)b_j(w). \tag{1}
$$

3. The table satisfies the one-sided linear sieve bounds through the formal limiting exponent 1, and the two-sided error bounds used in the composite argument. At $v=w=8$ the composite ratio lies between $0.91797$ and $0.91799$ in the limit.
4. Even with this complete parity bias on rough pairs, the ordinary Liouville correlation is smaller than every fixed inverse power of $\log X$. More precise divisor and Fourier statements follow below.

The parity weight is motivated by [D. H. J. Polymath, Section 8](https://arxiv.org/pdf/1407.4897). The moving band of primes in Section 2 makes the unfiltered Liouville correlation cancel while leaving every fixed roughness table unchanged. No priority claim is made.

## 2. Construction and exact scope

Let $X$ grow, $L=\log X$, $W=\prod_{p\le\log L}p$ and $Y=\exp(\sqrt L)$. In particular $W\le L^2$ for large $X$ by the prime number theorem. Partition the integers of $I$ into $\lceil L\rceil$ consecutive blocks of sizes differing by at most one.

Under the reference probability $\mu_0$, draw $m$ uniformly from $I$. If it lies in block $J$, draw $n$ uniformly from $J-2$ subject to $n\equiv m-2\bmod W$. The correspondence $m\mapsto m-2$ matches the two class sizes exactly. Both marginals are uniform. Thus

$$
m-n\equiv 2\bmod W,\qquad |m-n-2|\ll X/L.
$$

The support allows many different gaps. In particular $\mu_0$ is **not** the uniform measure on the graph $n=m-2$.

Let $\lambda(k)=(-1)^{\Omega(k)}$ be the Liouville function and define

$$
\chi(k)=2\mathbf 1_{\text{no }p\in[Y,Y^2)\text{ divides } k}-1,
\qquad g(k)=\lambda(k)\chi(k).
$$

Change the probability by

$$
d\mu_1=Z^{-1}(1-g(m)g(n))\,d\mu_0,\qquad
Z=1-\mathbb E_0 g(m)g(n).
$$

The numerator takes values 0 and 2. We show $Z=1+O_A(L^{-A})$ for every fixed $A>0$. Both primes in our intervals would have $g=-1$, so their pair receives zero mass. For any fixed $v>1$, $Y^2<X^{1/v}$ eventually. Thus $g=\lambda$ on $R_v$.

**Comparison theorem.** Fix $0<\delta<1$ and $A>0$. Put $e(t)=\exp(2\pi i t)$. For any $|B(m)|\le1$ and any real-valued function $\alpha(m)$ set

$$
F_d(m,n)=B(m)\mathbf1_{d\mid n}e(\alpha(m)n).
$$

Then

$$
\sum_{d\le X^{1-\delta}}\ \sup_{B,\alpha}
\left|(\mathbb E_1-\mathbb E_0) F_d\right|\ll_{\delta,A}L^{-A}. \tag{2}
$$

Also for each fixed $K>0$,

$$
\sum_{d\le L^K}\ \sup_{B,\alpha}
\left|\mathbb E_1 F_d\,\lambda(n)\right|\ll_{K,A}L^{-A}. \tag{3}
$$

Both estimates hold with the roles reversed. The coefficient and frequency may vary with $d$. Taking $d=1$, $\alpha=0$, $B=\lambda$ in (3) gives the claimed cancellation. The reference in (2) is always $\mu_0$. In particular we do not claim that the exact shift satisfies (2) relative to $\mu_0$.

## 3. Proof of the comparison theorem

Here $H$ denotes any subinterval of $[1,X]$. All Fourier estimates are uniform in the real frequency $\beta$ and in $H$. Write $\mathcal R$ for the squarefree products of primes in $[Y,Y^2)$ including 1, and $\mu$ for the Möbius function. We use

$$
\sum_{r\in\mathcal R}\frac1r\ll1,\qquad
\sum_{\substack{r\in\mathcal R\\r>X^\eta}}\frac1r\ll_{\eta,A}L^{-A}
\quad(\eta>0\text{ fixed}). \tag{4}
$$

The first bound follows by the Euler product and the bounded sum of prime reciprocals in the band. In the second, $r$ needs more than $\eta\sqrt L/2$ factors. The exponential series tail with that bounded sum proves (4).

**Liouville with and without the band.** For $h=\lambda$ or $g$ and $d\le X^{1-\delta}$,

$$
\left|\sum_{\substack{n\in H\\d\mid n}}h(n)e(\beta n)\right|
\ll_{\delta,A} \frac{X}{d} L^{-A}. \tag{5}
$$

For $\lambda$, use complete multiplicativity and Davenport's uniform bound for Möbius sums, see [Green and Tao, (1.1)](https://arxiv.org/pdf/0807.1736). To see the passage to Liouville at scale $U=X/d$, use $\lambda(k)=\sum_{a^2\mid k}\mu(k/a^2)$. For $a\le U^{1/4}$ the scale $U/a^2\ge U^{1/2}$ permits the bound with any log saving, summable with weight $1/a^2$. At smaller interval endpoints one can use the trivial bound up to the square root of that scale and Davenport above it. The tail costs $O(U^{3/4})$.

If $d$ contains a band prime, then $g=-\lambda$ on its multiples. Otherwise use the exact expansion

$$
\chi(n)=2\sum_{\substack{r\in\mathcal R\\r\mid n}}\mu(r)-1 .
$$

The part $r>X^{\delta/2}$ is negligible by (4) since $(d,r)=1$ and the count of multiples is at most $X/(dr)$. For the other terms apply the Liouville bound just proved at modulus $dr\le X^{1-\delta/2}$ and sum with (4). This proves (5).

**The band sign alone.** For $d\le L^K$ we claim

$$
\left|\sum_{\substack{n\in H\\d\mid n}}\chi(n)e(\beta n)\right|
\ll_{K,A} \frac{X}{d}L^{-A}. \tag{6}
$$

Here no band prime divides $d$, so $\chi(dk)=\chi(k)$. Write $U=X/d$ and approximate $\beta d$ by $a/q$ in lowest terms with $q\le\lfloor\sqrt U\rfloor$ and $|\beta d-a/q|\le 1/(q\lfloor\sqrt U\rfloor)$ by Dirichlet approximation. Expand $\chi$ on $H/d$ and truncate at $r\le U^{1/10}$ using (4).

* If $q>1$ and $q\nmid r$, the distance of $\beta dr$ from the nearest integer is at least $1/(2q)$, hence each geometric sum is $O(q)$. This includes the constant term $-1$ with $r=1$. The total is $O(U^{3/5})$. Terms with $q\mid r$ can occur only if $q\in\mathcal R$ and $q\ge Y$. Their total is $O(U/q)$ by (4).
* If $q=1$, put $\tau=\beta d-a$. For each $r$, the sum on multiples of $r$ in $H/d$ differs from $r^{-1}\int_{H/d} e(\tau t)\,dt$ by $O(1+U|\tau|)=O(\sqrt U)$ by bounded variation. This costs $O(U^{3/5})$ in total. Restoring the tail in the integral coefficient gives, up to $O_A(L^{-A})$,

$$
2\prod_{Y\le p<Y^2}(1-1/p)-1=O_A(L^{-A}).
$$

Indeed the prime number theorem with arbitrary log savings and partial summation give $\sum_{Y\le p<Y^2}1/p=\log 2+O_A(L^{-A})$ and higher prime powers cost $O(1/Y)$. The relevant PNT follows already from the modulus-one case of [the Siegel–Walfisz theorem, Theorem 11.2](https://metaphor.ethz.ch/x/2018/hs/401-3100-68L/IANTnotes2018.pdf).

This proves (6). The distinction between the two ranges of $d$ is essential. If a band prime divides $d$, $\chi$ is constant on the multiples.

**Returning to the model.** Conditional on $m$, restrict the sum in (5) to the appropriate class modulo $W$ by additive character orthogonality. This is an average of $W$ frequency shifts and the estimate is uniform. The number of candidates for $n$ is $\asymp X/(LW)$. Dividing costs at most a fixed log power. Thus for every $A$, uniformly in $m$,

$$
\left|\mathbb E_0(\mathbf1_{d\mid n}g(n)e(\alpha(m)n)\mid m)\right|
\ll_{\delta,A}d^{-1} L^{-A}.
$$

The same statement holds for $\lambda$ and for $\chi$ in its shorter range. This proves the estimate for $Z$ by taking $d=1$. Expanding the density gives (2) using $\sum_{d\le X}1/d=O(L)$ and absorbing that factor by choosing a larger exponent. The normalization term is harmless since $\mathbb E_0\mathbf1_{d\mid n}\ll 1/d$. For (3), the unmodified term uses (5) with $\lambda$ and the modification uses $\lambda(n)g(n)=\chi(n)$ and (6). Reversing the conditional expectation proves the reverse direction.

## 4. Computing the rough-pair table

For a function on the pair write $\langle F\rangle_i=(L^2/S)\mathbb E_i F$ with $S=2\prod_{p>2}(1-1/(p-1)^2)$. Use $B_j(v)$ for the indicator of $R_v$ with exactly $j$ prime factors. Under $\mu_0$ the normalized pair count tends to $b_i(v)b_j(w)$.

Here are details of the local factors. For fixed $v>1$, in every block $J$ (or translated block) and reduced class $a\bmod W$,

$$
\sum_{\substack{k\in J\\k\equiv a\bmod W}}B_j(v)(k)
=\frac{|J|}{\varphi(W)L}(b_j(v)+o(1)).
$$

For $j=1$ this is Siegel–Walfisz. For larger $j$ count ordered tuples as in [Composite correlations, Section 2](COMPOSITE_BANDS.md), holding the product $r$ of the first $j-1$ primes fixed. Repeats cost $O_v(X^{1-1/v})$ even before the residue restriction. All factors are units modulo $W$. For $r\le X^{1-1/v}$ the last prime has scale $X/r\ge X^{1/v}$ in a specified reduced class, with the interval clipped below at $X^{1/v}$. Siegel–Walfisz gives error $O_{v,A}((X/r)L^{-A})$, summable since the prime harmonic mass is bounded. The transition region $r\asymp X^{1-1/v}$ has vanishing harmonic mass (fix all but one of its prime factors), and its main term is bounded using interval length $|J|/r$. The remaining integral is the same density integral because $\log k=L+O(1)$ across all blocks. These bounds absorb the block and class losses since $W\le L^2$.

Within a block the residue of $m$ is asymptotically uniform, with each class having relative error $O(W/|J|)$. Conditioned on that residue, the two coordinates are independent within the matched classes. For both classes to be reduced there are $p-2$ choices at each odd prime dividing $W$ and one choice at 2. After multiplying the two densities, the resulting local correction is

$$
2\prod_{2<p\le\log L}\frac{p(p-2)}{(p-1)^2}\longrightarrow S.
$$

This proves the reference limit. Under $\mu_1$ the multiplier is exactly $1-(-1)^{i+j}$ before normalization for sufficiently large $X$. This proves (1) for any two fixed cutoffs. The one-variable masses also persist by (2) at $d=1$ in both directions. The same construction works for any finite collection of cutoffs.

## 5. Comparison with the actual sieve inequalities

In this section subscripts on $l,u$ always denote sieve exponents. Let $r_v=\sum_j(-1)^{j-1}b_j(v)$ and $M_v=\sum_j b_j(v)$. Then $M_v-r_v=l_1(v)$ and $M_v+r_v=u_1(v)$. For $1/v<\theta\le1$,

$$
l_\theta(v)\le M_v-r_v\le M_v+r_v\le u_\theta(v).
$$

For completeness, $f(s)\le1\le F(s)$ follows by applying the linear sieve to independent prime-divisibility bits of probabilities $1/p$ with exact local densities and taking the limiting bounds. The delay equations then give $f'(s)=(F(s-1)-f(s))/s\ge0$ for $s>2$ and $F'(s)=(f(s-1)-F(s))/s\le0$ for $s>3$. The initial intervals have the same monotonicity. Thus $r_v\ge0$ and the claim follows by evaluating at $s=\theta v,v$.

By (1) every row of positive mass $b_i(v)$ has rough-partner sum divided by its mass equal to $M_w+(-1)^i r_w$. This includes the prime row and is stable under nonnegative mixtures. The two-rough total is $M_v M_w-r_v r_w$. Since both individual sieve errors are at least the corresponding $r$, this satisfies (2) of [Fixed gap](FIXED_GAP.md) and its reversed version. For the composites at 8 the ratio is

$$
\frac{\langle C_8(m)C_8(n)\rangle_1}{c_8^2}
\longrightarrow 1-\frac{(1-r_8)^2}{c_8^2}.
$$

The [directed numerical check](check_fixed_gap.py) places this limit strictly between $0.91797$ and $0.91799$. The same script tests the finite weight formula, its normalizer and the parity multiplier with a toy band below a fixed cutoff. Only the argument above addresses the limit.

**What this rules out.** All the displayed rough-table inequalities, even at their ideal linear-sieve levels, allow zero prime pairs. The same model also passes the unfiltered cancellation tests (3). In contrast, under $\mu_1$ every rough pair of positive weight has $\lambda(m)\lambda(n)=-1$. The restriction to rough pairs fundamentally changes the parity test.

**What remains available.** The model does not enforce $n=m-2$, or all the local identities implied by that equation. For example the phase $e((m-n-2)/W^2)$ equals 1 at the exact shift. Its average here tends to zero by a geometric sum on each class and (2) at $d=1$. The construction therefore leaves open methods exploiting the exact shift. It also says nothing about logical implications from abc.
