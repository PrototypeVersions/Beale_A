# How far can subtraction of long prime pairs go?

Research note, December 13, 2026. The results are inequalities for a specified class of sieve calculations. They do not give a lower bound on prime gaps. They have not been independently reviewed, and no claim of novelty is made.

## 1. Question and conclusions

In [Allahyar and Yianni, version 2](https://hexagonmath.org/pdf/2612.00427v2), equation (2) counts the prime hits in a translate of a tuple, subtracts one and then subtracts the number of prime pairs farther apart than a target $D$. A positive weighted sum with nonnegative weights forces a short pair. The authors apply this to 39 offsets of diameter 182. For $D=180$ they pay for just the endpoint pair. Theorem 1.1 is conditional on analytic and numerical hypotheses. We do not use the truth of those hypotheses.

What happens if the same rule is applied to all pairs longer than a smaller $D$? Among the 741 pairs in their tuple only eight have distance two, so a direct attempt at twins would pay for 733 pairs.

**Result.** Even optimizing over every signed profile in the envelope of Section 2, the resulting score per unit of profile mass is bounded above as follows.

| Target | Tuples | Score at most |
|---|---|---:|
| 2 | Every admissible tuple | $-0.5036$ |
| At most 28 | Every admissible tuple | $-0.0003$ |
| At most 30 | The specified 39 offsets | $-0.0003$ |

The last two bounds use finite rational certificates. The first has a short proof without a numerical search. Section 6 goes further for twins. Even knowing the idealized joint moments of **every** subset of offsets that contains no distance-two pair is consistent with zero twin hits in a single probability model for the profile.

The assertions concern a proposed extension. The authors use the endpoint cost for one pair. Their paper does not require the extension to other pairs. Nothing here challenges their conditional conclusion at 180 or rules out other ways of detecting short gaps.

## 2. Precise class of calculations

Let $H$ be a finite tuple of distinct integer offsets. Admissibility means that for every prime the offsets miss some residue class. On each site take the same finite measure $\nu$ with a nonnegative coordinate $x$ and scale $\rho>0$. Require that the image of $\rho\,d\nu$ under $x$ have density at most 1 on $[0,R]$ and total mass there at most $a$, where

$$
R=0.279875,\qquad a=0.2482.
$$

Work on the product of the individual spaces truncated to $x\le R$. Take a nonzero square-integrable real profile $F$ supported on $\sum_i x_i\le R$. Let $E_S F$ mean integration against $\nu$ in the sites of $S$, a function on the remaining coordinates. Abbreviate $E_{\{i\}}$ to $E_i$. Set

$$
M=\|F\|_2^2,\qquad
J_i=\rho\|E_iF\|_2^2/M,\qquad K_{ij}=\rho^2\|E_{\{i,j\}}F\|_2^2/M .
$$

Write $s=\sum_i J_i$. For a target $D$ call $i,j$ near if $0<|h_i-h_j|\le D$ and far if $|h_i-h_j|>D$. Our upper envelope for the normalized score is

$$
\mathcal S_D=s-1-8\sum_{\{i,j\}\ {\rm far}} K_{ij}. \tag{1}
$$

We require that the numerical lower bounds credited for single prime hits be at most $J_i$, the charge for ordinary mass be at least 1, and the upper bounds charged for far pairs be at least $8K_{ij}$, all in these normalized units. The inequalities below apply to the formula (1) even if one has no arithmetic estimates at all. They do not assert that a particular prime count is at most a particular single-site credit.

### Matching the parameters to the paper

* In Definitions 3.4–3.6 of the [paper](https://hexagonmath.org/pdf/2612.00427v2), $x$ is $\rho$ times the site total and $\rho=0.2624989$. The density of $\rho\,d\nu$ in this coordinate is the Dickman function at $x/c$, $c=0.1668$. The radius cap $0.2798746934$ is smaller than $R$. On $[0,c]$ the density is 1, and on $[c,R]$ it is $1-\log(x/c)$ since $R<2c$. Hence the one-site mass is $2R-c-R\log(R/c)<a$.
* In Definitions 3.12 and 3.14 the label sets partition the retained configuration when a site is integrated out. Their unweighted squared integrals therefore sum to $\|E_iF\|^2$. The released 521 integer pairs have $a_s\le10^{14}$ and $b_s\le0$. The additional weighted energies are nonnegative. With the paper's scale factor $\rho$, its single-site credit divided by $M$ is consequently at most $J_i$.
* Definition 3.13 multiplies the squared two-site integral by $2\rho^2/(0.4999-\bar\xi)^2$, with $0\le\bar\xi<0.4999$ wherever the integrand is used. This is at least $8\rho^2$. Using that cost for every far pair would yield (1) as an upper bound. The proof permits any other costs in the same envelope. The ordinary mass used here is the squared norm of the profile actually used for all terms, corresponding to the restricted profile $G$ of Section 3.5.

The numerical check concerns [the authors' archived coefficients](https://github.com/sahibzada-allahyar/math/blob/19db94c01dae561dba210a21ed3e30594d6f461b/lean/lean_proofs_prime_gaps_180.zip). It does not check their analytic assumptions, run their Lean proof, or verify their fourteen numerical hypotheses.

## 3. A second-moment inequality

Define $A_iF=\rho E_i F$, extended constantly in coordinate $i$ over the truncated site. If $a_0=\rho\nu(x\le R)$, then $A_i^2=a_0 A_i$. The operators are positive, self-adjoint and commute. In the ambient product space, before any projection back to the simplex,

$$
\langle F,A_iF\rangle/M=J_i,\qquad
\langle A_iF,A_jF\rangle/M=K_{ij}\quad(i\ne j).
$$

Thus Cauchy–Schwarz applied to $F$ and $\sum_i A_iF$ gives

$$
s^2\le a s+2\sum_{\rm near} K_{ij}+2\sum_{\rm far} K_{ij}, \tag{2}
$$

where the sums use unordered pairs. It suffices to find a number $C\ge1/4$ with

$$
a s+2\sum_{\rm near} K_{ij}\le C s. \tag{3}
$$

Indeed for $s\le C$ the score is at most $C-1$. For $s>C$ the far sum in (2) is at least $s(s-C)/2$, so

$$
\mathcal S_D\le s-1-4s(s-C)=C-1+(s-C)(1-4s)\le C-1.
$$

**Twins.** Admissibility forbids three offsets $h,h+2,h+4$ because they cover all residues modulo 3. The offsets have a common parity by admissibility modulo 2. Thus the near graph for $D=2$ is a matching. For every neighbor $j$ of $i$, Cauchy–Schwarz in site $j$ gives $K_{ij}\le a J_i$. Summing over directed edges gives (3) with $C=2a=0.4964$. This proves the first row.

## 4. Directed weights on the near pairs

For $0<b<1$ set $c(b)=(1-b)/\log(1/b)$. Suppose each directed near edge $i\to j$ has a number $0<b_{ij}<1$ satisfying

$$
\sum_{j\sim i} b_{ij}\le1,\qquad
c(b_{ij})+c(b_{ji})\ge B=0.7449. \tag{4}
$$

We claim that (3) holds with $C=a+2R/B<0.9997$. We use a weighted version of the argument in [Polymath, Lemma 6.1 and Corollary 6.4](https://arxiv.org/pdf/1407.4897).

Fix $i$, put $G=E_iF$, and write $T=\sum_{k\ne i}x_k$. For each $j\sim i$ let $L_j=x_j+b_{ij}(R-T)$. On the support of $G$ these are nonnegative and $\sum_{j\sim i} L_j\le R$. With the other coordinates fixed, put $u=R-\sum_{k\ne i,j}x_k$. For $u>0$,

$$
\rho\int_{x_j\le u}\frac{d\nu_j}{L_j}
\le\int_0^u\frac{dx}{b_{ij}u+(1-b_{ij})x}
=\frac{1}{c(b_{ij})}.
$$

For $u\le0$ the fiber has zero relevant measure. By weighted Cauchy–Schwarz, integrating the remaining coordinates gives $\rho c(b_{ij})\|E_jG\|_2^2\le\int L_j|G|^2$. Sum in $j$, then multiply by $\rho/M$ to get

$$
\sum_{j\sim i} c(b_{ij}) K_{ij}\le R J_i .
$$

Summing over $i$ and using the second inequality of (4) gives $B\sum_{\rm near}K_{ij}\le R s$, as required.

## 5. Finite certificates

The universal calculation needs only one graph. Let $W=2310=2\cdot3\cdot5\cdot7\cdot11$. For each of these primes choose a missing residue of $H$. The Chinese remainder theorem gives one translation putting the entire tuple in the integers coprime to $W$. On the 480 units modulo $W$, join two residues whose circular distance is between 1 and 28. There are 2,589 unordered edges. A near edge of the translated tuple maps to an edge of this graph. The neighbors of a fixed offset map injectively, since they lie in an interval of length 56, less than $W$. The whole tuple need not inject. Pulling back a solution of (4) therefore preserves both constraints for any admissible tuple and any $D\le28$.

For the second certificate take the 39 offsets in Section 2.3 of the paper directly, with 218 near pairs at $D=30$. Dropping near edges preserves (4).

[check_gap_obstruction.py](check_gap_obstruction.py) constructs and verifies the assignments. The search increases the potential of vertices with too much outgoing weight and uses the potential differences to divide $B$ between the two orientations. The search is dispensable once the assignments are found. Every candidate is checked using integers and fractions. All $b$ have denominator 20,000. To bound $\log(1/b)$ above, reduce by powers of 2 and use, for $1\le t\le 2$, $y=(t-1)/(t+1)$,

$$
0\le\log t-2\sum_{k=0}^{8}\frac{y^{2k+1}}{2k+1}
\le\frac{2 y^{19}}{19(1-y^2)} .
$$

The maximum row numerators in the two runs were 19,995 and 19,992. All edge sums were at least $0.7449$. The same script verifies the one-site mass and the final rational comparison. Run it with Python 3.9 or later. Passing the pinned Lean ZIP as its sole argument also checks the 521 rows in the JSON file used by the definition of archivedRows in TrialArchivedGap180.lean. The code checks the SHA-256 of the JSON and reads it as data.

## 6. A stronger obstruction for the specific gap of two

The matching structure permits an explicit joint distribution. For each two-site component $\{i,j\}$ of the matching, use the three positive operators

$$
A_i,\quad A_j,\quad I-A_i-A_j,
$$

representing only $i$, only $j$, or neither. Positivity holds since $\|A_i\|=\|A_j\|=a_0<1/2$. For an isolated vertex use $A_i,I-A_i$. For any complete choice of outcomes let $T$ be the product of the chosen operators, one per component. These products are positive because distinct components act on separate coordinates. They sum to $I$, so $\langle F,TF\rangle/M$ defines probabilities.

No outcome selects a twin pair. For any set $S$ of offsets with **no two at distance 2**, summing out all unspecified outcomes gives exactly

$$
\Pr(S\text{ all selected})=\langle F,(\prod_{i\in S} A_i)F\rangle/M
=\rho^{|S|}\|E_S F\|_2^2/M .
$$

In particular the single-site moments equal $J_i$ and every far pair moment equals $K_{ij}$, even if the factor 8 is replaced by 1. These are idealized integral values, not known asymptotics for prime constellations. The construction works simultaneously as positive quadratic forms in the profile. Any argument using only these idealized moments and the hit indicators must allow the displayed law. A stronger conclusion requires other information.

[The exact-shift experiment](EXACT_SHIFT.md) gives a related obstruction on the integers for wave estimates and for products of distinct shifts.
