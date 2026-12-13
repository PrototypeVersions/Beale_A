# Reflection after marking a prime on each side

Research draft, 13 December 2026. This applies the method of [INWARD.md](INWARD.md) directly to the determinant. It uses the energy and upper-sieve arguments there, independently of the Chen-type bound in [DETERMINANT.md](DETERMINANT.md). The analytic estimates below require independent review.

## 1. Statement

Write $I=(X/3,2X/3]$, $L=\log X$, $S=2\prod_{\ell>2}(1-(\ell-1)^{-2})$ over primes. Fix a sufficiently small $\theta>0$ and put

$$
Z=X^\theta,\quad \mathcal M=\{p\text{ prime}:X^{\theta/4}<p\le X^{\theta/2}\},
\quad H=\log 2,\qquad B_0=SH^2 X/(3L^2).
$$

Use $X\to\infty$ first and then $\theta\downarrow0$. The mark range moves with $\theta$. A marked integer $n=pq$ has $p\in\mathcal M$ and all factors of $q$ above $Z$. This representation is unique. Keep $q$ squarefree. On these integers set

$$
T(n)=P(q),\qquad J(n)=W(q)-P(q),\qquad A=T+J,
$$

and set all three to zero elsewhere. $P(q)$ is $\log q$ on primes and zero otherwise, and $W$ is the weight of [REFLECTION.md](REFLECTION.md). Thus $J$ is supported on cofactors with positive even factor count. Its nonzero arguments $n$ have **odd** count at least three. For $q=uv$ with primes $u<v$, $J(n)=2\log u$.

Use $(U,V)=3\sum_{n\in I} U(n)V(n-2)/(SH^2X)$ and write $\simeq$ for vanishing absolute difference in iterated limit superior. The proposed formulas are

$$
(A,A)\simeq4,\qquad (T,A)\simeq(A,T)\simeq2,
\qquad \boxed{(T,T)\simeq(J,J)}. \tag{1}
$$

Let $N$ count $pq-rs=2$, $pq\in I$, $p,r\in\mathcal M$, $q,s$ prime. Since $\log q/L,\log s/L=1+O(\theta)+O(1/L)$, the last identity gives $N/B_0\simeq(J,J)$ once boundedness is established below. This replaces two prime cofactors by two signed even-count cofactors on the **same determinant**, with no counts of primes left in the cofactor weights. It does not prove positivity or a result for an arbitrary prescribed window.

## 2. Moving the cutoff with a mark present

Put $h=\sqrt\theta$. Define $G$ on the same marked support by averaging $W_\tau(q)$ from INWARD over $h\le\tau\le2h$ using the original $L$. We claim that $A$ can be replaced by $G$ in the first three brackets in (1). Here are the details needed because applying an unmarked tail estimate to $n$ would incorrectly treat the mark as its least cofactor prime.

**Energies.** Measure the bins of $\log P^-(q)/L$, not of $\log P^-(n)/L$. For fixed $p$ the simplex of cofactor exponents has total $u=1-\log p/L$ up to $O(1/L)$. Rescaling it to total 1 changes the normalized energy by a factor $u$ times $1/p$ relative to the original interval, and the profile translation becomes $\tau/u$. Indeed the prime number theorem contributes $1/(pu)$ and the squared profile contributes $u^2$. Endpoints of the cofactor bins rescale by $1/u$. The fixed-count prime sums are uniform here by compactness, or by partitioning the mark exponent into a fixed mesh and then shrinking it. Summing $1/p$ gives $H+o(1)$.

Since $u\ge1-\theta/2$, the proof of (3) of INWARD works with $h/u$ in place of $h$. Thus in units of $XL/3$, the limiting squared mass of $A$ or $G$ in a bin $(a,2a]$ is $O(a)$, and on counts of $q$ at most $(3/2)\log(1/a)$ it is $O(a^{1.05})$ for small $a$. For the second assertion remove the $3/4$ tilt at the original threshold and use $(a/u)^{3/2}\ll a^{3/2}$. Prime cofactors lie in the top bin. The full squared mass of $A-G$ is $O(h)$ and those of $A,G,T$ are $O(1)$.

**Sieve transfer.** The counterpart of (3) of [UNIFORM_TAIL.md](UNIFORM_TAIL.md) is as follows. For $V$ one of these squared weights restricted by cofactor bin and count, and $M_V$ its limiting normalized energy, one has for a shift $c=\pm2$ and the corresponding interval $I$ or $I-2$

$$
\limsup_X\frac3X\sum_n V(n)
\sum_{\substack{r\in\mathcal M\\r\mid n+c}}
R_{X^b}((n+c)/r)
\sum_{\substack{d\in\mathcal D\\d\mid(n+c)/r}}1
\ll \frac{M_V}{b}\limsup_X\sum_{d\in\mathcal D}\frac1{\varphi(d)}. \tag{2}
$$

Here $\theta\le b\le1/2$, $R_y$ means all factors exceed $y$, and the divisor family is squarefree through $X^{1/5}$ with factors above $X^b$, as in that note. We only need families of bounded reciprocal mass at fixed parameters.

To see this, form the rectangular upper approximation of UNIFORM_TAIL with largest cofactor prime $v$ in a dyadic interval and first variable $m=n/v$ **including** the mark. For composite cofactors $m$ determines the mark and the remaining cofactor primes. Use the squared supremum of the weight evaluated on $(m/p)v$ as $v$ varies across the block. If $q$ itself is prime then $m=p$ and use the prime profile directly. Oscillation of the unsquared weight is $O_\theta(1)$ and ties between the two largest cofactor primes still have negligible mass. Both block lengths are $\gg X^{\theta/4}$, also for the prime cofactor case. The conductor argument there therefore gives total absolute progression error $o_\theta(X)$ to level $X^{1/4}$. It includes nonsquarefree moduli by $1/\varphi(fk)\le1/(\varphi(f)\varphi(k))$ for modulus $fk$ and conductor $k$. The principal correction costs $O_\theta(X^{1-\theta/4}L^{O(1)})$ using the lower bound for **all** factors, including the mark.

For each $r,d$ sift the shifted cofactor through $X^{\min(b,1/1000)}$ with level $X^{1/25}$. The modulus is $rde$ for a sieve divisor $e$, below $X^{1/4}$ for small $\theta$. The part above $X^b$ determines $d$, and there are at most $4/\theta$ possible marks $r$ per modulus, acceptable on the little-oh error only. The full main density is $1/\varphi(rd)$ times local sieve densities $1/(\ell-1)$ at odd primes except $1/r$ at $r$ if included, since the modulus can contain $r^2$. The prime 2 is automatic. The change at $r$ costs $1+o_\theta(1)$, and $\sum_r1/\varphi(r)\to H$. This proves (2) with an absolute main constant.

Now repeat the two-bin argument of UNIFORM_TAIL §4. On the side with smaller bin endpoint $a$, low cofactor counts save $a^{1/20}$ on that square. For high counts choose $\lfloor\log(1/a)/5\rfloor$ factors of the cofactor, excluding the mark. The product of all cofactor factors is below $X$, so the same subset bound applies. Use (2) on the opposite square to save $a^{1/20}$ there. After Cauchy–Schwarz and summation the contribution with either cofactor least exponent at most $\eta$ is $O(\eta^{1/50})$. On the remainder use (2) with $\{1\}$, $b=\eta$ and the difference energy to get $O(\sqrt h/\eta)$ as in INWARD. Taking $\eta=h^{1/4}$ proves the replacement and also bounds $(T,T)$.

## 3. Computing the inward brackets

For $p\in\mathcal M$ put $u_p=1-\log p/L$ and

$$
g_p(t)=h^{-1}\int_h^{2h}(u_p-2t-\tau)_+\,d\tau,
\quad D=X^{(1-h)/2},\quad Y=X^{h/4}.
$$

Drop the squarefree condition for this calculation only. A cofactor divisible by a prime square above $Z^2$ costs $O_\theta(X^{1-\theta}L^2)$ in an unnormalized bracket. In $G$ replace $\log q$ by $L u_p$ at cost $O_\theta(1)$ per argument. There are $O_\theta(X/L^2)$ marked pairs with rough cofactors by counting the progressions modulo $pr$ and upper sieving both cofactors as below. Thus the replacement costs $o_\theta(X)$. The divisor expansion of $G$ on $n=pq$ is now

$$
L R_Z(q)\sum_{d\mid q,\ d\le D} R_Z(d)\mu(d)g_p(\log d/L).
$$

For $b(d)=d$ or $\varphi(d)$ the coefficient sum with denominator $b(d)$ is $2e^\gamma\theta+O_N(\theta^N)+o_\theta(1)$ for every fixed $N$, uniformly in $p$, by the Dickman calculation of [TWIN_LONG §2](TWIN_LONG.md). The endpoints $(u_p-\tau)/2$ stay above $1/4$ and the slope is $-2$. Absolute harmonic mass is $O(1/\theta)$ in the limit.

**Two inward profiles.** For $p\ne r$ and cofactor divisors $d,f$ we have $pd\mid n$, $rf\mid n-2$, hence require $(d,f)=1$. At odd sieve primes other than $p,r$ there are two forbidden classes for the two cofactors in this progression. At $p$ only $n/p$ can vanish and at $r$ only $(n-2)/r$ can vanish, so the densities there are $1/p,1/r$. At 2 there is one class. These changes at the marks cost $1+o_\theta(1)$ in the product. CRT errors through level $Y$ sum with the outside weights to
$$
O(L^3 X^\theta D^2Y)=o_\theta(X)
$$
since $\theta<3h/4$. The sum over $p,r$ uses their product count at most $X^\theta$. The diagonal and common cofactor divisors are negligible in the main term by the convergent prime-square tail. The product through $Z$ is asymptotic to $Se^{-2\gamma}/(\theta L)^2$. Together with the two harmonic sums and the two mark masses this gives $(G,G)\simeq4$.

**One prime cofactor.** Fix $p$ with $n=pq$ and $q$ prime. For $r\ne p$ and $f$ from the profile of $s=(n-2)/r$, the condition with sieve divisor $e$ is $pq\equiv2\bmod rfe$. Omit $p$ from the sieve since $p\nmid n-2$. At $r$ use density $1/r$ and elsewhere $1/(\ell-1)$ for odd sieve primes. For fixed $p$ use [maximal Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf) and partial summation at scale $X/p$ with prime weight $\log q$. Indeed
$$
rfe\le X^{\theta/2}DY
=X^{1/2+\theta/2-h/4}
\le (X/p)^{1/2} X^{-(h-3\theta)/4}.
$$
This saves a fixed power at fixed sufficiently small $\theta$. The part above $Z$ determines $f$, and each modulus admits $O_\theta(1)$ choices of $r$, so arbitrary log savings handle the outer $L$ and endpoint errors. Sum over $p$ with harmonic cost $H+o(1)$. For the reversed bracket the residue changes sign, still reduced. The prime mass at fixed $p$ is asymptotic to $X/(3p)$ and the progression denominator for $r,f$ is $\varphi(r)\varphi(f)$. The odd-prime product is asymptotic to $Se^{-\gamma}/(\theta L)$. This gives $(T,G)\simeq(G,T)\simeq2$.

Both calculations apply upper and lower sieves before multiplying by signed coefficients. The [fundamental lemma, Ford Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf) costs at most $O(\theta^{-4}\exp(-c h/\theta))$ in normalized units by the absolute harmonic bounds. This tends to zero. Expansion of $(A-T,A-T)$ proves (1).

## 4. The remaining sign

For squarefree cofactors put $D_*(pq)=\mu(q)W(q)$ on the marked support. Then $D_*=J-T$. In particular

$$
\frac{N}{B_0}\simeq 1+\tfrac14(D_*,D_*).
$$

This follows by expanding $(A-2T,A-2T)$. A strict lower bound above $-4$ by a fixed amount in this normalization would give a positive count on the scale $X/L^2$ for sufficiently small fixed windows. This is an equivalent target in the iterated limit and is **not** an independent lower bound.

One unconditional consequence of the proposed estimates is a dichotomy. Since $(T,T)+(T,J)\simeq2$, at least one of $(T,T)$ and $(T,J)$ is at least $1-o(1)$ in the iterated sense. The second alternative can carry the entire contribution. In the formal opposite-parity model the two marks flip both parities, preserving opposition. It assigns zero to $(T,T)$ and $(J,J)$ and 2 to each mixed bracket, giving $(D_*,D_*)=-4$. Thus this test still permits failure of the desired bound. Even success for the four prime entries would not by itself prove twin primes.

Run `python check_marked.py` for local residue checks, a toy determinant enumeration and exponent inequalities. The toy marks use a fixed cutoff for finite coverage only. These checks do not verify the asymptotic argument.
