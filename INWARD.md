# Moving the reflection cutoff inward

Research draft, 13 December 2026. The purpose is to handle a semiprime on one side of the exact shift **before** expanding the reflected divisor sum on the other. This also gives a proposed alternative proof of the iterated-limit reduction in [REFLECTION.md](REFLECTION.md). It uses the methods of [UNIFORM_TAIL.md](UNIFORM_TAIL.md) §§2–4 but neither its §5 nor the correlation formulas of REFLECTION. It needs independent review.

## 1. A signed comparison for the determinant

Use $I,L,S,P,W,E_\theta$ as in the earlier notes. Normalize brackets by
$\langle U,V\rangle=3\sum_{m\in I}U(m)V(m-2)/(SX)$.
Write $F=R_{X^\theta}W$, $B$ for the rough squarefree semiprime part and $H=E_\theta-B$. Write $\simeq$ when the limit as $\theta\downarrow0$ of the limit superior in $X$ of the absolute difference is zero.

The estimates proposed below are

$$
\langle F,F\rangle\simeq4,\qquad
\langle F,P\rangle,\ \langle P,F\rangle\simeq2,\qquad
\langle F,B\rangle,\ \langle B,F\rangle\simeq 4\log 2. \tag{1}
$$

Each entry in a list has the indicated value. At fixed $\theta$, rough nonsquarefree arguments cost $o_\theta(X)$ in unnormalized brackets by the usual prime-square count and $O_\theta(L)$ weight bound. Thus $F=P+B+H$ for this purpose. Expansion gives

$$
\boxed{\langle B,B\rangle-\langle P+H,P+H\rangle\simeq 8\log 2-4=1.54517744\ldots} \tag{2}
$$

and $\langle E_\theta,E_\theta\rangle\simeq\langle P,P\rangle$. In (2) the leftmost bracket counts $pq-rs=2$ with weights $4\log p\log r$ for $p<q,r<s$. This uses **all** rough semiprimes, not the narrow exponent window of [DETERMINANT.md](DETERMINANT.md). Positivity of the second bracket is unknown. The comparison does not give a lower bound for the first by itself.

## 2. Average the cutoff

Set $h=\sqrt\theta$ and

$$
W_\tau(n)=\sum_{d\mid n}\mu(d)(\log n-2\log d-\tau L)_+,\qquad
G(n)=R_{X^\theta}(n)\frac1h\int_h^{2h} W_\tau(n)\,d\tau.
$$

The claim is that $F$ may be replaced by $G$ in (1), with error tending to zero in the stated order. Simply bounding the pointwise error by $2^{1/\theta}hL$ would fail. Also odd composite counts need to be included for $G$.

### Simplex estimates for the translated profile

On the positive simplex $\sum x_i=1$ let $w_\tau(x)=\sum_{\epsilon_i=\pm1}(\prod_i\epsilon_i)(\sum_i\epsilon_i x_i-\tau)_+$ and $\bar w=h^{-1}\int_h^{2h}w_\tau\,d\tau$. Use $d\sigma_k=dx_1\cdots dx_{k-1}/\prod x_i$. For $U=w_0$ or $\bar w$ and $s=1,3/4$ we need

$$
\sum_{k\ge2}\frac{s^k}{k!}\int_{\min x_i\le 2a} U^2d\sigma_k\ll a^{3-2s},
\qquad
\sum_{k\ge2}\frac1{k!}\int(\bar w-w_0)^2d\sigma_k\ll h. \tag{3}
$$

The first estimate is for $0<a\le1/2$. Both sums include odd counts. At fixed roughness the corresponding normalized integer energies follow by prime harmonic summation as in [REFLECTED_CELLS §2](REFLECTED_CELLS.md). Only finitely many counts occur then.

For clarity, the orthant argument now requires averaging the translation. By Jensen it suffices to average the squares. Pass to the positive orthant with measure $\prod e^{-x_i}dx_i/x_i$ and average $\tau$ over $[h/2,2h]$ instead. This upper bounds the desired simplex average up to an absolute factor. Indeed on total radius $1/2\le r\le1$ one has $w_\tau(rx)=r w_{\tau/r}(x)$ and $[rh,2rh]\subset[h/2,2h]$. The small-coordinate condition is preserved on scaling down. The same argument applies to differences and the untranslated case.

For $k\ge2$ the constant and linear terms cancel, giving
$$
w_\tau(x)=-\frac1\pi\int_0^\infty
\operatorname{Re}(i^k e^{-iu\tau})\prod_j 2\sin(ux_j)\,\frac{du}{u^2}.
$$
After squaring and integrating unmarked coordinates, each contributes
$J=\log((1+(u+v)^2)/(1+(u-v)^2))\ge0$ as in [REFLECTED_ENERGY §2](REFLECTED_ENERGY.md). Absolute interchange at each fixed count follows from the same sine majorant there. The new phase has modulus at most one. Marking a coordinate $x\le2a$ leaves at least one unmarked coordinate, so the count sum is bounded by a constant times

$$
\int_0^{2a}\frac{dx}{x}
\iint_{u,v>0}\frac{\min(1,ux)\min(1,vx)}{u^2v^2}(e^{sJ}-1)\,du\,dv.
$$

Use $e^{sJ}-1\le2\sinh(sJ)$. The three regions in UNIFORM_TAIL §2 give $O(a^{3/2})$ for $s=3/4$. For $s=1$ the near-diagonal bound becomes $\int_1^\infty\min(1,ux)^2u^{-2}du\ll x$, and the other two bounds are $O(x^2(1+|\log x|))$ for $x\le1$. This proves the first estimate.

For the difference, each phase difference is $O(\min(1,hu))$ or its $v$ analogue. Bound the count sum by $e^J-1=4uv/(1+(u-v)^2)$. The remaining bound is

$$
\ll\iint_{u,v>0}\frac{f_h(u)f_h(v)}{1+(u-v)^2}\,du\,dv
\ll \|f_h\|_2^2\ll h,\qquad f_h(u)=\min(h,1/u),
$$

by the integrable convolution kernel. This proves (3). Primes separately have normalized squared difference $O(h^2)$.

### Transfer to the exact shift

Here are details on the use of UNIFORM_TAIL to avoid assuming that its even-count result applies unchanged. For $F,G,B$ on composite arguments, (3) gives bin energy $O(a)$ and energy $O(a^{1.05})$ for counts at most $(3/2)\log(1/a)$, by removing the tilt. The distribution bound (3) of UNIFORM_TAIL holds with any of their squared weights, or $(F-G)^2$. In the rectangular majorant replace the unsquared weight by the corresponding function of the largest prime, taking the supremum of its absolute value before squaring. Its oscillation on a dyadic interval is $O_\theta(1)$ by the Lipschitz bound, and the boundary and repeated-prime estimates are unchanged. Rough prime squares and other nonsquarefree arguments are discarded in the actual brackets first. For the separate prime weight $P$ the same distribution bound follows directly by maximal Bombieri–Vinogradov and partial summation with $(\log p)^2$ in place of the block argument. Put primes in a separate bin with endpoint $1/2$.

Thus for any two of $F,G,B,P$ the absolute contribution where either least exponent is at most $\eta\ge\theta$ is $O(\eta^{1/50})$ in normalized limit superior. Indeed orient by smaller bin endpoint $a\le b$. The low-count bound gives $O(\sqrt{a^{1.05}b/(ab)})$ by Cauchy–Schwarz. For high counts on side $a$ the subset count of UNIFORM_TAIL §4 saves $a^{1/20}$ on the opposite square, giving the same $O(a^{1/40})$ per box. Sum the boxes as there. On the remainder both neighbors are rough through $X^\eta$. The distribution bound with divisor family $\{1\}$ and (3) give $O(\sqrt h/\eta)$ for a bracket with one difference and one ordinary weight. Sum the disjoint energy bins before Cauchy–Schwarz. Taking $\eta=h^{1/4}$ proves the replacement claim, also for the two replacements in the self-bracket.

## 3. Computing the inward brackets

On $I$ and $I-2$ replace $\log n$ by $L$ inside $G$ at pointwise cost $O_\theta(1)$ on rough support. The two-dimensional upper sieve gives $O_\theta(X/L^2)$ rough pairs so this costs $o_\theta(X)$ per unnormalized bracket. Write

$$
g(t)=h^{-1}\int_h^{2h}(1-2t-\tau)_+\,d\tau,\qquad
D=X^{(1-h)/2},\quad Z=X^\theta,\quad Y=X^{h/4}.
$$

The new weight is $L R_Z(n)\sum_{d\mid n,d\le D} \mu(d)R_Z(d)g(\log d/L)$. For $b(d)=d$ or $\varphi(d)$ let $J_b$ denote its coefficient sum divided termwise by $b(d)$, omitting $L$ and $R_Z(n)$. By [TWIN_LONG §2](TWIN_LONG.md), for every fixed $N$,

$$
J_b=2e^\gamma\theta+O_N(\theta^N)+o_\theta(1).
$$

Indeed the signed cumulative measure is $\rho(t/\theta)$, and for a single translation integration by parts gives $2\int_0^{(1-\tau)/2}\rho(t/\theta)\,dt$. All endpoints stay above $1/4$ for small $\theta$. The absolute sum is $O(1/\theta)+o_\theta(1)$.

### Two inward weights

For $d\mid m$, $r\mid m-2$ as above require $(d,r)=1$. Sieve $m(m-2)$ through $Z$ at level $Y$ with densities $1/2$ at 2 and $2/\ell$ at odd primes. At a squarefree sieve modulus $e$ CRT costs $O(2^{\omega(e)})$ per divisor pair, since $dr$ is rough. Thus even with the weights the total remainder is $O(L^3D^2Y)=o_\theta(X)$. Apply upper and lower bounds before signed summation. The fundamental lemma error after normalization is $O(\theta^{-4}\exp(-c h/\theta))$ using the absolute harmonic bounds. Dropping coprimality in the main term costs $o_\theta(1)$ since any common prime exceeds $Z$ and the harmonic pair cost is bounded by $O_\theta(\sum_{\ell>Z}\ell^{-2})$. Hence the normalized main term is
$$
\frac{L^2}{S}\left(\tfrac12\prod_{2<\ell\le Z}(1-2/\ell)\right)J_{\rm id}^2\simeq4.
$$

### An inward weight against a prime or semiprime

Let $A=P$ or $B$ on the opposite side. Its mass divided by $X/3$ tends to $m_A=1$ or $2\int_\theta^{1/2}dt/(1-t)$ respectively, by the prime number theorem. For $d$ as above, the condition on $A$ is a reduced residue $\pm2\bmod d$. Sieve the argument of $G$ by odd primes through $Z$ at level $Y$, with densities $1/(\ell-1)$. The prime 2 is automatic. Each modulus $de$ occurs once, and
$$
DY=X^{1/2-h/4}.
$$
For $P$ apply [Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf) and partial summation. For $B$ the following approximation suffices.

Write $n=pq$ with $Z<p<q$, of weight $2\log p$. Partition both primes into intervals of ratio $1+\epsilon$, with fixed $\epsilon>0$. Enclose the product range and ordering by inner and outer unions of boxes. Within a box keep the exact weight on $p$. The difference in mass is $O(\epsilon X)+o_{\theta,\epsilon}(X)$ by the prime number theorem on the enlarged endpoint intervals and the vanishing simplex mass at equal exponents. The finitely many logarithmic ranges produce $O_\epsilon(L^2)$ boxes. For each union the sum of absolute progression errors through $DY$ against its full mass divided by $\varphi(de)$ is $o_{\theta,\epsilon}(X/L^2)$. Use the conductor proof of UNIFORM_TAIL §3 with prime lengths $U,V\gg X^\theta$, $UV\asymp X$ and coefficients bounded by $2L$. The large-conductor terms for $R\ge L^{40}$ cost per dyadic conductor, box and complementary modulus $f$ at most
$$
\ll \frac{L^4}{\varphi(f)}(X/R+X^{1-\theta/2}+R\sqrt X),
$$
which suffices since $R\le DY$. Small conductors use Siegel–Walfisz on the unweighted prime and the principal correction costs $O_{\theta,\epsilon}(X^{1-\theta} L^{O(1)})$ since both primes exceed $Z$. Apply the sieve to the two nonnegative approximations before multiplying by signed coefficients. The main-term width after summing absolutely is $O_\theta(\epsilon)+o_{\theta,\epsilon}(1)$ in normalized units, so let $\epsilon$ decrease at fixed $\theta$ after taking limit superiors.

By the [fundamental lemma, Ford Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf), the mixed normalized main term in either orientation is
$$
\frac{m_A L}{S}\prod_{2<\ell\le Z}(1-1/(\ell-1)) J_\varphi
$$
up to $O(\theta^{-2}\exp(-c h/\theta))+o_\theta(1)$ in the limit-superior sense. Mertens gives $2m_A$ in the iterated limit. This completes (1). No assertion about distribution past the square root or an explicit $O(\delta^{1/2})$ error from the old parameters is needed here.

## 4. What the comparison leaves open

Writing $m=2\log2$, the even composite signed masses in [REFLECTED_CELLS](REFLECTED_CELLS.md) sum to 1 and the semiprime mass is $m$. In the opposite-parity model of [PARITY_TEST](PARITY_TEST.md), even–even and prime–prime contributions vanish, and prime–even terms double. In this formal model $\langle P+H,P+H\rangle$ is $4(1-m)$, cancelling the positive constant in (2) exactly. The model relaxes the exact shift and is a test of inference only.

A sufficient next target for semiprime pairs is therefore a strict improvement over $4(1-m)$ for this **combined** bracket along an unbounded sequence, by a fixed amount surviving the cutoff limit. It would still leave the passage to twin primes open. For the latter, another combination follows from (1). Put $U=P-F/2$. Then $\langle U,U\rangle\simeq\langle P,P\rangle-1$. Proving a strict lower bound above $-1$ for this centered bracket would suffice, but the identities alone permit equality in the limit.

Run `python check_inward.py` for rational checks and a separate finite Fourier-series comparison of translated profiles. This does not check the distribution theorems or the limiting arguments.
