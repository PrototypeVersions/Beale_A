# Prime-factor lists on both ends of an exact shift

Research draft, 13 December 2026. This continues [BOUNDARY.md](BOUNDARY.md) and [MIXING.md](MIXING.md). It uses a two-coordinate Kubilius model. The method is related to [Ford on shifted primes](https://www.ford126.web.illinois.edu/wwwpapers/Kubiliusshift.pdf) and [A Kubilius model for sieve-theoretic sequences](https://link.springer.com/article/10.1007/s10476-026-00178-w). No novelty or independent certification is claimed. The argument below gives the local calculation for this graph directly.

## 1. Information retained

Use $I=(X/3,2X/3]$, $L=\log X$, $P=X^{\theta/4}$, $Z=X^\theta$, $H=\log 2$, and $S=2\prod_{\ell>2}(1-(\ell-1)^{-2})$ over primes. A uniform oriented edge has
$$
n=pq\in I,\qquad n-2=rs,
$$
where the marks $p,r$ are primes in $(P,P^2]$, and $q,s$ are squarefree with all factors above $Z$. We can use the trimmed graph of BOUNDARY throughout. Take $X\to\infty$ first, followed by $\theta\downarrow0$. Put
$$
T=\log(1/\theta),\qquad \delta=c\frac{\log T}{T},\qquad Y=X^\delta,\qquad 0<c<1/2
$$
with $c$ fixed. Assume $\theta$ small enough that $\theta<\delta<1/10$. Define $D(q)=\prod_{Z<\ell\le Y,\ \ell\mid q}\ell$. Knowing the product is equivalent to knowing the entire list, including the individual primes. Write $D_1=D(q),D_2=D(s)$ and $I_1,I_2$ for the two prime indicators.

Let $\nu$ be the law of a product taking each prime in $(Z,Y]$ independently with probability $1/\ell$. Write $\mathcal L$ for law and use total variation distance (half the sum of absolute discrepancies). The proposed bounds, with limit superior in $X$ understood, are
$$
\begin{aligned}
d_{\rm TV}(\mathcal L(D_1,D_2),\nu\otimes\nu)
  &\le \theta^{1/c+o(1)},\\
d_{\rm TV}(\mathcal L(D_2\mid I_1=1),\nu),\
d_{\rm TV}(\mathcal L(D_1\mid I_2=1),\nu)
  &\le \theta^{1/(2c)+o(1)}. \tag{1}
\end{aligned}
$$
The model $\nu$ varies with $X$. The $o(1)$ in the exponents tends to zero with $\theta$. These errors are respectively $o(\theta^2)$ and $o(\theta)$. In particular, a set selected by **any** rule on this list with degree mass $a\asymp\theta$ has internal edge fraction $a^2+o(\theta^2)$. This allows count, parity, size and identity tests on the visible factors simultaneously. The sets of primes themselves do not qualify.

As an example, the sign $(-1)^{\omega(D)}$ has model mean $\prod_{Z<\ell\le Y}(1-2/\ell)\sim(\theta/\delta)^2$ at fixed parameters. The proportion of edges with equal visible signs is therefore $(1+(\theta/\delta)^4)/2+o(\theta^2)$ in the stated order. Full Liouville signs also involve the unobserved quotient.

## 2. Model tails and variable sieve levels

Let $U=1/\delta$. In all bounds below a factor $U^{O(1)}$ is absorbed into $\exp(o(U\log U))$. For $j=1,2$ independent model products $d_i$, put $v=\log(\prod_i d_i)/L$. Uniformly for $0\le t\le1$,
$$
\mathbb P(v\ge t)\le \exp(-t U\log U+O(U))+o_{\theta}(1). \tag{2}
$$
Indeed the exponential moment with parameter $U\log U$ has log at most $j\sum_{Z<\ell\le Y}(\exp(U\log U\log\ell/L)-1)/\ell$. Prime harmonic summation bounds its limit by $j\int_0^1 (U^x-1)dx/x\le j(U-1)$ by convexity. The same bound holds if a prime is assigned to at most one of two sides, each with probability $1/\ell$.

Here is the error accounting used twice below. Let $a=1$ or $1/2$ be the available distribution exponent before losses, $b=a-\sqrt\delta$. For products with $v\le b-2\delta$ use sieve level $X^b/\prod_i d_i$. The sieve parameter is $\sigma=(b-v)U\ge2$. The [fundamental lemma, Ford Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf) gives relative error at most
$$
\exp(-\sigma\log U+o(U\log U))
$$
uniformly, since $\sigma\log(U/\sigma)=O(U)$ and the dimension is bounded. For bounded $\sigma$ one can use a constant error. Divide $v$ into intervals $[i/U,(i+1)/U)$, apply (2) at the lower endpoint and the error bound at the upper endpoint. The sum of model mass times relative error is at most
$$
\exp(-(a-o(1))U\log U). \tag{3}
$$
The omitted model tail satisfies the same bound by (2). The actual tail need not be estimated by assuming independence. Subtract the sum of retained masses from the actual total, evaluated by sieving with no lists prescribed through $Z$. The total relative error there is $\exp(-\Omega(\theta^{-1}\log(1/\theta)))+o_\theta(1)$ using any fixed available level exponent, hence negligible. This bounds the actual tail as well. Finally $U\log U=(1/c+o(1))T$.

## 3. Two lists at shift 2

For fixed distinct marks start with the progression modulo $pr$ of length $X/(3pr)$ up to rounding. At each prime $\ell$ between $Z$ and $Y$, three categories are possible: left divisor, right divisor, or neither. The respective densities are $1/\ell,1/\ell,1-2/\ell$ since $n-(n-2)=2$. These categories are independent in the CRT model. It differs from two independent lists in total variation by at most $2\sum_{\ell>Z}\ell^{-2}=o_\theta(1)$ by coupling one prime at a time.

For specified coprime products $d,f$ of visible primes, impose $d\mid q$, $f\mid s$ and sieve all other primes through $Y$ on both sides, excluding those of $df$. The opposite divisibility at primes of $df$ is already impossible. At 2 and at each mark there is one forbidden class, at other remaining primes two. The main mass is
$$
\frac{X}{3pr}\,V_{p,r}(Z)\,
\frac1{df}\prod_{\substack{Z<\ell\le Y\\\ell\nmid df}}(1-2/\ell),
$$
where $V_{p,r}(Z)$ is the product through $Z$ with the stated local densities. This is exactly the CRT model times the unprescribed main mass. The dimension condition is uniform under removing sieve primes.

Take $a=1$ in §2. The absolute rounding errors over all retained lists and sieve divisors are
$$
\ll P^4\sum_{dfe\le X^b}2^{\omega(e)}
\ll X^{\theta+b}L^3=o_\theta(X/L^2).
$$
Here $e$ is the squarefree sieve divisor. The middle bound follows from $2^{\omega(e)}\le\tau(e)$ and the fourfold divisor sum. Repeated large prime factors may be discarded after summing since each sifted edge belongs to just one list pair and has unique marks. The cost is $O(X/Z)$ by prime-square counting. Trimming costs $O(X/\sqrt P)$ by BOUNDARY. The total edge mass is asymptotic in the iterated sense to $SH^2X e^{-2\gamma}/(3\theta^2 L^2)$ by that note. The uniform relative bounds and §2 give the first line of (1).

## 4. One prime endpoint

Fix $p$ and restrict $q$ to primes with $pq\in I$. These exceed $Y$. For each $r\ne p$ require $r\mid pq-2$. The unsifted prime mass is the count in $I/p$ divided by $\varphi(r)$. The local density for a visible prime is now $1/(\ell-1)$, so use the model with these probabilities instead of $1/\ell$. The total variation cost is at most $\sum_{\ell>Z}1/(\ell(\ell-1))=o_\theta(1)$. For (2) the change in the moment bound is negligible at fixed parameters since $U^x\le U$.

For a specified product $f\mid s$ the main multiplier is $1/\varphi(f)$ times the product for avoiding the other visible primes, in addition to the ordinary sieve product through $Z$ on $s$. At 2 and $p$ no sifting is needed and at $r$ the density is $1/r$. Use $a=1/2$ in §2. For a sieve divisor $e$ the modulus $rfe$ is at most $X^{\theta/2+b}$, smaller by a fixed power than $(X/p)^{1/2}$ at fixed sufficiently small $\theta$. The residue is $2\bar p$ and is reduced. The total absolute remainders are negligible by the [maximal Bombieri–Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf). Indeed at fixed $\theta$ a modulus has boundedly many choices of $r$ and of the part $f$ since every prime of $f$ exceeds $Z$. Smaller factors of $e$ cause no extra multiplicity once $r,f$ are chosen. Sum over $p$ with bounded harmonic cost. The reversed shift changes the residue sign and the interval endpoints only. Squarefree restrictions and trimming have the previous negligible costs.

The prime degree fraction on either side is $\sim c_\theta e^\gamma\theta$ in the iterated sense, with $c_\theta=H^{-1}\int_{\theta/4}^{\theta/2}dt/(t(1-t))$, by [BOUNDARY §4](BOUNDARY.md). This and §2 give the second line of (1).

## 5. Sharpness of the first exponential rate

For the independent product model, look at primes in $(Y^{1-1/\log U},Y]$. Their number selected on one side converges at fixed $\theta$ to a Poisson variable of mean $\lambda=-\log(1-1/\log U)$, by multiplying the probability generating functions and using $\sum_{\ell>Z}\ell^{-2}=o_\theta(1)$. For
$$
k=\lfloor U/(1-1/\log U)\rfloor+1
$$
exactly $k$ selections there force the product above $X$. This is impossible for an actual cofactor. The limiting probability $e^{-\lambda}\lambda^k/k!$ is $\exp(-(1+o(1))U\log U)$ by Stirling. Thus the first exponent in (1) is sharp to leading order **for comparison with this independent product model**. It is not a lower bound for correlation between the two actual lists, whose individual marginals already exclude the oversized product.

## 6. The remaining correlation and an exact obstruction

Let $B_i=\mathbf1_{D_i=1}$ and put $\pi_i=\mathbb E I_i$, $b_i=\mathbb E B_i$ under uniform edge counting. Set
$$
R_i=I_i-(\pi_i/b_i)B_i.
$$
Since a prime cofactor has empty list, this subtracts the exact conditional expectation given its own list. Mertens and (1) give $b_i\sim\theta/\delta$, so $\pi_i/b_i\sim c_\theta e^\gamma\delta$. For every test $|g|\le1$ of the opposite list,
$$
|\mathbb E R_1g(D_2)|=o(\theta^2),
\qquad |\mathbb E R_2g(D_1)|=o(\theta^2).
$$
Indeed the conditional law given a prime has error $o(\theta)$ multiplied by $\pi_i=O(\theta)$, and the two-list estimate has error $o(\theta^2)$ multiplied by a bounded coefficient. Hence
$$
\boxed{\mathbb E I_1 I_2=\pi_1\pi_2+\mathbb E R_1R_2+o(\theta^2).}
$$
The residual is supported entirely on edges where **both** lists are empty. Each remaining cofactor has fewer than $1/\delta$ prime factors. Proving that the negative residual stays a fixed fraction short of cancelling $\pi_1\pi_2$ would suffice for the marked determinant problem. This is an equivalent reformulation at the indicated precision, not a proof of that bound.

There is a concrete reason why the two laws in (1) cannot alone finish this step. Restrict the original edge probability table to the block with both lists empty. Index its rows and columns by prime and nonprime, in that order. If the prime–prime mass is $h$, the block and its replacement are
$$
\begin{pmatrix} h & x\\ y & z\end{pmatrix}
\quad\longmapsto\quad
\begin{pmatrix} 0 & x+h\\ y+h & z-h\end{pmatrix}.
$$

For small enough fixed $\theta$ and large $X$, this is possible on the existing edges. In fact $h\ll\theta^2$: for fixed marks upper sieve both linear cofactors through $X^{1/10}$ at level $X^{1/3}$, using the same CRT remainders as BOUNDARY. The [dimension-two upper sieve](https://ford126.web.illinois.edu/sieve2023.pdf) gives $O(X/(prL^2))$ plus $O(X^{1/3}L)$ per pair, so divide the summed bound by $E$. Meanwhile (1) gives $x+h,y+h\sim c_\theta e^\gamma\theta^2/\delta$ and the whole block has mass $\sim\theta^2/\delta^2$. Thus $x,y>0$ and $z\ge h$.

Multiply all edge weights in each nonempty cell by its new mass divided by its old mass and leave the other blocks unchanged. This preserves the **entire** joint list law and both laws of one prime indicator against the opposite list, exactly. It also preserves the numerical difference of two on every retained edge. The change has total variation $2h$. It destroys uniform counting and need not preserve individual vertex degrees. It is not a counterexample to the determinant conjecture. It demonstrates a limitation of inferences using only those three tables, even if they were known exactly.

Run `python check_visible.py` with [check_overlap.py](check_overlap.py) alongside it. It verifies CRT densities for four primes, then the exact residual decomposition and the weight change on a finite untrimmed example. Those checks do not certify the analytic estimates.
