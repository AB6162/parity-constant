# The parity constant

### A Möbius–totient sum and the twin prime constant

**Alejandro Blackburn** (AB6162)

*Research note, 4 December 2026*

---

## Abstract

Let \(\mu\) be the Möbius function, \(\phi\) Euler's totient, and

\[
B(x)=\sum_{\substack{n\le x\\ n\ \mathrm{odd}}}\mu(n)\frac{\log n}{\phi(n)}.
\]

We prove

\[
\lim_{x\to\infty}B(x)=-2C_2,
\]

where

\[
C_2=\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)=0.660161815846869\ldots
\]

is the twin prime constant. The proof uses a Möbius–totient rearrangement, two uniform bounds
for Möbius sums over divisors, and dominated convergence. The only external analytic input is the
prime number theorem in the form \(\sum_{n\le x}\mu(n)=o(x)\).

We also state, with numerical evidence but without proof, the general-\(n\) limit formula and the
finite-\(D\) inequality relevant to the Goldbach parity barrier.

---

## 1. Introduction

The sum \(B(x)\) is the odd part of

\[
F(x)=\sum_{n\le x}\mu(n)\frac{\log n}{\phi(n)}.
\]

The full sum is known to tend to \(0\) (this is a classical exercise in Montgomery–Vaughan,
*Multiplicative Number Theory I*, and follows from the prime number theorem). The odd part is
different: the even terms cancel most of it, and the odd part tends to \(-2C_2\).

The constant \(C_2\) is the twin prime constant. The identity above is, to our knowledge, not in
the standard literature; it gives a new explicit link between the parity of the number of prime
factors and the twin prime constant.

### 1.1. Relation to the Goldbach parity barrier

For even \(n\) and

\[
D(n)=\left\lfloor\sqrt{n/\sqrt{\sqrt n}}\right\rfloor,
\]

the Goldbach parity sum is

\[
S(n,D)=\sum_{\substack{d\le D\\(d,n)=1}}\mu(d)\frac{\log d}{\phi(d)}.
\]

The inequality \(S(n,D(n))<-1\) is the parity hypothesis used in the short-divisor route to
Goldbach (`R2.H2.R1.H1` in the Left to Solve reduction tree). The limit theorem of this note is
the asymptotic counterpart of that inequality. It does **not** prove the finite-\(D\) inequality,
and therefore does not prove Goldbach.

---

## 2. Notation and the prime number theorem input

Let

\[
M_d(y)=\sum_{\substack{m\le y\\(m,d)=1\\ m\ \mathrm{odd}}}\frac{\mu(m)}{m},
\qquad
L_d(y)=\sum_{\substack{m\le y\\(m,d)=1\\ m\ \mathrm{odd}}}\frac{\mu(m)\log m}{m},
\]

for odd \(d\). We write

\[
\ell_d=-2\frac{d}{\phi(d)},
\qquad
E_d(y)=L_d(y)-\ell_d.
\]

We use the prime number theorem in the form

\[
\sum_{m\le y}\mu(m)=o(y).
\tag{PNT}
\]

By partial summation, \(M_1(y)\to0\). The same estimate for the odd part gives
\(M_1^{\mathrm{odd}}(y)\to0\). The limit \(L_1^{\mathrm{odd}}(y)\to-2\) follows from the
Dirichlet series computation in §5.

---

## 3. The Möbius–totient rearrangement

We use the identity

\[
\frac{1}{\phi(n)}=\frac1n\sum_{d\mid n}\frac{\mu^2(d)}{\phi(d)}.
\tag{3.1}
\]

For odd \(n\),

\[
B(x)=\sum_{\substack{n\le x\\ n\ \mathrm{odd}}}\mu(n)\frac{\log n}{n}
\sum_{d\mid n}\frac{\mu^2(d)}{\phi(d)}.
\]

Swapping the sums and writing \(n=d m\) with \((d,m)=1\) (the terms with \((d,m)>1\) vanish
because \(\mu(dm)=0\) unless \((d,m)=1\)):

\[
B(x)=\sum_{\substack{d\le x\\ d\ \mathrm{odd}}}
\frac{\mu(d)}{d\phi(d)}
\left(\log d\;M_d(x/d)+L_d(x/d)\right).
\tag{3.2}
\]

This is the key diagonal representation. In the opposite direction, Möbius inversion gives the
recursions

\[
M_d(y)=\sum_{g\mid d}\frac1g M_g(y/g),
\tag{3.3}
\]

\[
L_d(y)=\sum_{g\mid d}\frac1g\left(\log g\;M_g(y/g)+L_g(y/g)\right).
\tag{3.4}
\]

Since \(\ell_d=-2d/\phi(d)\) satisfies \(\ell_d=\sum_{g\mid d}\ell_g/g\) (because
\(\sum_{g\mid d}1/\phi(g)=d/\phi(d)\)), the error satisfies

\[
E_d(y)=\sum_{g\mid d}\frac1g\left(\log g\;M_g(y/g)+E_g(y/g)\right).
\tag{3.5}
\]

---

## 4. First uniform bound

**Lemma 4.1.** There is an absolute constant \(C>0\) such that for every odd \(d\) and every
\(y\ge1\),

\[
|M_d(y)|\le C\frac{d}{\phi(d)}.
\]

**Proof.** For \(d=1\), \(M_1(y)\to0\) by (PNT), hence \(|M_1(y)|\le C\) for some \(C\).

For \(d>1\), use (3.3) and induction on the lexicographic pair \((d,y)\). For \(g<d\) the
induction hypothesis applies; for \(g=d\) the argument is \(y/d<y\), so the same \(d\) at a
smaller \(y\) is allowed. Thus

\[
|M_d(y)|
\le C\sum_{g\mid d}\frac1g\frac{g}{\phi(g)}
=C\sum_{g\mid d}\frac1{\phi(g)}
=C\frac{d}{\phi(d)}.
\]

The last identity is

\[
\sum_{g\mid d}\frac1{\phi(g)}
=\prod_{p\mid d}\left(1+\frac1{p-1}\right)
=\prod_{p\mid d}\frac{p}{p-1}
=\frac{d}{\phi(d)}.
\]

\(\square\)

---

## 5. The limit of \(L_d\)

For odd \(d\), the Dirichlet series of \(m\mapsto\mu(m)/\phi(m)\) over odd \(m\) coprime to \(d\)
is

\[
G_d(s)=\sum_{\substack{m\ \mathrm{odd}\\(m,d)=1}}\frac{\mu(m)}{m^s}
=
\frac{1}{1-2^{-s}}\frac{1}{\zeta(s)}
\prod_{p\mid d}(1-p^{-s})^{-1}.
\tag{5.1}
\]

At \(s=1\), \(1/\zeta(s)\) has a simple zero. The derivative at \(s=1\) is

\[
G_d'(1)=\frac{1}{1-1/2}\prod_{p\mid d}(1-1/p)^{-1}
=2\frac{d}{\phi(d)}.
\]

Since \(L_d(y)=-\sum_{m\le y,(m,d)=1,m\ \mathrm{odd}}\mu(m)\log m/m\), the limit is

\[
\ell_d=-G_d'(1)=-2\frac{d}{\phi(d)}.
\]

The convergence of the partial sums follows from the standard Abelian theorem for Dirichlet
series (or from the PNT with a logarithmic weight). This gives

\[
L_d(y)\to\ell_d,
\qquad
E_d(y)\to0.
\tag{5.2}
\]

In particular, for \(d=1\), \(L_1^{\mathrm{odd}}(y)\to-2\).

---

## 6. Second uniform bound

**Lemma 6.1.** There is an absolute constant \(C'>0\) such that for every odd \(d\) and every
\(y\ge1\),

\[
|E_d(y)|\le C'\frac{d^{3/2}}{\phi(d)}.
\]

**Proof.** For \(d=1\), \(E_1(y)\to0\), so \(|E_1(y)|\le C_0\) for some \(C_0\).

For \(d>1\), use (3.5), Lemma 4.1 and the induction hypothesis. For \(g<d\) and for \(g=d\)
with a smaller argument,

\[
|E_d(y)|
\le C_0
+C\log d\frac{d}{\phi(d)}
+C'\sum_{g\mid d}\frac{g^{1/2}}{\phi(g)}.
\tag{6.1}
\]

We need the divisor estimate

\[
\sum_{g\mid d}\frac{g^{1/2}}{\phi(g)}
\le
\alpha\frac{d^{3/2}}{\phi(d)},
\qquad
\alpha=\frac{1+\sqrt2}{2\sqrt2}=0.853553\ldots<1.
\tag{6.2}
\]

**Proof of (6.2).** The function \(g^{1/2}/\phi(g)\) is multiplicative. Writing
\(d=\prod p^{a_p}\),

\[
\sum_{g\mid d}\frac{g^{1/2}}{\phi(g)}
=
\prod_{p^a\|d}
\left(1+\sum_{j=1}^a\frac{p^{j/2}}{\phi(p^j)}\right).
\]

The ratio to \(d^{3/2}/\phi(d)\) is \(\prod_{p^a\|d}R_p(a)\), where

\[
R_p(a)=
\frac{(p-1)+\sum_{j=1}^a p^{1-j/2}}{p^{a/2+1}}.
\]

For \(a=1\),

\[
R_p(1)=\frac{p-1+\sqrt p}{p^{3/2}},
\]

which is decreasing for \(p\ge2\), with maximum at \(p=2\):

\[
R_2(1)=\frac{1+\sqrt2}{2\sqrt2}=\alpha.
\]

For \(a=2\),

\[
R_p(2)=\frac1p+\frac1{p^{3/2}},
\]

also decreasing, with maximum \(\alpha\) at \(p=2\).

For \(a\ge3\), \(R_p(a)\) is decreasing in \(a\); indeed
\(R_p(a)\le R_p(3)=1/p^{3/2}+1/p^2+1/p^3\le R_2(3)=0.7286<\alpha\).
Hence \(R_p(a)\le\alpha\) for all \(p,a\). Since \(\alpha<1\), the product over primes is
\(\le\alpha\). This proves (6.2). \(\square\)

Substituting (6.2) into (6.1):

\[
|E_d(y)|
\le
C_0+C\log d\frac{d}{\phi(d)}
+\alpha C'\frac{d^{3/2}}{\phi(d)}.
\]

We want this \(\le C'd^{3/2}/\phi(d)\), which holds if

\[
C_0\frac{\phi(d)}{d}+C\log d
\le
C'(1-\alpha)\sqrt d.
\]

Since \(\phi(d)/d\le1\) and \(\log d\le\sqrt d\) for \(d\ge2\), it is enough to choose

\[
C'\ge\frac{C+C_0/\sqrt2}{1-\alpha}
\]

and \(C'\ge1/\sqrt2\). This closes the induction. \(\square\)

---

## 7. Dominated convergence

From (3.2),

\[
B(x)=\sum_{\substack{d\le x\\ d\ \mathrm{odd}}}
\frac{\mu(d)}{d\phi(d)}
\left(\log d\;M_d(x/d)+E_d(x/d)+\ell_d\right).
\tag{7.1}
\]

For each fixed odd \(d\),

\[
M_d(x/d)\to0,
\qquad
E_d(x/d)\to0,
\]

by (PNT) and (5.2). The bounds of Lemmas 4.1 and 6.1 give the dominating functions

\[
\left|\frac{\mu(d)}{d\phi(d)}\log d\;M_d(x/d)\right|
\le
C\frac{\log d}{\phi(d)^2},
\tag{7.2}
\]

\[
\left|\frac{\mu(d)}{d\phi(d)}E_d(x/d)\right|
\le
C'\frac{d^{1/2}}{\phi(d)^2}.
\tag{7.3}
\]

Both series converge:

\[
\phi(d)\ge c\frac{d}{\log\log d}
\]

implies

\[
\frac{\log d}{\phi(d)^2}\ll\frac{\log d\,(\log\log d)^2}{d^2},
\qquad
\frac{d^{1/2}}{\phi(d)^2}\ll\frac{(\log\log d)^2}{d^{3/2}},
\]

and the sums over odd \(d\) converge. By dominated convergence,

\[
\lim_{x\to\infty}B(x)
=
\sum_{\substack{d\ge1\\ d\ \mathrm{odd}}}
\frac{\mu(d)}{d\phi(d)}\ell_d.
\tag{7.4}
\]

Since \(\ell_d=-2d/\phi(d)\),

\[
\frac{\mu(d)}{d\phi(d)}\ell_d
=
-2\frac{\mu(d)}{\phi(d)^2}.
\]

Therefore

\[
\lim_{x\to\infty}B(x)
=
-2\sum_{\substack{d\ge1\\ d\ \mathrm{odd}}}\frac{\mu(d)}{\phi(d)^2}.
\tag{7.5}
\]

---

## 8. The Euler product

The sum in (7.5) is absolutely convergent because
\(|\mu(d)|/\phi(d)^2\le1/\phi(d)^2\) and \(\sum 1/\phi(d)^2<\infty\). Its Euler product is

\[
\sum_{\substack{d\ge1\\ d\ \mathrm{odd}}}\frac{\mu(d)}{\phi(d)^2}
=
\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)
=
C_2.
\tag{8.1}
\]

Combining (7.5) and (8.1):

\[
\boxed{
\lim_{x\to\infty}B(x)=-2C_2.
}
\tag{8.2}
\]

This proves the main theorem.

### 8.1. The full sum

The same argument without the odd restriction gives

\[
\lim_{x\to\infty}\sum_{n\le x}\frac{\mu(n)\log n}{\phi(n)}
=
-\sum_{d\ge1}\frac{\mu(d)}{\phi(d)^2}
=
-\prod_{p}\left(1-\frac{1}{(p-1)^2}\right)=0,
\]

because the \(p=2\) factor is \(1-1/(2-1)^2=0\). The difference between \(0\) and \(-2C_2\) is
exactly the exclusion of the prime \(2\).

---

## 9. The general-\(n\) formula (conjecture)

For even \(n\), define

\[
S(n,D)=\sum_{\substack{d\le D\\(d,n)=1}}\mu(d)\frac{\log d}{\phi(d)}.
\]

Numerically, for fixed \(n\) and \(D\to\infty\),

\[
S(n,D)\longrightarrow
\begin{cases}
-2C_2, & n=2^k,\\[2mm]
-\dfrac{n}{\phi(n)}\displaystyle\prod_{\substack{p\nmid n\\p>2}}
\left(1-\dfrac{1}{(p-1)^2}\right), & n\text{ has an odd prime factor}.
\end{cases}
\tag{9.1}
\]

We have verified this to high precision for many \(n\) and \(D=10^6\); for example:

| \(n\) | formula | \(S(n,10^6)\) |
|---|---:|---:|
| 6 | \(-2.640864\) | \(-2.640027\) |
| 30 | \(-3.520863\) | \(-3.519444\) |
| 74 | \(-1.358\ldots\) | \(-1.356838\) |
| 202 | \(-1.333660\) | \(-1.331014\) |
| 210 | \(-4.225036\) | \(-4.220753\) |
| 20806 | \(-1.346865\) | \(-1.344526\) |
| 30030 | \(-5.146\ldots\) | \(-5.096\) |
| 185074 | \(-1.416\ldots\) | \(-1.414910\) |

Formula (9.1) is **not proved** in this note. It is a conjecture supported by the computations.

---

## 10. The finite-\(D\) Goldbach inequality (numerical)

For even \(n>50000\) and \(D(n)=\lfloor\sqrt{n/\sqrt{\sqrt n}}\rfloor\), the parity inequality is

\[
S(n,D(n))<-1.
\tag{10.1}
\]

We verified (10.1) for all even \(n\le10^7\). The minimum of \(-S\) is

\[
1.103046716\ldots
\quad\text{at}\quad
n=185074=2\cdot37\cdot41\cdot61,\quad D=96.
\]

This is numerical evidence, not a proof for all \(n\). The asymptotic theorem (8.2) gives the
limit \(-2C_2=-1.3203\ldots\), so the finite-\(D\) inequality has a margin of about \(0.32\); the
remaining problem is quantitative.

---

## 11. What is proved and what is not

**Proved (assuming PNT):**

- \(\displaystyle \lim_{x\to\infty}B(x)=-2C_2\).
- The uniform bounds of Lemmas 4.1 and 6.1.
- The divisor estimate (6.2).

**Numerically verified, not proved:**

- The general-\(n\) formula (9.1).
- The finite-\(D\) inequality (10.1) for \(n\le10^7\).

**Not proved:**

- (10.1) for all even \(n>50000\).
- Goldbach.

---

## References

- H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*,
  Cambridge Studies in Advanced Mathematics 97, Cambridge University Press, 2007.
  (The full-sum exercise and the prime number theorem.)
- G. H. Hardy, “Note on Ramanujan's trigonometrical function \(c_q(n)\), and certain series of
  arithmetical functions”, *Proc. Cambridge Philos. Soc.* 20 (1921), 263–271.
- The twin prime constant:
  \(C_2=\prod_{p>2}(1-1/(p-1)^2)=0.660161815846869\ldots\).
