# Composite pairs at distance two and the limits of the sieve bounds

Research note, December 13, 2026. The fixed-shift estimates below use classical theorems. The proposed applications and numerical checks have not been independently reviewed. Neither sufficient inequality is proved.

## 1. Result

Use $I=(X/3,2X/3]$, $L=\log X$, $S=2\prod_{p>2}(1-1/(p-1)^2)$ and

$$
[B,F]=\frac{3L^2}{SX}\sum_{m\in I}B(m)F(m-2).
$$

Write $P$ for the primes, $R_v$ for integers with no prime factor below $X^{1/v}$, and $C_v=R_v-P$ on the intervals in use. A composite counted by $C_v$ has all its prime factors in $[X^{1/v},X^{1-1/v}]$. For $v=8$ each member of a pair counted by $[C_8,C_8]$ has two to seven prime factors, with multiplicity.

Use the masses from [Composite correlations, Section 2](COMPOSITE_BANDS.md). In units of $1/L$ the mass for exactly $j$ factors is $b_j(v)$, with

$$
b_1(v)=\mathbf 1_{v\ge1},\qquad
b_j(v)=\int_j^v b_{j-1}(t-1)\frac{dt}{t-1}
\quad (v\ge j,\ j\ge2)
$$

and $b_j(v)=0$ for $v<j$. Write $M_v=\sum_j b_j(v)$ and $c_v=M_v-1$.

**Proposition 1.** With $c=c_8$,

$$
0.9132-o(1)\ \le\ \frac{[C_8,C_8]-[P,P]}{c^2}
\ \le\ 0.9227+o(1).
$$

Consequently the lower bound $[C_8,C_8]\ge(0.923-o(1))c^2$ along any unbounded sequence would imply $[P,P]\ge0.003-o(1)$ there. This would give infinitely many twin primes. The unconditional lower bound for the composite ratio follows by discarding $[P,P]\ge0$.

**Proposition 2.** There is an alternative with fewer factors. Let $T$ be the subset of $C_6$ with two or three factors and $A$ the subset of $C_{15/2}$ with two to four factors. Put $t=b_2(6)+b_3(6)$ and $a=\sum_{j=2}^4 b_j(15/2)$. Then $[T,A]\ge(0.958-o(1))ta$ along an unbounded sequence would imply $[P,P]\ge0.008-o(1)$ there. The two sides have different cutoffs, and the order in the bracket matters.

The normalizing products are reference values. A relative improvement of less than one percentage point in the first ratio could contain the full difficulty of detecting twin primes. Section 4 gives an exact limitation of this calculation. [The parity construction](PARITY_TEST.md) tests the bounds at many cutoffs simultaneously.

## 2. Where the fixed shift helps

For a sieve exponent $\theta$ and $s=\theta v>1$ write

$$
l_\theta(v)=\frac{2}{\theta}\sum_{j\ {\rm even}} b_j(s),\qquad
u_\theta(v)=\frac{2}{\theta}\sum_{j\ {\rm odd}} b_j(s).
$$

These equal $v e^{-\gamma}f(s)$ and $v e^{-\gamma}F(s)$ by the delay equations, as is seen by differentiating $s f(s)$ and $s F(s)$ and checking the initial intervals. Use $l_v,u_v$ for $\theta=1/2$, and $l^*_v,u^*_v$ for $\theta=4/7$. Put $D_v=M_v-l_v$, $E_v=u_v-M_v$.

For $v\in\{6,15/2,8\}$ we claim

$$
l_v^*-o(1)\le [P,R_v],\ [R_v,P]\le u_v^*+o(1). \tag{1}
$$

Each quantity in the middle satisfies both bounds. Here are the hypotheses needed to go beyond level $1/2$.

* For $[P,R_v]$ sift $p-2$ with $p\in I$ prime. For the reverse order sift $p+2$ with $p\in I-2$ prime. Sieve only by odd primes below $z=X^{1/v}$ since the shifted arguments are already odd. The local density at an odd prime $q$ is $1/(q-1)$. The sieve product satisfies the dimension-one condition (2.3) in [Lichtman](https://arxiv.org/pdf/2109.02851) by Mertens' theorem and the convergent correction factors. In particular its value at $z$ is $(1+o(1))S e^{-\gamma}v/L$.
* Apply Iwaniec's linear sieve with well-factorable remainder, Theorem 2.10 there, at level $Q=X^{4/7-\epsilon}$ and fixed auxiliary accuracy $\eta>0$. For each sign the remainder weights are a bounded sum for fixed $\eta$ of well-factorable sequences. Use the sieve weights on their squarefree support as constructed, see (5.14), (5.15) and (5.17) there. The large primes lie in distinct boxes and the small component has a Möbius factor. A restriction to primes below $z$ can be applied to the convolution factors separately since the indicator of having only such factors is completely multiplicative. No general preservation under squarefree truncation is needed.
* The discrepancies are differences at the two interval endpoints of $\pi(x;d,\pm2)-\pi(x)/\varphi(d)$ for odd $d$. Bombieri–Friedlander–Iwaniec, Theorem 10 as stated in Lichtman's Theorem 2.2, gives a total $O_{\epsilon,\eta,K}(XL^{-K})$ for every fixed $K$ after summing with these weights. Indeed the residue is fixed and $Q\le x^{4/7-\epsilon/2}$ at either endpoint for large $X$. The interval has $(1+o(1))X/(3L)$ primes by the prime number theorem.
* Normalize, let $X$ grow at fixed parameters, then send $\eta,\epsilon$ to zero. Continuity of the sieve functions gives (1).

The prime residue for Goldbach would vary with $X$. This application of the fixed-residue theorem provides no corresponding uniform improvement for Goldbach.

## 3. Keeping the two-rough-number estimate at level one half

Use [the earlier weight argument, Sections 2–4](COMPOSITE_BANDS.md) at level $X^{1/2-2\xi}$ on each side. Its small-prime truncation and floor estimates are unchanged for two fixed cutoffs $v,w$ in the displayed range. For clarity, the test functions in that argument have mass $M_v$ or $M_w$ and the two divisor weights can be built separately. In a mixed bracket of a rough number and a weight, a divisor of the weight could contain a prime above the other cutoff. This causes no non-reduced residue issue for shift 2. Even divisors give zero, and the distribution estimate (1) of that note for odd divisors already accounts for the principal character. In the weight–weight bracket the product of the two levels remains $X^{1-4\xi}$.

If $W_{v,-}\le R_v\le W_{v,+}$ are those weights, the products

$$
(W_{v,+}-R_v)(m)(W_{w,+}-R_w)(m-2),\qquad
(R_v-W_{v,-})(m)(W_{w,+}-R_w)(m-2)
$$

are nonnegative. Expanding and taking the weight limits as in that note gives

$$
M_vM_w-E_v E_w-o(1)\le[R_v,R_w]
\le M_vM_w+D_v E_w+o(1). \tag{2}
$$

The exact identity is

$$
[C_v,C_w]-[P,P]=[R_v,R_w]-[P,R_w]-[R_v,P].
$$

For $v=w=8$, suppress the subscript and combine (1) and (2). The lower and upper constants are

$$
B_- = M^2-E^2-2u^*,\qquad B_+ = M^2+DE-2l^*.
$$

For $v=6,w=15/2$, use $[T,A]\le[C_v,C_w]$ and the cost $K=M_v M_w+D_v E_w-l_v^*-l_w^*$. The [rational calculation](check_fixed_gap.py) gives

$$
B_-/c^2>0.9132,\quad B_+/c^2<0.9227,\quad
0.923c^2-B_+>0.003,\quad K/(ta)<0.957,\quad
0.958ta-K>0.008 .
$$

The script uses the directed integration of Section 5 of the earlier note with mesh $1/140000$ and scale $10^{14}$. All comparisons use fractions. This proves the stated implications subject to the analytic arguments above.

## 4. Sharpness for the four aggregate entries at one cutoff

Consider just the limiting nonnegative table on $P,C_8$ in the two arguments. Impose (1), (2) at $v=w=8$ and the ordinary bounds $cl\le[C_8,R_8],[R_8,C_8]\le cu$. Ignore the vanishing errors. These constraints permit the entire interval $[B_-,B_+]$ for $[C_8,C_8]$ with $[P,P]=0$.

Indeed take rows and columns in the order $P,C_8$. The two tables are

$$
\begin{pmatrix}0&u^*\\u^*&B_-\end{pmatrix},
\qquad
\begin{pmatrix}0&l^*\\l^*&B_+\end{pmatrix}.
$$

Their totals are the respective endpoints in (2). The composite row sums divided by $c$ lie strictly between $l$ and $u$, as checked in the script. The same holds for columns. Convex combinations fill the interval. Conversely the identity in Section 3 forces these endpoints when $[P,P]=0$.

This is an optimality statement for the specified inequalities only. These tables do not assert realizability by actual integer shifts. They show why rearranging those same aggregates cannot by itself give positive prime mass.
