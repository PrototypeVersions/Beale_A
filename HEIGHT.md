# Height bounds under the extended Riemann hypothesis

**Hypothesis.** Assume RH for all Dedekind zeta functions. This is the input used from the [reported extended Riemann hypothesis](https://github.com/openai/math/blob/main/lean/docs/384.md). We use its statement conditionally, without assuming that the reported proof has been validated here.

Use the notation of [the simultaneous residue argument](RESIDUES.md). Assume that $n$ has a prime divisor $p>37$. Thus $M$ is the product of **all** distinct prime factors of $n$ at least 11. Define

$$
R_j=\prod_{q:\ j\nmid v_q(|W|)}q,\qquad j=2,3.
$$

**Theorem.** For any primitive solution of $u^3+v^4=W=\pm w^n$ with $|u|,v,w>1$, under the stated hypothesis,

$$
\log R_3\ge M/1536-7,\qquad
\log R_2\ge M/192-6\quad\text{if } W\text{ is not a square}.
$$

The first bound always applies under the hypotheses. Both products divide $\operatorname{rad}(w)$. All logarithms are natural. For small $M$ the lower bounds can be negative, hence uninformative.

## 1. Detecting a difference of traces

By Sections 1–3 of the residue argument we have $\gcd(W,6)=1$, one fixed reference label among 27a1, 288a1, A, B, C and one fixed effective twist character for the traces. At any common good prime $q\ge5$, a difference of the two traces is divisible by $M$, even if $q$ itself divides $M$. Thus if the traces differ,

$$
M\le 4\sqrt q.
$$

We seek such a prime using auxiliary representations modulo 2 and 3. Quadratic twists act by scalars, so they preserve projective actions and trace vanishing.

For a nontrivial Galois field $K/\mathbb Q$ of degree $D$ ramified only at primes dividing $6R_j$, the explicit Chebotarev bound of Bach–Sorenson and the discriminant bound of Serre, as quoted in [Mayle–Wang, Theorem 5 and Lemma 7](https://doi.org/10.1112/blms.13002), give an unramified prime in any prescribed conjugacy class satisfying

$$
\sqrt q\le 4\log |d_K|+2.5D+5\le4D\log(6DR_j)+2.5D+5.
$$

For any upper bound $D_0$ for the degree, enlarge $D$ to $D_0$ on the right before rearranging. A distinguishing class then yields

$$
\log R_j\ge \frac M{16D_0}-\log(6D_0)-\frac58-\frac5{4D_0}.
$$

We will use $D_0=96$ and $12$ respectively.

## 2. Detecting the part left after removing cubes

The representation on $F[3]$ is irreducible over the field of three elements. For A, B, C and 288a1 the exact trace at 5 has square 1 modulo 3, so its Frobenius polynomial has nonsquare discriminant $1-20\equiv 2\bmod 3$. For 27a1 the representation on $F[p]$ for our chosen $p>37$ is not surjective because its reference curve has complex multiplication. As $j(F)=1728u^3/W$ is nonintegral, $F$ is non-CM. [Lemos, Theorem 1.3](https://doi.org/10.1007/s00209-018-2189-8) rules out a rational cyclic isogeny, in particular a stable line in $F[3]$.

The integer $W$ cannot be a signed cube. Otherwise $v^4=W+(-u)^3$ contradicts the solved exponent-four case of the sum of two cubes, as recorded in [Bennett, Bruni and Freitas, Theorem 1.1](https://personal.math.ubc.ca/~bennett/BeBrFr-final.pdf). Choose a prime $r\mid R_3$. We have $r\ge5$. Inertia at $r$ acts trivially on the reference $E[3]$ and by a nonidentity unipotent element on $F[3]$. Indeed $F$ has multiplicative reduction with minimal discriminant valuation $v_r(|W|)$ prime to 3, so the Tate-curve criterion applies. At other multiplicative primes outside $6R_3$ this action on $F[3]$ is unramified. See [Darmon, Diamond and Taylor, Proposition 2.12](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf).

By irreducibility a conjugate unipotent has a different fixed line. With the two lines as coordinate axes, these matrices are nontrivial upper and lower elementary matrices. Their powers give all elementary matrices over the three-element field. Thus the joint image contains $\mathrm{SL}_2(\mathbb F_3)\times\{1\}$.

Pass to projective images. The group $\mathrm{PGL}_2(\mathbb F_3)$ acts faithfully on four lines, hence is $S_4$. The determinant descends modulo scalars, is the sign on $S_4$, and is the same cyclotomic character for the two curves. Its kernel is $A_4$. The joint image contains $A_4\times\{1\}$ and is unramified outside $6R_3$.

Let $H$ be the projective image on $E[3]$. There are two ways to keep the auxiliary field small.

* If $3\nmid |H|$, then $|H|\le8$. Use the field of both projective representations. Its degree is at most $24\cdot8/2=96$, by the common determinant. Choose the class of the element with $F$ component given by $(x,y)\mapsto(-y,x)$ and $E$ component the identity.
* If $3\mid |H|$, retain the full projective action on $F[3]$ and only the action of $H$ on the three partitions of the four lines into two unordered pairs. This uses $S_4\to S_3$ with kernel the Klein four group of double transpositions and the identity. The sign survives. The field thus has degree at most $24\cdot6/2=72$. By Cauchy's theorem $H$ contains a 3-cycle. Lift it to the joint image, then multiply by an element of $A_4\times\{1\}$ so that the $F$ component is again the displayed transformation. This is possible because both have determinant 1. In the quotient choose the class of this element. Every lift of its $E$ component is a 3-cycle, since its order must be divisible by 3 in $S_4$.

In both fields the determinant cuts out $\mathbb Q(\sqrt{-3})$, so 3 is ramified. The selected unramified prime satisfies $q\equiv1\bmod3$, hence $q\ge5$. The $F$ transformation has irreducible polynomial $X^2+1$ modulo 3, unchanged on replacing the matrix by its negative. Multiplicative reduction would preserve a line, so $q$ is good. Its trace on $F$ is zero modulo 3. On $E$ a scalar or a projective 3-cycle has nonzero trace modulo 3. In fact a trace-zero matrix would square to a scalar by Cayley–Hamilton, and an invertible scalar itself has nonzero trace. This distinguishes the traces even after twisting and proves the first bound.

## 3. Detecting the part left after removing squares

Assume $W$ is not a square. The cubic $x^3+3ux-2v^2$ is irreducible over the rationals. As in Section 6 of the residue proof, odd trace at 5 or 7 excludes rational 2-torsion except for 288a1, and Lemos excludes it there. The cubic discriminant is $-108W$ of square class $-3W$, which is nonsquare since $3\nmid W$. Thus its splitting field has group $S_3$.

The reference 2-division cubic has discriminant of class $-6$ for A and $-3$ otherwise, computed after completing the square in the reference models. These differ from $-3W$ since $2\nmid W$ and $W$ is not a square. The splitting field has a unique quadratic subfield. Adjoining the square root of the reference discriminant therefore yields degree 12 with group $S_3\times C_2$. By the same Tate criterion at 2-torsion the field is unramified outside $6R_2$.

Choose the class of a 3-cycle on the first cubic and the nonidentity element on the quadratic field. The prime 3 ramifies in the latter. At 2, if $v$ is odd the first cubic is Eisenstein, so 2 ramifies. If $v$ is even, $u$ is odd and 0 is a simple root modulo 2, giving a 2-adic root. Thus 2 cannot be an unramified 3-cycle.

At the selected prime $q\ge5$ a 3-cycle acts without an invariant line on $F[2]$, excluding multiplicative reduction. Its trace is odd. The reference action on the roots is an odd permutation, necessarily a transposition, so its trace is even. This proves the second bound. $\square$

## 4. Consequence for ordinary abc

Take $H_0=\max(|u|^3,v^4,w^n)$. In the associated positive sum the radical is at most $H_0^{7/12+1/n}$. Ordinary abc at $\epsilon=1/4$ would therefore require

$$
\log K_{1/4}\ge(13n/48-5/4)\log w.
$$

For example if $W$ is nonsquare the right side is at least $(13n/48-5/4)(M/192-6)$. This quantifies how large an exception would have to be. There is still no contradiction with the mere existence of a constant. The argument does not assume any specific numerical version of abc.
