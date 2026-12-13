# A fourth power plus an even power cannot be a primitive cube

**Proposed theorem.** Let $m\ge 2$ be an integer. There are no pairwise coprime positive integers $A,B,C$ satisfying

$$
A^4+B^{2m}=C^3.
$$

In particular this gives the Beal conclusion for exponents $(4r,2m,3s)$ in that order, with $r,s\ge 1$ and $m\ge 2$. Absorb $r$ and $s$ into the corresponding bases. A prime dividing two bases would divide all three.

The direction of the equality matters. Making an even power the result would change an essential sign in the proof. No form of abc or the Riemann hypothesis is used. This is a research draft, with no claim of priority.

## 1. Reduction to a large prime

If $m$ is even, we have a sum of two fourth powers equal to a cube. Apply the classical exponent-four case of [Darmon–Merel, Main Theorem, part 3](https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf). The modularity hypothesis in the general statement is now a theorem, and this small exponent case also predates it.

If an odd prime $p\le 37$ divides $m$, set $x=A^2$, $y=B^{m/p}$ and $z=C$. Then $x^2+y^{2p}=z^3$, with nonzero coprime entries, contrary to [Dahmen, Corollary 2](https://www.few.vu.nl/~sdn249/Modular2_2n_3.pdf). That corollary covers indices up to $10^7$ other than $1,2,4$, including $31$.

It remains to handle a prime $p\mid m$ with $p>37$. Put $T=B^m$. Here $B>1$, since $A^4+1=C^3$ is impossible by Mihăilescu's theorem for $A>1$, and $1+1$ is not a cube. Define

$$
a=A^2,\quad b=-C,\quad c=-B^{2m/p},\quad a^2+b^3=c^p=-T^2.
$$

These are coprime nonzero integers. The sign works because $p$ is odd.

## 2. A rational point of order two

Take the Frey curve of [Freitas, Naskręcki and Stoll](https://mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf), abbreviated FNS. Its equation and invariants are

$$
F:\quad y^2=x^3-3Cx-2A^2,\quad \Delta_F=1728T^2,\quad j(F)=1728C^3/T^2.
$$

The summands $A^4,T^2$ have opposite parity. If both were odd their sum would be $2\bmod 4$, impossible for a cube. In the Gaussian integers the factors $A^2+iT$ and $A^2-iT$ are relatively prime. A common prime would divide both $2A^2$ and $2iT$, thus lie above 2, and opposite parity rules out $1+i$. Their product is $C^3$. Unique factorization and the fact that every Gaussian unit is a cube give

$$
A^2+iT=(r+is)^3,\qquad C=r^2+s^2,\qquad A^2=r^3-3rs^2.
$$

Consequently $(2r)^3-3C(2r)-2A^2=0$. Thus $(2r,0)$ is a rational point of order two. This gives a rational cyclic 2-isogeny and forces the trace at every odd good prime to be even.

Also $j(F)$ is nonintegral. A prime dividing $B$ is coprime to $C$ and has valuation at least $2m$ in $T^2$, greater than its valuation in $1728$. Since CM $j$-invariants are algebraic integers, $F$ has no complex multiplication. By [Lemos, Theorem 1.3](https://doi.org/10.1007/s00209-018-2189-8), which restates his rational-isogeny theorem, the action on $F[p]$ is surjective for $p>37$.

## 3. Reducing seven reference curves to one

By FNS Lemma 2.3, applied to the primitive triple above and using irreducibility from surjectivity, there is a twist $d\in\{\pm1,\pm2,\pm3,\pm6\}$ such that $F^{(d)}[p]\simeq E[p]$ for one of seven curves. Equivalently $F[p]\simeq E^{(d)}[p]$. These are isomorphisms of Galois modules over the rationals. All seven reference curves and their indicated twists have good reduction outside 2 and 3.

For $q=5,7,17$, the curve $F$ must have good reduction. In fact if $q\mid T$, the displayed model has multiplicative reduction there since $c_4=144C$ is a unit. The Tate-curve characters would give

$$
\pm(q+1)\equiv (d/q)a_q(E)\pmod p.
$$

Here $(d/q)$ denotes the Legendre symbol. The two sides differ by a nonzero integer, by Hasse's bound, of magnitude at most $q+1+2\sqrt q<27<p$. This is impossible. For the local input see [Darmon, Diamond and Taylor, Proposition 2.12](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf). At each of these good primes the trace congruence is an equality of integers since $4\sqrt q<p$.

The reference traces before twisting, computed from the equations just after FNS Lemma 2.3, are

| $q$ | 27a1 | 54a1 | 96a1 | 288a1 | 864a1 | 864b1 | 864c1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 3 | 2 | −4 | −1 | 2 | −2 |
| 7 | −1 | −1 | −4 | 0 | −3 | −3 | 1 |
| 17 | 0 | 0 | −6 | −8 | 4 | −2 | −6 |

Twisting preserves parity. The even traces at 5 and 7 leave only 96a1 and 288a1. The latter has $j=1728$, hence CM by the Gaussian integers. Its mod $p$ image, also after twisting, lies in a Cartan normalizer, a proper subgroup for $p>37$. Indeed, over $\mathbb Q(i)$ the Galois action commutes with multiplication by $i$ and over $\mathbb Q$ it normalizes this algebra. This contradicts surjectivity. Only 96a1 remains.

## 4. Two exact contradictions for 96a1

FNS Table 2, row 1, requires $a\equiv 1$ or $-1\bmod 9$ for 96a1. The latter is impossible for $a=A^2$. In the former case the same row gives exactly $d=-3$ or $6$.

For $q=7,17$ compute the set of good traces for the full family of possible reductions of $F$. Write $\chi_q$ for the quadratic character extended by zero. Allow every $u,v$ modulo $q$ such that $u^3+v^4\ne 0$, including zero values of individual variables. Taking $u=-C,v=A$ gives our reduction. Enumerate

$$
\mathcal T_q=\left\{-\sum_{x\bmod q}\chi_q(x^3+3ux-2v^2)\right\}_{u,v}.
$$

| Twist | Prime | Required trace | All possible traces |
|---|---:|---:|---|
| $-3$ | 7 | $(-3/7)(-4)=-4$ | −5, −3, 0, 1, 2, 4 |
| $6$ | 17 | $(6/17)(-6)=6$ | −8, −7, −6, −4, −3, −2, −1, 0, 2, 3, 4, 5, 8 |

Neither required trace occurs. For reproducibility, [verify.mjs](verify.mjs) counts affine points directly and checks the character sum separately, adding the point at infinity in the definition of the trace. No search over large exponents or bases is involved.

This exhausts all cases. $\square$

## What the square condition contributes

The Gaussian factorization alone works for $X^2+T^2=C^3$ with $X$ arbitrary. The extra condition $X=A^2$ restricts the twist at 3 and removes the required traces at 7 and 17. Dropping this condition would invalidate the last step. This proof does not settle the full $(2,2m,3)$ equation.

The single-prime approach was motivated by the [earlier trace calculations](https://github.com/PrototypeVersions/abc_BealeChat2/blob/main/DISTINCT_EXPONENT_TRACE.md). The conditional height bounds and prime-pair work elsewhere in this repository are independent of this proof.
