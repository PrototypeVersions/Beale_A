# Grouped prime factors beyond the paired selection

13 December 2026. Proposed extension of [PAIRED.md](PAIRED.md), subject to the same analytic inputs and independent review. The final signed estimate remains open.

## 1. What is added

Keep the cells, notation, old selection $E$ and normalization of that note. Write $T$ for the signed sum over a set of factorizations and $U$ for the sum of the absolute values of the individual terms. There is a selection $J$ disjoint from $E$ inside the previous outer remainder, with
$$
T(J)=o(X),\qquad
\liminf\frac{U(J)}{U_{\rm out}-U(E)}>0.0273 .
$$
In units of the reference integral the combined coverage, including the earlier triangle, exceeds 0.1925. More than 0.0071 of the reference integral comes from pairs of smaller primes on terms missed by all the single-prime tests used on the chosen side. No uniform divisor exponent has been increased.

## 2. Rule on the chosen side

Choose one orientation per cell as specified below. For the moment take $d$ as the chosen side, and write $u_0,u_1,v_0,v_1,s_1$ as in the paired calculation. Prime sizes below are exponents to base $X$. Set
$$
l=s_1+10^{-6},\quad a=\max(s_1,u_1/4)+10^{-6},\qquad
b=\min(u_0/2,(1-s_1)/3,1-s_1-v_1,2-2u_1-s_1)-10^{-6}.
$$
Skip this orientation if $b\le l$. The old single-prime band is $I=(a,b]$. The new single-prime tests use $Z=(l,\min(a,b)]$ and $C=(u_1-b,u_0-l]$. Intervals with reversed endpoints are empty. A prime in $C$ is larger than the square root of $d$, and its complementary factor has exponent in $[l,b]$.

Let $K=256$. Use bins $(il/K,(i+1)l/K]$ for $1\le i<K$. Two distinct prime factors, possibly in the same bin, qualify together when
$$
K\le i+j\le \lfloor Kb/l\rfloor-2.
$$
Their product has exponent in $(l,b]$. Neither prime can pass the single-prime tests. For example in the cell starting at $u=v=0.580$ the window is approximately $(0.162,0.257)$, and factors with exponents 0.09 and 0.11 qualify together.

Require the previous indicators $F(d)=G(r)=0$. Then select if a prime in $C$ occurs, or failing that a prime in $Z$ occurs, or failing both a qualifying pair occurs **with no prime in $I$**. The last condition excludes the old count-three exception in this branch. Only the chosen side gets these extra tests. This retains the signed cancellation on the opposite side.

## 3. Why the signed gain is negligible

Ignore repeated primes as in the paired note. The indicator is $A(d)(1-G(r))$, with $A$ incorporating $F=0$ and the three branches. For nonzero frequencies it suffices to split $d$ into a factor of exponent $y\in[l,b]$ and its complement, with separate bounded coefficients after the standard cuts. Here is an exact way to do so.

Partition by the vector of prime counts in $I,Z,C$ and the bins. Its range is finite independently of $X$ since every counted prime exceeds a fixed positive power of $X$. On each selected vector, choose the first qualifying type in a fixed order, including a fixed order on bin pairs. For $Z$ extract one prime, for $C$ use the complementary factor as the small variable, and for two bins extract a product of two primes. Divide by the number of extractions of that type, respectively the prime count, the product of the two counts, or the binomial coefficient for equal bins. The remaining vector is fixed by subtraction. This gives separated coefficients: the extracted factor must have the chosen type and the other factor must have the residual counts. In the $C$ case their roles in the inverse sum are exchanged. The union is counted once regardless of how many choices exist.

On squarefree inputs the Möbius signs multiply. Extend the separated sums without cross-coprimality between the factors of $d$ before Poisson summation. Any discrepancy requires a prime square above $z$ and costs $o(X)$ by the same divisor moment estimate. On the unsigned side one may likewise remove both squarefree tests. The roughness tests separate. For the signed zero frequency the opposite side is either unmarked or carries $G$, so its harmonic sum saves arbitrary log powers by the paired argument. All sums on the chosen side lose at most log powers. This step would need a new justification if both sides were given the unrestricted grouped test.

For the nonzero frequencies the three excess exponents in Section 3 of PAIRED.md are strictly negative with the same fixed margin because $y\in[l,b]$. In particular $y>s$, $s+y+\max(v,2y)<1$ and $y+2u+s<2$. The argument uses [Pratt–Robles, Lemma 2.1](https://arxiv.org/pdf/1706.04593#page=5) on an inner variable with arbitrary bounded coefficients. Its primality is immaterial. This proves $T(J)=o(X)$ and reduces the unsigned calculation to the zero frequency.

## 4. Unsigned lower bound

Use the probability measure on rough $d$ in the cell proportional to $\log(m/d)/d$, uniformly for $m\in(X/3,2X/3]$. In a band $(x,y]$ write its harmonic mass as $\log(y/x)$, or zero when empty. For ordered lists of distinct prime factors in prescribed bands, expected counts are at most the product of the harmonic masses plus $o(1)$, with equality up to $o(1)$ when the sum of the upper exponents is strictly below $u_0$.

To see the upper bound even when a product $P$ nearly exhausts $d$, write $d=Pj$. For $j\ge X^\epsilon$ use the uniform rough harmonic estimate of the paired note with the interval clipped at this lower endpoint. Its main integral is at most the full cell integral. For smaller $j$, the harmonic sum is at most
$$
\prod_{z<p\le X^\epsilon}(1-1/p)^{-1}\ll \epsilon V_z\log X
$$
for fixed $\epsilon>0$ and sufficiently large $X$. Multiplying by the logarithmic weight, normalizing by the cell mass, summing $1/P$ and then sending $\epsilon$ to zero gives the bound. The fixed cell width affects only the implied constant. Thus no Poisson independence assumption about the prime factors is used.

Let $t,z_0,h$ be the masses of $I,Z,C$. The old selection probability on this side is $p=t-t^2/2$. The additional single-prime branches together have probability at least
$$
h(1-t)+z_0\max(0,1-t-z_0/2-h)+o(1).
$$
Indeed $C$ has at most one hit. Remove all intersections with $I$ for a lower bound. For $Z$ use the first two inclusion-exclusion terms and subtract intersections with $I$ and $C$.

For the pair branch let $W$ count qualifying unordered pairs. Put $t_i=\log((i+1)/i)$, $d_i=\sum_{j\sim i}t_j$, where the relation is the bin rule including allowed self-pairs. Define
$$
M=\tfrac12\sum_i t_i d_i,\qquad B=\sum_i t_i d_i^2.
$$
Then $\mathbb E W=M+o(1)$ because every allowed product has exponent at most $b<u_0$. Let $Y=W$ when all three single-prime bands are empty, and zero otherwise. By the distinct-prime bounds,
$$
\mathbb E Y\ge f+o(1),\quad f=M\max(0,1-t-z_0-h),\qquad
\mathbb E Y^2\le\mathbb E Y+M^2+B+o(1).
$$
In the second inequality identical pairs contribute exactly the first moment. Ordered disjoint pairs cost at most $M^2$ and ordered pairs sharing one prime cost at most $B$, by first choosing the shared prime. Cauchy–Schwarz and monotonicity of $x^2/(x+M^2+B)$ give a lower bound $f^2/(f+M^2+B)$ up to $o(1)$, interpreted as zero for an empty graph.

The opposite side multiplies each new lower bound by $1-p_{\rm opposite}$ in the unsigned zero frequency. The coprimality removal and the normalization are unchanged. Evaluate both orientations using [check_grouped.py](check_grouped.py), take the larger certified sum of the two extra bounds and prefer the left on ties. The script rounds log series outward, scales probabilities by $10^{10}$ and uses integer arithmetic for the comparisons. Its finite enumeration also tests shared-prime counts and extraction multiplicities. The grid certifies lower contributions above 0.0155 from the new single-prime branches and 0.0071 from the pair branch. These are disjoint additions.

## 5. Remaining estimate

For $T_*=T_{\rm out}-T(E)-T(J)$ the weighted prime count is still $XS(2)/3+T_*+o(X)$. A sufficient lower bound along an unbounded sequence is $T_*\ge-(S(2)/3-\epsilon)X$ with fixed positive $\epsilon$. This is open. More grouping at the same exponent window cannot affect a cell in which neither orientation has $l<b$. For example at $u=v=0.61$ the constraint $y>s=0.22$ conflicts with $y<1-s-v=0.17$. A stronger estimate for the inverse sum or a different decomposition is needed there.
