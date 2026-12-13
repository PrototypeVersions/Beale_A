# A Chen-type lower bound at determinant two

Research draft, 13 December 2026. This is an application of classical sieve methods, with no claim of novelty or independent certification. It does not use the proposed reflection reduction. The question is whether the semiprime–semiprime cell is large. The estimate below reaches a union of two cells with opposite parity on the second side.

## 1. Statement

Use $I=(X/3,2X/3]$, $L=\log X$, $S=2\prod_{\ell>2}(1-(\ell-1)^{-2})$ over primes. Put

$$
\alpha=1/2000,\quad \beta=1/1000,\quad H=\log(\beta/\alpha)=\log 2,
\quad z=1/8,\quad y=1/3,\quad D=199/400.
$$

Here $z,y,D$ are exponents. Consider

$$
pq-rs=2,\qquad pq\in I,\qquad X^\alpha<p,r\le X^\beta,
$$

with $p,q,r$ prime, $s$ squarefree with all factors above $X^z$. Let $N_i$ count these solutions with exactly $i$ factors of $s$, and put $B=SH^2 X/(3L^2)$. I obtain

$$
\liminf_{X\to\infty}(N_1+N_2)/B\ \ge\ 0.039. \tag{1}
$$

In fact the proof gives $N_1+N_2-\tfrac12 N_{2,\rm med}$ on the left, with $N_{2,\rm med}$ counting the semiprime $s$ with smaller factor at most $X^y$. The products have unique small factors $p,r$, so these are distinct pairs of integers. All three prime entries and every factor of the fourth grow as fixed powers of $X$ or faster.

For $N_1$ the reflected product is $4\log p\log r\ge4\alpha^2 L^2$. For $N_2$, $rs$ has three distinct prime factors, so its reflected weight is zero. Thus (1) does not imply any positive reflected mass. The fixed determinant with four prime entries is precisely the binary case discussed in [Nevo–Sarnak, Remarks 1.5(2)](https://web.math.princeton.edu/sarnak/NS-final-Oct-08.pdf). A bound on gaps allowing more than one possible shift does not select this determinant.

## 2. The combinatorial inequality

Start with $p,q,r$ as above, $r\mid pq-2$, $s=(pq-2)/r$ rough through $X^z$. Let $A$ count these tuples, $M$ count them with multiplicity the number of prime factors in $(X^z,X^y]$ counted without repetition, and $T$ count $s=abc$ with primes $X^z<a\le X^y<b<c$. Then

$$
N_1+N_2-\tfrac12 N_{2,\rm med}\ \ge\ A-\tfrac12 M-\tfrac12 T-o(B).
$$

Indeed if $s$ has at least three distinct prime factors then at most two exceed $X^y$ since $s<X$. Either it has two or more medium factors or the triple correction accounts for it. For rough nonsquarefree $s$, $pq-2$ is divisible by a prime square above $X^{2z}$. Counting multiples costs $O(X^{1-z})$ with bounded multiplicity since $p$ is unique and there are at most $1/\alpha$ choices for $r$. No lower bound is being taken on a signed sequence.

## 3. Sieve inputs and bookkeeping

Use [Ford's linear sieve, Theorem LS](https://ford126.web.illinois.edu/Sieve_methods_notes_part6.pdf), with odd-prime densities $g(\ell)=1/(\ell-1)$, omitting any prime that cannot occur. The product through $X^v$ is asymptotic to $Se^{-\gamma}/(vL)$ by Mertens. At level $X^d$, the lower multiplier for $2<d/v<4$ is $2e^\gamma\log(d/v-1)/(d/v)$ and the upper multiplier for $1<d/v<3$ is $2e^\gamma/(d/v)$. All uses stay inside these ranges. Omitting a bounded number of primes above $X^\alpha$ changes products by $1+o(1)$.

For fixed $p$ let $Q_p$ count primes $q\in I/p$. For odd squarefree sieve divisors $e$ at level $X^D$, the condition $e\mid s$ gives $pq\equiv2\bmod re$. Omit $p=r$ and omit $p$ from the sieve. The main mass is $Q_p/\varphi(r)$, with density $1/\varphi(e)$ except that the local density at $r$ is $1/r$ instead of $1/(r-1)$. This follows by using $\varphi(r^2)$ when $r\mid e$. For the medium term fix also $\ell\mid s$ in the medium range and use $r\ell e$ with $e\le X^D/\ell$. The mass is now $Q_p/\varphi(r\ell)$ and both $r,\ell$ have the prime-square local adjustment. All these densities satisfy the same dimension-one product condition uniformly.

For fixed $p$ the moduli are at most $X^{D+\beta}$, and $D+\beta=0.4985<(1-\beta)/2=0.4995$. Any modulus has boundedly many representations since $r>X^\alpha$, $\ell>X^z$ and the remaining divisor is determined. The [maximal Bombieri–Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf) at scale $X/p$ therefore handles the sum of absolute remainders with arbitrary log saving, including both endpoints. Summing over $p$ costs bounded harmonic mass. The use of $Q_p$ in place of a logarithmic integral is justified by the prime number theorem. Finally

$$
\sum_{p,r,\ p\ne r}Q_p/\varphi(r)
\sim \frac{X}{3L}H\int_\alpha^\beta\frac{du}{u(1-u)}
\ \ge\ (1+o(1))\frac{X}{3L}H^2 .
$$

The diagonal is negligible by $\sum_{p>X^\alpha}p^{-2}=o(1)$. Both the lower term and the medium deduction multiply the **same** mass, so apply the last lower estimate only after combining them with positive coefficient.

Apply the lower sieve to $A$ with $d=D,v=z$. For $M$ use the upper sieve with $d=D-t,v=z$, $t=\log\ell/L$, then prime harmonic summation. Since $D/z=3.98$ and $1<(D-y)/z<(D-z)/z<3$, this yields

$$
\liminf (A-M/2)/B\ \ge\
\frac2D\log(D/z-1)-\int_z^y\frac{dt}{t(D-t)}. \tag{2}
$$

The right side is positive.

## 4. Switching the triple term

Fix $r$. Use as base sequence the products $s=abc$ in $(I-2)/r$ with the prime restrictions defining $T$, of mass $U_r$. For each $p\ne r$ require $p\mid rs+2$ and sieve $(rs+2)/p$ through $X^{D/2}$ at level $X^D$. Every required prime $q$ survives. With sieve divisor $e$ the modulus is $pe$, the residue $-2\bar r$, and the mass $U_r/\varphi(p)$. Omit $r$ from the sieve, and use local density $1/p$ at $p$ as before. Here one must also justify replacing the reduced-class principal mass by the full mass. The details follow below. The upper multiplier at ratio 2 gives

$$
T\le (1+o(1))\frac{2S}{DL}
\sum_r U_r \sum_p\frac1{\varphi(p)} + o(B). \tag{3}
$$

### Distribution justification for (3)

Write $Y=X/r$. We will bound the absolute progression errors through $X^{D+\beta}$ by $o_\epsilon(Y/L^2)$ uniformly in $r$ for the following upper approximation. Partition $a,b,c$ into intervals of ratio $1+\epsilon$ for fixed small $\epsilon>0$, retaining all boxes meeting the constraints and counting all prime triples in them. Keep the individual prime cutoffs by intersection. The enlarged mass differs by $O(\epsilon Y/L)+o_\epsilon(Y/L)$ uniformly. Indeed the product endpoints change by $O(\epsilon Y)$, costing $O(\epsilon Y/L)+o_\epsilon(Y/L)$ by summing the prime number theorem for $c$ over $a,b$ of bounded harmonic mass. For the ordering boundary $b=c$ the exponents differ by $O(1/L)$, a vanishing contribution by prime harmonic summation or enclosure in a fixed thin strip followed by shrinking the strip. Use this nonnegative enlargement **before** sieving, then let $\epsilon\downarrow0$ in (3).

In each box use the convolution of the $a,b$ prime indicators and the prime indicator for $c$, with lengths $U,V$ satisfying $UV\asymp Y$, $\min(U,V)\gg X^{1/3}$, and bounded coefficients. The principal error from products sharing a factor with the modulus is $O(Y L^{O(1)}X^{-z})$ after summation since all factors exceed $X^z$ and $\sum_{m\le X,\ell\mid m}1/\varphi(m)\ll L/(\ell-1)$ for primes $\ell$. Each modulus $pe$ occurs at most $1/\alpha$ times. For the nonprincipal error use the conductor proof in [UNIFORM_TAIL §3](UNIFORM_TAIL.md), which also works for nonsquarefree moduli. Explicitly write the modulus as $f h$ with primitive conductor $h\asymp R$. Use $1/\varphi(fh)\le1/(\varphi(f)\varphi(h))$ and impose coprimality to $f$ on both sequences. The multiplicative large sieve and Cauchy–Schwarz give per $f,R$ at most

$$
\ll \frac{L^2}{\varphi(f)}(Y/R+Y/\sqrt{\min(U,V)}+R\sqrt Y).
$$

For $R\ge L^{40}$ this saves enough even after the $O_\epsilon(L^3)$ boxes, dyadic conductor blocks and harmonic $f$ sum, since $R\le X^{0.4985}$ and $\sqrt Y\ge X^{0.4995}$. For smaller primitive conductors greater than one use Siegel–Walfisz on the $c$ interval with arbitrary log saving, losing at most $O(L)$ primes per character from $f$. This proves the required estimate on the enlarged sequence.

### Triple mass

Write $\rho=\log r/L$. For fixed $a,b$ sum the prime number theorem over $c$ in $(I-2)/(rab)$ with $c>b$. On exponents $t=\log a/L$, $v=\log b/L$ this gives the integral

$$
U_r=\frac{X}{3rL}\left(
\int_z^y\int_y^{(1-\rho-t)/2}
\frac{dv\,dt}{tv(1-\rho-t-v)}+o(1)\right),
$$

where empty inner intervals give zero. The boundary strip is negligible uniformly since all coordinates are bounded away from zero and $\rho$ varies in a compact interval (use a finite mesh and prime harmonic summation). Scale the exponents by $1-\rho$ and enlarge to the domain at $\rho=0$. The lower limits increase under scaling and the upper bound on the first variable is redundant since the other two exceed $y=1/3$ after scaling. Hence (3) gives

$$
\limsup \frac{T}{2B}\le
\frac1{D(1-\beta)}\int_z^y\frac{\log((1-t-y)/y)}{t(1-t)}\,dt. \tag{4}
$$

## 5. Margin and remaining question

The rational checks in `check_determinant.py` use an upper left sum on the decreasing integrand in (4) and explicit Taylor remainders for the logarithms. They bound the three terms in order by $>4.38964$, $<3.61847$ and $<0.73146$. This yields (1). Run `python check_determinant.py` for the finite checks. They do not verify the analytic sieve inputs.

The surviving alternative $s=uv$ is compatible with complete parity bias against two semiprimes. A sufficient additional bound would be $\limsup (N_2-N_{2,\rm med}/2)/B<0.039$, but it is a poor target. Under an independence heuristic the corresponding cofactor mass at $\rho=0$ is $(\log 7+\log 2)/2\approx1.32$, far above that threshold. A useful estimate must preserve cancellation or give a much sharper comparison. No step here gives a lower bound for $N_1$ alone, let alone the full reflected sum.
