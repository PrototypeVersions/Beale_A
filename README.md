# Beal's conjecture and the limits of the abc bound

Research draft · 13 December 2026

**Status.** The full implication from ordinary abc to Beal remains unresolved here. The strongest result in this repository is a proposed unconditional proof for an infinite family of exponents. The argument for the two prime problems identifies a missing estimate. No claim of novelty or independent proof certification is made.

## Start with the fourth-power result

[**Proof for a fourth power plus an even power equal to a cube**](EVEN_POWER.md). For every integer $m\ge2$, the proposed theorem excludes pairwise coprime positive solutions to

$$
A^4+B^{2m}=C^3.
$$

The key is a rational point of order two on the Frey curve. It comes from factoring $A^4+(B^m)^2$ in the Gaussian integers. Parity of the trace then eliminates five of seven possible reference curves. A rational-isogeny theorem of Lemos eliminates the CM option, and two finite-field computations eliminate the last curve.

This result has the cube on the right. The [second proof](RESIDUES.md) addresses all three placements of the powers and proves two further restrictions.

* For exponents $3,4,n$, at most $O(X/\sqrt{\log X})$ integers $n\le X$ survive the simultaneous test. The excluded set has natural density one among integers. Every prime passes the residue test alone.
* For **every prime** $p\equiv7\bmod12$, the proof excludes **every placement** of $3,4,n$ for every multiple $n$ of $2p$. For example this excludes $n=14,38,62,86$ and $158$. The proof uses the square factorization with the opposite sign and a calculation at 7. A separate integrality theorem and the classification for seventh powers remove the large-prime cutoff.

Both statements allow the exponents 3 and 4 to be replaced by arbitrary positive multiples of themselves.

## What ordinary abc actually yields

Write $H=A^x+B^y=C^z$ for a primitive Beal counterexample with all exponents at least 3. A prime dividing two bases would divide all three. Bases 1 are impossible by the theorem on consecutive perfect powers, since the only consecutive pair above 1 is 8 and 9 and 9 is not a power of exponent at least 3. Two unit summands would give 2.

Order the three exponents temporarily. The only triples with reciprocal sum greater than $5/6$ are $(3,3,3),(3,3,4),(3,3,5)$. The first is excluded by Fermat's Last Theorem. In the other two cases, transferring terms if necessary, the sum of two signed cubes would be a fourth or fifth power. These exponents are covered by [Bennett, Bruni and Freitas, Theorem 1.1](https://personal.math.ubc.ca/~bennett/BeBrFr-final.pdf).

Thus with $R=\operatorname{rad}(ABC)$ and ordinary abc at $\epsilon=1/10$,

$$
R\le ABC<H^{1/x+1/y+1/z}\le H^{5/6},\qquad
H\le K_{1/10}R^{11/10}<K_{1/10}H^{11/12}.
$$

It follows that $H<K_{1/10}^{12}$. Each exponent is at most $\log_2 H$. This gives finiteness. A single exceptional equality could still fit the bound. The [reported effective abc statement](https://github.com/openai/math/blob/main/lean/docs/383.md) includes computability of optimal constants. It would give a finite decision procedure given the effective bound. No completed evaluation and exhaustive exclusion for that bound is supplied here.

[A recent preprint by Różański](https://hexagonmath.org/pdf/2612.00637v3) reports a proof under Baker's specific numerical inequality $H<(6/5)R(\log R)^k/k!$ for $k=\omega(R)$ and $R>2$. That extra numerical assertion is not among the hypotheses used here. The preprint has not been independently verified as part of this project.

## The other routes

For the latest twin-prime calculation see [fixed factor counts](FIXED_COUNTS.md), building on [the reflected divisor sum](REFLECTION.md). For the earlier cancellation regions see [grouped factors](GROUPED.md), [paired factor selection](PAIRED.md) and [the Möbius split](MOBIUS.md). Earlier approaches include [the spectral estimate](SPECTRAL.md) and [the large-factor test](LARGE_FACTOR.md). [Prime pairs](PRIME_PAIRS.md) indexes the earlier reductions and obstruction tests.

| File | Proven or conditional content | Still needed |
|---|---|---|
| [Height bounds](HEIGHT.md) | Under RH for all Dedekind zeta functions, two lower bounds on the radical of the third base in the $(3,4,n)$ family. | An effective, sufficiently sharp upper bound and treatment of the remaining cases. |
| [Prime pairs](PRIME_PAIRS.md) | An unconditional main term plus a signed sum over rough composites, for twins and for binary Goldbach. | Cancellation on the scale of the main term. The fixed-form correlation and prime-predecessor reports do not supply it directly. |
| [Verification code](verify.mjs) | Direct point counts, character sums, all 256 residue subsets, small group calculations and exact finite checks of the divisor split. | The global proofs depend on the cited theorems and on the deductions in the text. |

Run the finite checks with a current Node.js installation. No packages or network access are required.

```sh
node verify.mjs
```

## Independent review and next steps

1. Check the twist convention in FNS Lemma 2.3 and Table 2 against the two exclusions for 96a1. The sign $b=-C$ and the square $a=A^2$ are essential in the standalone proof.
2. Check the fixed choice of reference curve and the inertia pairing comparison for the simultaneous argument. The treatment of $q=p$ matters for a product containing small primes.
3. For further work on positive squares the surviving factorization has $v^2=r^3+2s^3$ and a signed square root of $W$ equal to $r^3-2s^3$. The remaining reference curves are 27a1, 864b1 and 864c1. A way to exclude these would extend the even-exponent result to the other placements.
4. For the unrestricted Beal problem, reducing to a prime divisor of an exponent does not create a second distinct prime divisor. The simultaneous argument alone cannot resolve the prime-exponent cases. The analogues for signatures without a cube or fourth power also remain open in this work.

The earlier [single-prime project](https://github.com/PrototypeVersions/abc_BealeChat2) provided the starting point for the trace and pairing calculations.
