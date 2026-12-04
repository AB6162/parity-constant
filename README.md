# The parity constant

### A Möbius–totient sum, the twin prime constant, and a parity barrier

This repository contains a mathematical note and numerical verification for the identity

\[
\boxed{
\sum_{\substack{n\le x\\ n\ \mathrm{odd}}}
\mu(n)\frac{\log n}{\phi(n)}
\;\longrightarrow\;
-2C_2
\qquad (x\to\infty)
}
\]

where

\[
C_2=\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)
=0.660161815846869\ldots
\]

is the **twin prime constant**.

Equivalently, the full sum over all \(n\) converges to \(0\):

\[
\sum_{n\le x}\mu(n)\frac{\log n}{\phi(n)}\longrightarrow 0,
\]

because the Euler product contains the factor \(p=2\),

\[
1-\frac{1}{(2-1)^2}=0.
\]

The odd sum keeps the \(p>2\) factors, hence \(-2C_2\).

## Status

- **Proved in the note:** the limit above, assuming the prime number theorem in the standard form
  \(\sum_{n\le x}\mu(n)=o(x)\).
- **Numerically verified:** the partial sums approach \(-2C_2\); the worst finite case of the related
  Goldbach parity inequality is \(n=185074\), \(D=96\).
- **Not proved here:** the finite-\(D\) Goldbach parity inequality
  \(S(n,D(n))<-1\), and therefore **not** Goldbach. The general-\(n\) asymptotic formula for
  \(S(n,D)\) is stated as a conjecture with numerical evidence.

This is a research note, not a peer-reviewed paper and not a proof of Goldbach.

## The main proof in one paragraph

Write

\[
\frac{1}{\phi(n)}=\frac1n\sum_{d\mid n}\frac{\mu^2(d)}{\phi(d)}.
\]

After swapping sums, the odd sum becomes a diagonal sum over \(d\) of Möbius sums
\(M_d(x/d)\) and \(L_d(x/d)\). Two uniform bounds,

\[
|M_d(y)|\le C\frac{d}{\phi(d)},
\qquad
|E_d(y)|:=|L_d(y)+2d/\phi(d)|\le C'\frac{d^{3/2}}{\phi(d)},
\]

make the diagonal sum uniformly dominated. The key estimate for the second bound is

\[
\sum_{g\mid d}\frac{g^{1/2}}{\phi(g)}
\le
\alpha\frac{d^{3/2}}{\phi(d)},
\qquad
\alpha=\frac{1+\sqrt2}{2\sqrt2}=0.853553\ldots<1,
\]

proved by a product over prime powers. Dominated convergence then gives

\[
\lim_{x\to\infty}
\sum_{\substack{n\le x\\ n\ \mathrm{odd}}}
\mu(n)\frac{\log n}{\phi(n)}
=
-2\sum_{\substack{d\ge1\\ d\ \mathrm{odd}}}\frac{\mu(d)}{\phi(d)^2}
=
-2\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right).
\]

See [`paper/parity_constant.md`](paper/parity_constant.md) for the full proof.

## Numerical verification

`numerics/verify_limit.py` computes the partial sums and compares them with \(-2C_2\):

| \(D\) | \(B(D)\) | \(B(D)+2C_2\) |
|---:|---:|---:|
| \(10^3\) | \(-1.341132\) | \(-0.020808\) |
| \(10^4\) | \(-1.344972\) | \(-0.024648\) |
| \(10^5\) | \(-1.324307\) | \(-0.003983\) |
| \(10^6\) | \(-1.317102\) | \(0.003222\) |
| \(10^7\) | \(-1.319051\) | \(0.001272\) |

`numerics/scan_parity.py` checks the finite Goldbach parity inequality

\[
S(n,D(n))<-1,
\qquad
D(n)=\left\lfloor\sqrt{n/\sqrt{\sqrt n}}\right\rfloor,
\]

for all even \(n\le 10^7\). The minimum of \(-S\) is

\[
1.103046716\ldots
\quad\text{at}\quad
n=185074=2\cdot37\cdot41\cdot61,\quad D=96.
\]

This is numerical evidence, not a proof for all \(n\).

## Reproducing

Requirements: Python 3 with NumPy.

```bash
python3 numerics/verify_limit.py 1000000
python3 numerics/scan_parity.py 10000000
```

The first script is a direct sum; the second uses the exact inclusion–exclusion formula
over the odd prime factors of \(n\).

## Caveats

- The proof uses the prime number theorem (equivalently, the Mertens estimate
  \(\sum_{n\le x}\mu(n)=o(x)\)) for the base cases of the two uniform lemmas.
- The finite-range inequality \(S(n,D(n))<-1\) is verified numerically but not proved.
- The general-\(n\) limit formula

\[
\lim_{D\to\infty}S(n,D)
=-\frac{n}{\phi(n)}
\prod_{\substack{p\nmid n\\p>2}}\left(1-\frac{1}{(p-1)^2}\right)
\]

is stated as a conjecture; it is supported by high-precision computations but is not proved in
this note.

## Author

Alejandro Blackburn ([@AB6162](https://github.com/AB6162)).

The work was assisted by an AI coding/research agent (opencode, model `deepseek-v4.1-flash`).
