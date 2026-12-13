# Which overlapping parity constraints are new?

Research note, 13 December 2026. This tests the overlapping-window proposal after [MARKED.md](MARKED.md). Sections 1–3 are elementary. Section 4 gives a sufficient condition, not a spectral estimate. None of these arguments needs the proposed analytic reflection estimates.

## 1. Marks are unique

If $n=pq$ with $p\le Z$ prime and every prime of $q$ greater than $Z$, then $p=P^-(n)$ and occurs exactly once. This remains true if the cutoff is changed. Thus two eligible windows on the same integer necessarily pick the **same** prime. Adding overlapping windows can change the multiplicity assigned to a pair but gives no second factorization of this type.

There is a different source of overlap. The same cofactor $q$ can occur in $pq$ and $p'q$ for different marks. We must assign it the same sign each time. This gives an exact integer graph described below.

## 2. A limitation of fixed polynomial identities

Suppose one seeks to contradict opposite signs at gap two using a finite system of polynomial product identities and prescribed signs of positive constants. The following construction shows a limitation when the polynomials are treated formally.

For a nonzero integer $m$ let $\chi(m)$ be $+1$ or $-1$ according as its odd part is 1 or 3 modulo 4. It is completely multiplicative. Write $\lambda(m)=(-1)^{\Omega(m)}$ for positive integers. Take nonzero integer polynomials $F$ with positive leading coefficient $a_F$, evaluated at an integer $t$ where the values used are positive. Choose a common sign $\xi$ and set

$$
\sigma_t(F)=\lambda(a_F)\chi(a_F)\,\xi^{\deg F}\chi(F(t)).
$$

* Constants get their actual Liouville signs since $\chi(c)^2=1$.
* Products obey $\sigma_t(FG)=\sigma_t(F)\sigma_t(G)$ by multiplicativity and additivity of degree.
* For nonconstant $F,G$ with $F-G=\pm2$ identically and both values odd, the degrees and leading coefficients agree while the last signs differ. Hence $\sigma_t(F)=-\sigma_t(G)$.

The same construction works in several variables with any multiplicative monomial order and total degree. It does **not** assign a well-defined sign to integers independently of the polynomial representation. For example at $t=5$, $\xi=1$, the variable polynomial has sign $+1$ but the constant 5 has sign $-1$. It also need not assign the true signs of prime values. Thus it tests only deductions from the listed formal identities. It does not match all analytic information about primes.

One application is to collections of nonconstant affine forms $L_i$. Join $i,j$ if there are odd prime multipliers $p,r$ with $pL_i-rL_j=\pm2$ identically. If there is a simultaneous odd specialization, this graph is bipartite. Both multipliers have sign $-1$, so the displayed rule colors adjacent forms oppositely. In particular no three such forms can realize **every** pair as a determinant of this type. A theorem guaranteeing some unspecified good pair in a triple cannot by this construction force a good edge. Compare the [Goldston–Graham–Pintz–Yıldırım Basic Theorem](https://users.renyi.hu/~pintz/0803.2636v1.pdf), which guarantees two products of two distinct primes in an admissible triple. Their theorem is about almost primes, not four prime entries.

## 3. Exact cofactor graph and a bound on odd cycles

Put $I=(X/3,2X/3]$. For a set of odd prime marks at most $M\le Z$, use odd squarefree vertices $q>1$ with all prime factors above $Z$ and some marked multiple in $I\cup(I-2)$. Each solution
$$
pq-rs=2,\quad pq\in I
$$
with eligible $p,r,q,s$ gives one undirected edge $q,s$ with its labels. Count parallel edges if present. Neither a loop nor equal marks are possible once $Z\ge3$. A rule insisting that every edge has opposite cofactor signs exists exactly when the graph is bipartite. This checks consistency across **numerical values**, which is stronger than §2.

**Odd closed walk bound.** For $X\ge24$, an odd closed walk of length $k$ requires
$$
\boxed{X<4k M^k.} \tag{1}
$$

Indeed orient along the walk so $p_i q_i-r_i q_{i+1}=\pm2$ with $q_{k+1}=q_1$. Write $A=\prod p_i$, $B=\prod r_i$. Each pair of products is opposite modulo 4. Multiply and cancel the odd vertex product to obtain $A\equiv-B\bmod 4$. Thus $|A-B|\ge2$. Each endpoint product exceeds $X/4$. Taking logarithms and telescoping the cofactor terms gives
$$
\frac{2}{M^k}\le\frac{|A-B|}{\max(A,B)}
\le|\log(A/B)|<\frac{8k}{X}.
$$
This proves (1). For the marks of MARKED, $M=X^{\theta/2}$, so every fixed odd $k<2/\theta$ is excluded for sufficiently large $X$. In particular a bounded-length contradiction cannot work as $\theta$ decreases to zero. The argument says nothing about whether many long odd cycles exist.

**Finite witness.** With $X=100000$, marks the primes in $[31,107]$ and $Z=113$, the graph contains

$$
101\cdot457-31\cdot1489=-2,\qquad
37\cdot1489-89\cdot619=2,\qquad
79\cdot619-107\cdot457=2.
$$

These three edges cannot all carry opposite signs. This is a toy range outside the scale separation in MARKED. The witness does not contradict (1) or the parity model of [PARITY_TEST.md](PARITY_TEST.md), which relaxes the exact shift. A single odd cycle need not force any prime vertices in general.

## 4. A quantitative target independent of the reflection estimates

Use the mark window $X^{\theta/4}<p\le X^{\theta/2}$ and $Z=X^\theta$ at sufficiently small fixed $\theta$. Keep **all** eligible vertices including isolated ones. Put $L=\log X$, $H=\log 2$, $S=2\prod_{\ell>2}(1-(\ell-1)^{-2})$ over primes and $B_0=SH^2 X/(3L^2)$. Define
$$
m_q=\#\{p\text{ in the window}: pq\in I\cup(I-2)\},\quad
w_q=\frac{3L m_q}{HX},\quad
\mathcal Q(f)=\frac1{B_0}\sum_{\{q,s\}\text{ edges}}f(q)f(s)
-\left(\sum_q w_q f(q)\right)^2.
$$
The edge sum counts each edge once. The following lower bound for **all real vertex functions** would suffice for a positive all-prime determinant count, for some fixed $\varepsilon>0$ and arbitrarily large $X$:
$$
\mathcal Q(f)\ \ge\ -(1-\varepsilon)\sum_q w_q f(q)^2. \tag{2}
$$

To verify the implication, take $f$ to be the indicator of prime vertices. Its weighted mass and squared norm are both
$$
c_\theta+o(1),\qquad
c_\theta=\frac1H\int_{\theta/4}^{\theta/2}\frac{dt}{t(1-t)}>1.
$$
Indeed for each mark apply the prime number theorem on $(I\cup(I-2))/p$, then sum prime reciprocals. The cofactor range lies above $Z$ and the endpoint union changes the length by only 2. Thus (2) gives $N/B_0\ge c_\theta(c_\theta-1+\varepsilon)+o(1)$ for the number $N$ of solutions with all four entries prime. In fact any bound $\mathcal Q(f)\ge-\kappa\sum w_q f(q)^2$ with $\kappa<c_\theta$ suffices at fixed $\theta$.

With adjacency matrix $A$ counting both directions and $D=\operatorname{diag}(w)$, the matrix to test is
$$
D^{-1/2}A D^{-1/2}/(2B_0)-\sqrt w\,\sqrt w^{\,T}.
$$
The rank-one subtraction uses the stated prime-density normalization. It is not claimed to equal the expected adjacency matrix. In particular (2) could be too strong. Any independent set of weight at least $c_\theta$ disproves the weaker target $\kappa<c_\theta$. This supplies a falsification test before pursuing an analytic spectral proof.

The graph criterion avoids selecting prime cofactors in the hypothesis. Its conclusion would address the determinant subproblem only. Passing to twin primes would still require control of the other reflected contributions.

### Finite obstruction to a scale-free version

At $X=2^{20}$ and $\theta=3/10$, the marks are $3,5,7$ and $Z=64$. A greedy independent set with 19,956 vertices has exact weight $96465/65536>4/3$, whereas $c_\theta=\log(37/17)/\log 2<4/3$. Its indicator therefore violates (2) at this scale, even with $\varepsilon=0$. This tests the finite inequality only. It does not contradict an assertion for arbitrarily large $X$ at small fixed $\theta$. In particular the marks here are very few and the asymptotic prime-density normalization can be inaccurate.

Run `python check_overlap.py` to reproduce the toy graphs, odd-cycle witness, sign checks and independent-set test. Isolated vertices are included in the weighted test and omitted only for cycle detection.
