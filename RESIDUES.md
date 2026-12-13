# Simultaneous restrictions on the third exponent

## Statement

Let $n\ge 3$ and consider a primitive solution with pairwise coprime bases to

$$
u^3+v^4=W,\qquad W=\pm w^n,\qquad |u|,v,w>1.
$$

Moving terms and using the sign of the cube covers all placements of powers with exponents $3,4,n$. Absorbing powers into the bases also covers $3r,4s,n$.

**Theorem 1.** Write $P$ for the set of distinct prime divisors $p\ge 11$ of $n$, and $M$ for their product. The residues modulo 24 of **all primes in P must fit into one row** of this table.

| Source | Allowed residues |
|---|---|
| CM by $\mathbb Q(\sqrt{-3})$ | 5, 11, 17, 23 |
| CM by $\mathbb Q(i)$ | 7, 11, 19, 23 |
| $(6/p)=1$ | 1, 5, 19, 23 |
| $(3/p)=1$ | 1, 11, 13, 23 |

Only $O(X/\sqrt{\log X})$ integers $n\le X$ pass. The test alone passes every prime exponent. No form of abc is assumed.

**Theorem 2.** If $n$ is even, only the first and last rows are needed to cover all possible residue sets. In particular there is no primitive solution for any multiple of $2p$ with prime $p$ and $p\equiv7\pmod{12}$. This includes $n=14,38,62,86$ and $158$ and works for every placement of the powers.

These are proposed deductions from published modular results and the finite calculations in [verify.mjs](verify.mjs). Earlier [single-prime computations](https://github.com/PrototypeVersions/abc_BealeChat2/blob/main/DISTINCT_EXPONENT_CM.md) suggested the local tests. The point here is that the reference curve, relevant twist characters and local rows can be held fixed across different prime divisors of the same exponent.

## 1. Why the curve and the parity of its twist are fixed

For Theorem 1 there is nothing to show when $|P|\le 1$. In what follows assume either $|P|\ge 2$ or $\max P\ge19$. For each $p\in P$ take

$$
a=v^2,\quad b=u,\quad c=\operatorname{sgn}(W) w^{n/p}.
$$

These are nonzero coprime integers satisfying $a^2+b^3=c^p$. In [Freitas, Naskręcki and Stoll](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf) (FNS), Proposition 2.4 and Lemma 2.3 give a twist $d\in\{\pm1,\pm2,\pm3,\pm6\}$ and one of seven reference curves $E$ such that

$$
F:y^2=x^3+3ux-2v^2,\quad \Delta_F=-1728W,\qquad F^{(d)}[p]\simeq E[p].
$$

The isomorphism is a Galois-module isomorphism. Equivalently $F[p]\simeq E^{(d)}[p]$.

FNS Table 3 and the observation immediately below it determine the reference label by $(a\bmod 36,b\bmod24)$, independent of $p$. Table 1 fixes the parity of $d$. Row 3 would require $a\equiv2\bmod4$, impossible. In row 2 the twist is odd for $b\equiv 1,5\bmod8$ and even for $b\equiv3,7\bmod8$. In each other possible row its parity is fixed.

## 2. Trace comparison including the residual prime

Let $q\ge 5$ be prime and write $\chi_q$ for its quadratic character. Define

$$
t_q=\begin{cases}
a_q(F) & q\nmid W,\\
\chi_q(-3)(q+1)&q\mid W.
\end{cases}
\qquad
t_q\equiv \chi_q(d)a_q(E)\pmod p. \tag{1}
$$

Here $a_q$ is $q+1$ minus the point count of a good reduction. For $q\mid W$ primitivity makes $u,v$ units. Put $h=v^2/u$ modulo $q$. Then $h^2=-u$, $h^3=-v^2$, and the cubic is $(x-h)^2(x+2h)$. The reduction is multiplicative, split exactly when $3h$ is square. Since $\chi_q(h)=\chi_q(-1)$ the sign is $\chi_q(-3)$. At $q\ne p$, the good-reduction trace or the two Tate-curve characters give (1).

For $q=p$ use [Darmon, Diamond and Taylor, Propositions 2.11 and 2.12](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf). Good supersingular reduction gives local irreducibility and trace $a_p\equiv0\bmod p$, forcing the same case on both sides. In the ordinary case the unique unramified constituent has Frobenius eigenvalue $a_p\bmod p$, by the Frobenius polynomial on the étale quotient. In the multiplicative case its eigenvalue is the split sign. The other constituent has nontrivial cyclotomic inertia. Matching unramified constituents gives (1), since $p+1\equiv1\bmod p$.

The primes 5 and 7 are good for $F$. Otherwise (1) with the largest $p\ge13$ forces it to divide a nonzero difference bounded by $q+1+4\le12$, using the exact reference traces below. At these two good primes, $4\sqrt7<11$, so the traces agree exactly for each $p$. On each parity class the map $d\mapsto(\chi_5(d),\chi_7(d))$ is injective on the allowed twist set. This fixes $d$ if both reference traces are nonzero.

For 27a1 the two possibilities $-2,6$ from Table 1 have ratio $-3$. The trace vanishes when $\chi_q(-3)=-1$, by bijectivity of cubing. For 288a1, parity and $\chi_5(d)$ fix $d$ up to sign, and the trace vanishes for $q\equiv3\bmod4$ by pairing $x$ with $-x$. Thus in all cases the right side of (1), as an integer at each $q$, is independent of $p$. Equation (1) holds **modulo the product M** for any one of the actual twists.

## 3. Six finite calculations

Abbreviate 864a1, 864b1, 864c1 by A, B, C, respectively. Start with all eight twists for each label, restricting 27a1 to $-2,6$ and 54a1 to $1,-3$ by FNS Table 1. Restrict 96a1 to $-3,6$ by Table 2, since only $1$ among $\pm1$ is a square modulo 9. For C, Table 1 allows only even twists once row 3 is excluded. Using supersets of all possibilities is harmless.

| $q$ | 27a1 | 54a1 | 96a1 | 288a1 | A | B | C | Pairs left |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 3 | 2 | −4 | −1 | 2 | −2 | 29 |
| 7 | −1 | −1 | −4 | 0 | −3 | −3 | 1 | 19 |
| 11 | 0 | −3 | 4 | 0 | 3 | −6 | −2 | 17 |
| 13 | 5 | −4 | −2 | −6 | 0 | −3 | 1 | 16 |
| 17 | 0 | 0 | −6 | −8 | 4 | −2 | −6 | 14 |
| 19 | −7 | 2 | −4 | 0 | −6 | 3 | −5 | 13 |

For each prime in the table, loop over all $0\le u,v<q$ with $u^3+v^4\ne0\bmod q$. Form the set of traces $-\sum_x\chi_q(x^3+3ux-2v^2)$ and adjoin $\chi_q(-3)(q+1)$. Keep a pair if its twisted reference trace lies in this set. This is exact if $M\ge29$ since $q+1+2\sqrt q<29$. For $M=19,23$ instead keep the pair if some member of the set is congruent to the target modulo $M$, using (1) even at $q=p$. The verifier checks that this gives the same successive counts and the same final pairs. It also repeats this congruence test for 29, 31 and 37. The last column counts survivors after each successive test. The final possibilities are

$$
(27\mathrm{a}1,-2\text{ or }6),\quad (288\mathrm{a}1,\text{any}),\quad
(A,-3),\quad(B,-6),\quad(C,2).
$$

In particular $\gcd(W,6)=1$. Divisibility by 2 or 3 would force 54a1 or 96a1 respectively by the first rows of FNS Tables 1 and 2.

## 4. A single pairing type at 2 and 3

Write $s_j=(j/p)$ for a Legendre symbol. The multiplier of the Weil pairing under one global isomorphism has the same square class at 2 and 3. FNS Lemmas 5.2 and 5.3 give the following signs, with $+$ meaning a square. The comparison is on inertia, so an unramified local twist does not affect it.

| Curve and twist | Table 1 row | Table 2 row | Sign at 2 | Sign at 3 |
|---|---:|---:|---|---|
| A, −3 | 2 | 7 | $s_2$ | $s_3$ |
| B, −6 | 2 | 5 | $s_2$ | $s_3$ |
| B, −6 | 6 | 5 | $+$ | $s_3$ |
| C, 2 | 5 | 5 | $+$ | $s_3$ |

At 3 a square cannot be $\pm3\bmod9$, excluding rows 3 and 4 of Table 2. At 2 row 3 is impossible and the odd twist for A excludes row 6. For B the two possible rows correspond to different residues of the same integers $a,b$. They cannot be selected separately for each $p$.

Thus either $s_2=s_3$ for all $p\in P$, or $s_3=1$ for all such primes. This gives the last two rows in Theorem 1 by quadratic reciprocity.

For 27a1, FNS Lemma 6.1 excludes $p\equiv1\bmod3$ for $p\ge17$. For 288a1 it excludes $p\equiv1\bmod4$. At 13, FNS Lemma 8.2 excludes both curves. At 11 the residue 11 is allowed in both CM rows, so no small-prime exclusion is needed there. These give the first two rows and complete the modular part of Theorem 1.

## 5. Count and examples

Fix a row. Let $S$ consist of integers supported on primes in it, together with $2,3,5,7$. Four out of the eight reduced classes modulo 24 are allowed. [Mertens' theorem in arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf) gives

$$
\sum_{m\le X,\ m\in S}\frac1m\le
\prod_{p\le X,\ p\in S}(1-1/p)^{-1}\ll\sqrt{\log X}.
$$

Decomposing $\log m$ by prime powers, and using Chebyshev's bound, yields

$$
\sum_{m\le X,\ m\in S}\log m
\le\sum_{s\le X,\ s\in S}\ \sum_{p^j\le X/s}\log p
\ll X\sqrt{\log X}.
$$

Each $m>\sqrt X$ contributes at least $\frac12\log X$. Adding the smaller integers and summing the four bounds proves Theorem 1.

The minimal forbidden pairs are (1,7), (1,17), (5,7), (5,13), (7,13), (7,17), (13,17), (13,19), (17,19). The minimal forbidden triples are (1,5,11), (1,11,19), (5,11,19). The script checks all 256 subsets of the reduced residues.

For example $73\cdot79=5767$ has residues 1 and 7. Every multiple is excluded. The primes $73,53,59$ have residues 1, 5 and 11. Every pair fits a row but the three together do not. This excludes all multiples of $228271$.

## 6. Even exponents and the other sign

Suppose $n$ is even. To prove the two-row assertion when $P$ is empty or a singleton below 19, note that $11,13,17$ all belong to the union of the first and fourth rows. In the remaining cases Sections 1–4 apply. The case $W<0$ would give $v^4+w^n=(-u)^3$, excluded by [the even-power theorem](EVEN_POWER.md). Write $W=t^2$ with $t=w^{n/2}$. By Section 3, $t$ is odd.

First, $F$ has no rational point of order two. Indeed, for 27a1, A, B and C the odd trace at 5 or 7 excludes such a point by exact trace matching. For 288a1, a rational point of order two would yield a cyclic isogeny. The invariant $j(F)=1728u^3/W$ is nonintegral since $w>1$ is coprime to $6u$. For 288a1 choose any $p\in P$. The CM restrictions in Section 4 imply $p\equiv3\bmod4$, so $p$ is inert in $\mathbb Q(i)$. The image on the CM reference, also after twisting, lies in the normalizer of a **nonsplit** Cartan. Indeed multiplication by $i$ generates the field $\mathbb F_{p^2}$ in the endomorphism algebra of the two-dimensional space, and Galois normalizes it. By [Lemos, Proposition 48](https://wrap.warwick.ac.uk/id/eprint/94788/1/WRAP_Theses_Lemos_2017.pdf), a curve with a rational 2-isogeny and this image condition at $p\notin\{2,3,5,7,13\}$ must have integral $j$. Here $p\ge11$ and $p\ne13$, giving the contradiction. This integrality result avoids the restriction $p>37$ in the full surjectivity theorem.

Factor

$$
(v^2+t)(v^2-t)=-u^3.
$$

If $v$ were even, the factors would be odd and coprime, hence signed cubes $r^3,s^3$. Then $rs=-u$ and $r+s$ is a rational root of $x^3+3ux-2v^2$, a contradiction. So $v$ is odd. This removes both rows with Table 1 index 2 in Section 4, which require $v^2\equiv0\bmod4$. Only the last two non-CM lines in that table remain.

Finally the two displayed factors now have gcd 2. One has 2-adic valuation exactly 1. The other's valuation is 2 modulo 3, since their product is a cube up to sign. All odd valuations are multiples of 3. After interchanging factors if necessary they are $2r^3,4s^3$ with $r,s$ signed integers.

The prime 7 is good, so $7\nmid t$. Reducing the factorization modulo 7, the two values lie respectively in $\{0,\pm2\}$ and $\{0,\pm4\}$. At least one is nonzero, and neither set contains a nonzero cube modulo 7. If $x$ were a root of $x^3+3ux-2v^2$ in this field, take roots $R,S$ of $Z^2-xZ-u=0$ in its algebraic closure. Then $R^3+S^3=2v^2$ and $R^3S^3=-u^3$. Hence their cubes are $v^2\pm t$, distinct and in the ground field. Frobenius cannot interchange $R,S$ since their cubes are distinct. Both roots therefore belong to the ground field, which contradicts the noncube just found.

Thus $F$ has no point of order two modulo 7, giving odd trace there. This excludes 288a1, whose trace is zero. Only the first and fourth rows of Theorem 1 remain. Neither contains 7 or 19 modulo 24. This excludes divisibility of $n$ by $2p$ for any prime $p\ge11$ with $p\equiv7\bmod12$.

The single prime in that progression below 11 is 7. If $14\mid n$, the triple $(v^2,u,\operatorname{sgn}(W)w^{n/7})$ would be a primitive solution of $x^2+y^3=z^7$ with $|z|$ a square greater than one. In [Poonen, Schaefer and Stoll, Theorem 1.1](https://math.mit.edu/~poonen/papers/pss.pdf), the only absolute values of $z$ greater than one are $2,17,65,113$. None is square. This completes Theorem 2. $\square$

The positive-square argument also applies whenever $W$ is a positive square and a prime divisor of $n$ exceeds 37, without requiring $n$ even.
