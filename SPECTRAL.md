# A larger cancellation region for the integer shift 2

13 December 2026. This deduction uses [Pascadi, Theorem 4.7, equation (4.10)](https://arxiv.org/pdf/2611.34917#page=41) as a preprint input. Neither that input nor this application has been independently certified here. The earlier [symmetric split](SYMMETRIC_PAIRS.md) is left unchanged.

## Result

Keep the notation and cutoffs of the symmetric split, with $h=2$ only. Thus $m=kd$ lies in $(X/3,2X/3]$, $m-2=ar$, both integers are free of primes through $z$, $k,a>1$ and $d,r>D=X^{1/2-o(1)}$. Write

$$
s=\log(dr)/\log X-1,\qquad w=|\log(d/r)|/\log X.
$$

For any fixed $0<\lambda<1$ we may discard from the signed sum over these factorizations **all** terms satisfying both

$$
15s+5w\le\lambda,\qquad 389s+97w\le25\lambda. \tag{1}
$$

In particular the contribution of that region with weights $\mu(d)\mu(r)\log k\log a$ is $o(X)$. Let $T'$ denote the sum on the complement, with no other product cutoff. Then

$$
\sum_{\substack{m\in(X/3,2X/3]\\m,m-2\ \mathrm{prime}}}
\log m\log(m-2)=XS(2)/3+T'+o(X).
$$

Since $w\le s+o(1)$ this works for any fixed product exponent $dr\le X^{1+\sigma}$ with $\sigma<1/20$ by choosing $\lambda$ sufficiently close to one. For $w=o(1)$ the limiting excess exponent is $25/389$. The previous excess exponents were $1/38$ and $1/33$, respectively. None of the limiting endpoints is claimed.

## Proof

Use Sections 2–5 of the symmetric split up through the separation of variables. Here are the details affected by the change of region.

* Each row of (1), written $cs+ew\le f$, requires both $d^{c+e}r^{c-e}\le X^{c+f}$ and its transpose. At fixed $r$ the $d$ range from $D$ to the upper endpoint is an interval, possibly empty. Thus the zero frequency is negligible by the difference of the two harmonic estimates in (3) of the symmetric split. The lower endpoint is eventually above $X^{1/3}$. Cap the upper endpoint at $X$.
* Keep dyadic blocks meeting the region. On nonzero frequencies separate the four conditions by truncated Perron, replacing each right side by its floor plus $1/2$. Height $X^{1000}$ and real part $1/\log X$ suffice because the integer products are at most $X^{778}$. The cost is a power of $\log X$ and the error is negligible even after absolute summation. Smooth Fourier separation is unchanged.
* In the notation of (5) there, $g=(e,f)\mid 2$ for the two small sieve divisors and the phase multiplier is $\vartheta=\pm 2/g$. Use $M\ge N$ for the **larger and smaller dyadic scales** of $de/g,rf/g$, not for the multiplier. Pascadi allows either order. Because $e,f=X^{o(1)}$, the exponents of $M,N$ are $m_0=(1+s+w)/2$ and $n_0=(1+s-w)/2$ up to $o(1)$, using a point of the block in the region. For the absolute frequency scale $A$ we have $A\le X^{s+\epsilon+o(1)}$ after Fourier decay. Thus $s\ge-o(1)$ and $0\le w\le s+o(1)$.

The three squared coefficient norms are at most $M,N,A$ times $X^{o(1)}$ after taking out the Poisson prefactor. Hence the squared contribution of a separated sum is bounded by

$$
X^{o(1)}(X/(MN))^2 MNA\,\mathcal B
\le X^{1+\epsilon+o(1)}\mathcal B,
$$

where $\mathcal B$ is the parenthesis in Pascadi (4.10). To evaluate it we can take the exponent of $A$ to be $s$ at cost $O(\epsilon)+o(1)$ in all exponents, since the powers are nonnegative. The multiplier is bounded. With $\theta=7/64$, for $i,j\in\{0,1\}$ set

$$
K=s+\tfrac32 n_0+i(s+3m_0-3n_0)/8+j\theta(3m_0-2n_0),
\qquad b=2-i-7j\theta>0.
$$

Here $K$ is the **exponent** of the quantity called $K$ in that theorem. The 17 exponents of $\mathcal B$ are $2s$ and, for each of the four choices,

$$
K,\quad\frac{K+2bm_0}{b+1},\quad
\frac{K+b(3m_0+2s)}{2b+1},\quad
\frac{3K+b(2m_0+2n_0+s)}{2b+3}.
$$

All are affine. In $0\le w\le s$, the polygon at $\lambda=1$ has vertices

$$
(0,0),\quad(25/389,0),\quad(2/35,1/35),\quad(1/20,1/20).
$$

At the origin all exponents are strictly below 1. At the other vertices their maximum is 1. [Exact rational arithmetic](check_spectral.py) verifies these substitutions. Conversely the second expression with $i=0$ and $j=0,1$ requires exactly the two respective inequalities in (1) at $\lambda=1$ for an exponent at most 1. Scaling the polygon by $\lambda<1$ gives a fixed saving by affinity. Take $\epsilon$ small enough to retain it. All small sieve choices, separations and blocks together cost $X^{o(1)}$. This proves the assertion.

The bounded multiplier matters. For Goldbach the term $|\vartheta|A^2$ can be as large as $XA^2$ when $g=1$. This argument gives no such extension there.

## How much is left?

For comparison use the limiting unsigned mass over the full square of multiplier exponents $u=\log k/\log X,v=\log a/\log X$ in $(0,1/2)^2$, with density $uv$ as in Section 6 of the symmetric split.

For clarity, the percentages below are solely integrals of the reference density. No estimate of the actual strip at $s=0$ is needed. Equivalently compare only the difference of the two polygons, which stays away from $s=0$ and is covered directly by Section 6. In the limit $u,v=(1-s\pm w)/2$ in either order. After folding the two orders the Jacobian factor is one. The reference fraction is

$$
64\int_{\text{polygon}}\frac{(1-s)^2-w^2}{4}\,ds\,dw.
$$

As $\lambda$ tends to one after the large-$X$ limit, the old polygon $33s+5w\le1$ covers about 0.614% and the new polygon about 2.415%. The gain is about 1.800 percentage points of unsigned reference mass. This measures neither the signed contribution nor the probability of finishing a proof.

## Connection to the polynomial proof and next step

[Lichtman, Proposition 2 and Sections 4–5](https://github.com/primitiveprime/TwinGoldFqt/blob/67d6ad6bf08ec995e388916cc9f79ba55e717019/TwinGoldFqt.pdf) parametrizes a fixed determinant by two affine forms. The corresponding integer identity here is $kd-ar=2$. What fails to transfer directly is the large family of polynomials with identical derivative obtained by adding $p$th powers, followed by the discriminant character formula for Möbius signs. Every additive derivation on the integers satisfying the Leibniz rule kills 1 and hence all integers. It cannot supply the varying derivative data used there. This only excludes a literal imitation.

The new estimate handles the inverse phases without using cancellation inside either Möbius coefficient. A concrete next test is the balanced block $s=1/15,w=0$. In that block the second expression for $i=0,j=1$ already exceeds 1. Even taking $\theta=0$ leaves equality from $i=j=0$. A further advance there needs some additional saving, for example by retaining the actual divisor coefficients. Any such advance would still need to address the rest of $T'$. A sufficient open bound is $T'\ge-(S(2)/3-\epsilon)X$ along an unbounded sequence for some fixed $\epsilon>0$.
