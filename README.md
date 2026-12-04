# The parity constant

### A Möbius–totient sum, the twin prime constant, and the Goldbach parity barrier

This repository contains a research note and numerical verification for the identity

\[
\boxed{
\lim_{D\to\infty}
\sum_{\substack{d\le D\\(d,n)=1}}
\mu(d)\frac{\log d}{\phi(d)}
=
-\frac{n}{\phi(n)}
\prod_{p\nmid n}\left(1-\frac{1}{(p-1)^2}\right).
}
\]

For \(n=2\) this is the odd sum

\[
\sum_{\substack{d\le D\\ d\ \mathrm{odd}}}
\mu(d)\frac{\log d}{\phi(d)}
\longrightarrow
-2C_2,
\qquad
C_2=\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)
=0.660161815846869\ldots
\]

the **twin prime constant**. For \(n=1\) the product contains the factor \(p=2\),
\(1-1/(2-1)^2=0\), so the full sum tends to \(0\).

## Status and novelty

The identity
\[
C_2=\sum_{\substack{d\ge1\ d\ \mathrm{odd}}}rac{\mu(d)}{\phi(d)^2}
\]
is classical (OEIS A005597; Bruckman, 2001), and the full log-weighted sum is a standard
exercise. The general-\(n\) limit proved in the note is an elementary consequence of the prime
number theorem and Möbius inversion; we have not found this exact statement in the literature,
but it may be folklore. The contribution here is the explicit formula, its connection to the
Goldbach parity barrier, and the numerical verification. It is not a proof of Goldbach.

## Status

- **Proved in the note:** the general formula above, using the prime number theorem in the
  standard form \(\sum_{m\le y}\mu(m)/m\to0\) and
  \(\sum_{m\le y}\mu(m)\log m/m\to-1\).
- **Numerically verified:** the odd-sum limit, the general formula for selected \(n\), and the
  finite Goldbach parity inequality for all even \(n\le3\cdot10^8\). The worst case is still
  \(n=185074\), \(D=96\), with \(S=-1.103046716\ldots\).
- **New structural reduction:** an exact prime decomposition of \(S(n,D)\) and a
  *correction-domination conjecture* \(R(n,D)\le R_{\max}(D)\), verified exhaustively for all
  even \(n\le3\cdot10^8\) and by random tests up to \(D=10^5\). Together with the verified envelope
  \(B(D)+R_{\max}(D)\le-1.0820088968\) for \(D\ge59\), this would prove the finite inequality
  for all \(n\).
- **Not proved here:** the correction-domination conjecture, the finite-\(D\) Goldbach parity
  inequality \(S(n,D(n))<-1\) for all even \(n>3\cdot10^8\), and therefore **not** Goldbach.

This is a research note, not a peer-reviewed paper and not a proof of Goldbach.

## The proof in one paragraph

Write

\[
f_n(m)=
\begin{cases}
\mu(m)\,m/\phi(m), & (m,n)=1,\\
0, & (m,n)>1,
\end{cases}
\qquad
h_n=f_n*1,
\]

so that \(f_n=h_n*\mu\) by Möbius inversion. Then

\[
S(n,D)
=
\sum_{d\le D}h_n(d)
\sum_{e\le D/d}\mu(e)\frac{\log(de)}{de}.
\]

The inner sum tends to \(-1/d\) by the prime number theorem, and the outer sum is dominated by
the absolutely convergent series

\[
\sum_{d\ge1}\frac{|h_n(d)|(1+\log d)}{d}<\infty.
\]

Therefore

\[
\lim_{D\to\infty}S(n,D)
=
-\sum_{d\ge1}\frac{h_n(d)}{d}.
\]

The Dirichlet series is evaluated by its Euler product:

\[
\sum_{d\ge1}\frac{h_n(d)}{d}
=
\prod_{p\mid n}\left(1+\frac{1}{p-1}\right)
\prod_{p\nmid n}\left(1-\frac{1}{(p-1)^2}\right)
=
\frac{n}{\phi(n)}
\prod_{p\nmid n}\left(1-\frac{1}{(p-1)^2}\right).
\]

See [`paper/parity_constant.md`](paper/parity_constant.md) for the full proof.

## Numerical verification

The odd sum approaches \(-2C_2=-1.3203236316\ldots\):

| \(D\) | \(B(D)\) | \(B(D)+2C_2\) |
|---:|---:|---:|
| \(10^3\) | \(-1.341132\) | \(-0.020808\) |
| \(10^4\) | \(-1.344972\) | \(-0.024648\) |
| \(10^5\) | \(-1.324307\) | \(-0.003983\) |
| \(10^6\) | \(-1.317102\) | \(0.003222\) |
| \(10^7\) | \(-1.319051\) | \(0.001272\) |

The general formula for selected \(n\) at \(D=10^6\):

| \(n\) | formula | \(S(n,10^6)\) |
|---|---:|---:|
| \(6\) | \(-2.640647\) | \(-2.639446\) |
| \(74\) | \(-1.358047\) | \(-1.355240\) |
| \(202\) | \(-1.333660\) | \(-1.331014\) |
| \(185074\) | \(-1.416477\) | \(-1.414910\) |

The finite Goldbach parity inequality

\[
S(n,D(n))<-1,
\qquad
D(n)=\operatorname{isqrt}\!\left(n\ \operatorname{div}\ \operatorname{isqrt}(\operatorname{isqrt}(n))\right),
\]

was checked for all even \(n\le10^7\). The minimum of \(-S\) is

\[
1.103046716\ldots
\quad\text{at}\quad
n=185074=2\cdot37\cdot41\cdot61,\quad D=96.
\]

This is numerical evidence, not a proof for all \(n\). The real-valued shorthand
\(\lfloor\sqrt{n/\sqrt{\sqrt n}}\rfloor\) gives \(94\) for this \(n\); the integer definition
above is the one used in the Goldbach reduction and in the code.

## Reproducing

Requirements: Python 3 with NumPy.

```bash
python3 numerics/verify_limit.py 1000000
python3 numerics/verify_general.py 1000000
python3 numerics/scan_parity.py 10000000
```

The first two scripts use direct sums; the third uses the exact inclusion–exclusion formula over
the prime factors of \(n\).

## Caveats

- The proof uses the classical prime number theorem estimates (Landau's theorem) for the Möbius
  function. These are standard but are not formalized in Mathlib, so this is not a Lean proof.
- The finite-range inequality \(S(n,D(n))<-1\) is verified numerically but not proved.
- Goldbach is not proved.

## Author

Alejandro Blackburn ([@AB6162](https://github.com/AB6162)).

The work was assisted by an AI coding/research agent (opencode, model `deepseek-v4.1-flash`).
