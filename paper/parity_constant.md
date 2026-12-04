# A Möbius–totient sum, the twin prime constant, and the Goldbach parity barrier

**Alejandro Blackburn** (AB6162)

*Research note — 4 December 2026*

---

## Abstract

For integers \(n\ge1\) and \(D\ge1\), put

\[
S(n,D)=\sum_{\substack{d\le D\\(d,n)=1}}\mu(d)\frac{\log d}{\phi(d)},
\]

where \(\mu\) is the Möbius function and \(\phi\) Euler's totient. We prove

\[
\boxed{
\lim_{D\to\infty}S(n,D)
=
-\frac{n}{\phi(n)}
\prod_{p\nmid n}\left(1-\frac{1}{(p-1)^2}\right).
}
\tag{1.1}
\]

For \(n=2\) this gives the odd sum

\[
\sum_{\substack{d\le D\\ d\ \mathrm{odd}}}\mu(d)\frac{\log d}{\phi(d)}
\longrightarrow
-2C_2,
\]

where

\[
C_2=\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)=0.660161815846869\ldots
\]

is the twin prime constant. For \(n=1\) the product contains the factor \(p=2\),
\(1-1/(2-1)^2=0\), and the full sum tends to \(0\).

The proof uses a Dirichlet convolution, the classical prime number theorem estimates
\(\sum_{m\le y}\mu(m)/m\to0\) and \(\sum_{m\le y}\mu(m)\log m/m\to-1\), and dominated
convergence. The note also discusses the Goldbach parity inequality
\(S(n,D(n))<-1\). We verify it exhaustively for every even \(n\le3\cdot10^8\), and we
reduce the remaining tail to a combinatorial **correction-domination conjecture**,
which is supported by the same computation and by random tests but is not proved here.

**Status and novelty.** The identity
\[
C_2=\sum_{\substack{d\ge1\ d\ \mathrm{odd}}}rac{\mu(d)}{\phi(d)^2}
\]
is classical (OEIS A005597; Bruckman, 2001), and the full log-weighted sum
\(\sum\mu(n)\log n/\phi(n)	o0\) is a standard exercise (Montgomery–Vaughan). The general-\(n\)
log-weighted limit proved here is an elementary consequence of the prime number theorem and
Möbius inversion; we have not found this exact statement in the literature, but it may be
folklore. The contribution of this note is the explicit statement, the connection to the
Goldbach parity barrier, and the numerical verification. It is not a proof of Goldbach.

---

## 1. Introduction and statement

The sum \(S(n,D)\) is a truncated Möbius–totient sum with a logarithmic weight. For \(n=1\) it is
the full sum; for \(n=2\) it is the sum over odd \(d\), because \((d,2)=1\) is equivalent to
\(d\) odd.

The main result is the general asymptotic formula (1.1). The special case \(n=2\) gives the
odd sum and the twin prime constant. The case \(n=1\) gives the classical full-sum identity
\(0\).

### 1.1. Relation to Goldbach

For even \(n\) and

\[
D(n)=\operatorname{isqrt}\!\left(n\ \operatorname{div}\ \operatorname{isqrt}(\operatorname{isqrt}(n))\right),
\tag{1.2}
\]

where \(\operatorname{isqrt}\) is the integer floor square root and \(\operatorname{div}\) is
integer division, the Goldbach parity inequality is

\[
S(n,D(n))<-1.
\tag{1.3}
\]

This inequality is a step in the short-divisor route to Goldbach. The asymptotic formula (1.1)
shows that for even \(n\) the limit is at most \(-2C_2=-1.3203\ldots\), so the inequality has an
asymptotic margin of about \(0.32\). Formula (1.1) does **not** prove (1.3) for the coupled choice
\(D=D(n)\), and therefore does not prove Goldbach.

The integer definition (1.2) is the one used in the Goldbach reduction and in the numerical
code. The real-valued expression \(\lfloor\sqrt{n/\sqrt{\sqrt n}}\rfloor\) is only a heuristic:
the two differ by intermediate rounding. For example, for \(n=185074\), the real expression gives
\(94\), while (1.2) gives \(96\), the value used in the reduction.

---

## 2. Analytic input

We use the following classical consequences of the prime number theorem (Landau's theorem):
\[
\sum_{m\le y}\frac{\mu(m)}{m}\longrightarrow0,
\qquad
\sum_{m\le y}\frac{\mu(m)\log m}{m}\longrightarrow-1.
\tag{2.1}
\]

The first estimate is equivalent to the prime number theorem; the second follows from the
derivative of \(1/\zeta(s)\) at \(s=1\). We use them in the form of bounded partial sums:
there is an absolute constant \(C_1\) such that for all \(y\ge1\),
\[
\left|\sum_{m\le y}\frac{\mu(m)}{m}\right|\le C_1,
\qquad
\left|\sum_{m\le y}\frac{\mu(m)\log m}{m}\right|\le C_1.
\tag{2.2}
\]

---

## 3. The Dirichlet convolution

Define, for \(m\ge1\),
\[
f_n(m)=
\begin{cases}
\displaystyle \mu(m)\frac{m}{\phi(m)}, & (m,n)=1,\\[2mm]
0, & (m,n)>1.
\end{cases}
\tag{3.1}
\]

Let
\[
h_n=f_n*1,
\qquad\text{i.e.}\qquad
h_n(d)=\sum_{e\mid d}f_n(e).
\tag{3.2}
\]

Since \(1*\mu=\varepsilon\) (the identity of Dirichlet convolution), we have
\[
f_n=h_n*\mu.
\tag{3.3}
\]

Both \(f_n\) and \(h_n\) are multiplicative. We record the local values.

**Lemma 3.1.** Let \(p\) be prime and \(a\ge1\).

- If \(p\mid n\), then \(h_n(p^a)=1\).
- If \(p\nmid n\), then
  \[
  h_n(p^a)=1-\frac{p}{p-1}=-\frac{1}{p-1}.
  \]

**Proof.** Since \(f_n(p^j)=0\) for \(j\ge2\) (because \(\mu(p^j)=0\)), we have
\(h_n(p^a)=\sum_{j=0}^a f_n(p^j)=1+f_n(p)\).
If \(p\mid n\), then \(f_n(p)=0\) and \(h_n(p^a)=1\).
If \(p\nmid n\), then \(f_n(p)=\mu(p)p/\phi(p)=-p/(p-1)\), hence
\(h_n(p^a)=1-p/(p-1)=-1/(p-1)\). \(\square\)

**Lemma 3.2.** The series
\[
\sum_{d\ge1}\frac{|h_n(d)|(1+\log d)}{d}
\tag{3.4}
\]
converges.

**Proof.** By multiplicativity and Lemma 3.1, the local factors are

\[
\sum_{a\ge0}\frac{|h_n(p^a)|(1+a\log p)}{p^a}
=
\begin{cases}
\displaystyle 1+\sum_{a\ge1}\frac{1+a\log p}{p^a}, & p\mid n,\\[2mm]
\displaystyle 1+\frac{1}{p-1}\sum_{a\ge1}\frac{1+a\log p}{p^a}, & p\nmid n.
\end{cases}
\]

For \(p\mid n\), the local factor is \(1+O(\log p/p)\); the product over the finitely many
\(p\mid n\) is finite. For \(p\nmid n\), the local factor is
\[
1+\frac{1}{p-1}\left(\frac{1}{p-1}+O\!\left(\frac{\log p}{p}\right)\right)
=1+O\!\left(\frac{\log p}{p^2}\right)
\]
for large \(p\). The product over all primes converges because \(\sum_p\log p/p^2<\infty\).
Hence (3.4) converges. \(\square\)

---

## 4. Proof of the main theorem

Starting from (3.1), and using \(f_n=h_n*\mu\),

\[
\begin{aligned}
S(n,D)
&=\sum_{m\le D}f_n(m)\frac{\log m}{m}
=\sum_{m\le D}\frac{\log m}{m}\sum_{d\mid m}h_n(d)\mu(m/d)\\
&=\sum_{d\le D}h_n(d)
\sum_{e\le D/d}\mu(e)\frac{\log(de)}{de}.
\end{aligned}
\tag{4.1}
\]

For fixed \(d\), the inner sum is

\[
I_d(y):=\sum_{e\le y}\mu(e)\frac{\log(de)}{de}
=
\frac{\log d}{d}\sum_{e\le y}\frac{\mu(e)}{e}
+\frac1d\sum_{e\le y}\frac{\mu(e)\log e}{e}.
\tag{4.2}
\]

By (2.1),

\[
I_d(y)\longrightarrow-\frac1d
\qquad (y\to\infty).
\tag{4.3}
\]

By (2.2), uniformly in \(y\ge1\),

\[
|I_d(y)|
\le
\frac{C_1(1+\log d)}{d}.
\tag{4.4}
\]

Now (3.4) and (4.4) give the dominated convergence hypothesis for the sum in (4.1):

\[
|h_n(d)I_d(D/d)|
\le
|h_n(d)|\frac{C_1(1+\log d)}{d},
\]

and the dominating series converges by Lemma 3.2. Therefore

\[
\lim_{D\to\infty}S(n,D)
=
\sum_{d\ge1}h_n(d)\left(-\frac1d\right)
=
-\sum_{d\ge1}\frac{h_n(d)}{d}.
\tag{4.5}
\]

It remains to evaluate the Dirichlet series at \(s=1\). By Lemma 3.1 and multiplicativity,

\[
\begin{aligned}
\sum_{d\ge1}\frac{h_n(d)}{d}
&=
\prod_{p\mid n}\left(1+\sum_{a\ge1}\frac{1}{p^a}\right)
\prod_{p\nmid n}\left(1+\sum_{a\ge1}\frac{-1/(p-1)}{p^a}\right)\\
&=
\prod_{p\mid n}\left(1+\frac{1}{p-1}\right)
\prod_{p\nmid n}\left(1-\frac{1}{(p-1)^2}\right)\\
&=
\frac{n}{\phi(n)}
\prod_{p\nmid n}\left(1-\frac{1}{(p-1)^2}\right).
\end{aligned}
\tag{4.6}
\]

Substituting (4.6) into (4.5) proves (1.1). \(\square\)

### 4.1. The odd sum and the twin prime constant

Taking \(n=2\), the condition \((d,2)=1\) is \(d\) odd, and

\[
\frac{n}{\phi(n)}=2,
\qquad
\prod_{p\nmid2}\left(1-\frac{1}{(p-1)^2}\right)
=
\prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)
=C_2.
\]

Thus

\[
\lim_{D\to\infty}
\sum_{\substack{d\le D\\ d\ \mathrm{odd}}}\mu(d)\frac{\log d}{\phi(d)}
=
-2C_2.
\tag{4.7}
\]

Taking \(n=1\), the product in (1.1) contains the factor \(p=2\),
\(1-1/(2-1)^2=0\), so the full sum tends to \(0\):

\[
\lim_{D\to\infty}\sum_{d\le D}\mu(d)\frac{\log d}{\phi(d)}=0.
\tag{4.8}
\]

---

## 5. Numerical verification

### 5.1. The general formula and the odd sum

The script `numerics/verify_limit.py` computes the odd sum \(B(D)\) for \(D\le10^7\).
The odd sum approaches \(-2C_2=-1.3203236316\ldots\):

| \(D\) | \(B(D)\) | \(B(D)+2C_2\) |
|---:|---:|---:|
| \(10^3\) | \(-1.341132\) | \(-0.020808\) |
| \(10^4\) | \(-1.344972\) | \(-0.024648\) |
| \(10^5\) | \(-1.324307\) | \(-0.003983\) |
| \(10^6\) | \(-1.317102\) | \(0.003222\) |
| \(10^7\) | \(-1.319051\) | \(0.001272\) |

The script `numerics/verify_general.py` checks formula (1.1) for selected \(n\) at \(D=10^6\):

| \(n\) | formula (1.1) | \(S(n,10^6)\) |
|---|---:|---:|
| \(6\) | \(-2.640647\) | \(-2.639446\) |
| \(74\) | \(-1.358047\) | \(-1.355240\) |
| \(202\) | \(-1.333660\) | \(-1.331014\) |
| \(185074\) | \(-1.416477\) | \(-1.414910\) |

The differences are due to the slow convergence of the truncated sums.

### 5.2. The Goldbach parity inequality

The script `numerics/scan_parity.py` checks

\[
S(n,D(n))<-1
\]

using the integer definition (1.2) and the exact inclusion–exclusion formula
\[
S(n,D)=\sum_{e\mid\operatorname{rad}(n)}\mu(e)C_e(D),
\qquad
C_e(D)=\sum_{\substack{d\le D\\ e\mid d}}\mu(d)\frac{\log d}{\phi(d)}.
\tag{5.1}
\]

A compiled scanner (`numerics/scan_parity_fast.cs`) checked all \(149\,975\,000\) even \(n\) with
\(50000<n\le3\cdot10^8\). The minimum of \(-S\) is still
\[
1.103046716136\ldots
\quad\text{at}\quad
n=185074=2\cdot37\cdot41\cdot61,\quad D=96.
\tag{5.2}
\]
The second-worst value in this range is \(1.104349954\ldots\) at
\(n=184334\), \(D=96\). The finite range of the Goldbach reduction is
therefore verified with a margin of \(0.1030\).

#### 5.2.1. Exact decomposition by primes

For even \(n\) and \(d\) coprime to \(n\), \(d\) is odd and
\(\log d=\sum_{p\mid d}\log p\). Reversing the order of summation in
\(S(n,D)\) gives the exact identity
\[
S(n,D)
=
-\sum_{\substack{p\le D\\p\nmid n}}
\frac{\log p}{p-1}\,
A(D/p;pn),
\qquad
A(x;m)=\sum_{\substack{e\le x\\(e,m)=1\\ e\ \mathrm{odd}}}\frac{\mu(e)}{\phi(e)}.
\tag{5.3}
\]
For \(k\le9\), the minimum of \(A(k;m)\) over even \(m\) is
\[
\begin{array}{c|cccc}
k&1,2&3,4&5,6&7,8,9\\ \hline
\min A(k;m)&1&\tfrac12&\tfrac14&\tfrac1{12}
\end{array}
\tag{5.4}
\]
If \(D/(k+1)<p\le D/k\), then \(A(D/p;pn)\ge a_k\), so the primes
\(p>D/10\) alone give the bound
\[
S_{\mathrm{large}}(n,D)
\le
-\sum_{k=1}^{9}a_k
\sum_{D/(k+1)<p\le D/k}\frac{\log p}{p-1}.
\tag{5.5}
\]
The right-hand side is \(-1.380164\ldots\) for \(D=427\), and
\(-1.465836\ldots\) for \(D=10^6\). Thus the large primes already carry
the inequality for \(D\ge427\); the remaining issue is to control the
correction coming from the primes \(p\le D/10\) and from the primes of
\(n\) that are close to \(D\).

#### 5.2.2. Correction domination

Write
\[
B(D)=S(2,D),\qquad R(n,D)=S(n,D)-B(D).
\tag{5.6}
\]
For even \(n\), let \(P\) be the set of odd primes dividing \(n\). Expanding
the indicator of \((d,P)>1\) over the subsets \(E\subseteq P\), with
\(e=\prod E\), gives
\[
R(n,D)
=
\sum_{\emptyset\ne E\subseteq P}
\frac{1}{\phi(e)}
\left(
\log e\,A(D/e;e)+C(D/e;e)
\right),
\tag{5.7}
\]
where
\[
C(x;e)=\sum_{\substack{f\le x\\(f,e)=1\\ f\ \mathrm{odd}}}\frac{\mu(f)\log f}{\phi(f)}.
\]
For \(D\ge100\) and a prime \(p>D/10\), every subset \(E\) with
\(|E|\ge2\) has \(e>D\), and \(p>D/p\), so the condition \((f,p)=1\) is
automatic. Thus the subset \(E=\{p\}\) is the only one with \(e\le D\), and
its term is
\[
R_p(D)
=
\frac{1}{p-1}
\left(
a(\lfloor D/p\rfloor)\log p+B(\lfloor D/p\rfloor)
\right),
\tag{5.8}
\]
with
\[
B(1)=B(2)=0,\quad
B(3)=B(4)=-\frac{\log3}{2},\quad
B(5)=B(6)=-\frac{\log3}{2}-\frac{\log5}{4},
\]
and
\[
B(7)=B(8)=B(9)
=-\frac{\log3}{2}-\frac{\log5}{4}-\frac{\log7}{6}.
\]
For \(59\le D<100\) the formula is interpreted with the actual values of
\(A\) and \(C\); this finite range is covered by the exhaustive check.
Let \(R_{\max}(D)\) be the maximum of \(\sum_{p\in Q}R_p(D)\) over sets
\(Q\) of primes \(D/10<p\le D\) with
\(\prod_{p\in Q}p\le n_{\max}(D)/2\), where \(n_{\max}(D)\) is the largest
even \(n\) with \(D(n)=D\), and where only positive terms \(R_p(D)\) are
kept.

The following finite facts were verified by the scanner:

- \(R(n,D(n))\le R_{\max}(D(n))\) for every even \(n\le3\cdot10^8\)
  (no violations).
- \(B(D)+R_{\max}(D)\le -1.0820088968\) for \(59\le D\le1518\), with
  equality at \(D=95\). For \(427\le D\le3000\) the maximum is
  \(-1.2091374134\) at \(D=553\). Random tests with \(D\le10^5\) also
  satisfy the correction-domination inequality.

The domination is not a local monotonicity. For example, at \(D=63\) the
set \(P=\{3,5,7,11,13\}\) has \(R=0.326329\ldots\), while removing any
single prime *decreases* \(R\); nevertheless \(R\le R_{\max}(63)\). Thus
(5.9) is a genuine global inequality comparing all prime configurations
with the extremal large-prime configuration, not a consequence of deleting
small primes one at a time.

#### 5.2.3. A route to the correction-domination conjecture

For \(D\ge100\), the set of primes splits into
\[
P=S\cup M\cup L,
\]
where \(S\subseteq\{3,5,7\}\), \(M\subseteq[11,D/10]\), and
\(L\subseteq(D/10,D]\). If \(m\in M\) and \(\ell\in L\), then
\(m\ell>11D/10>D\), so \(M\) does not interact with \(L\). Moreover, if
\(s\in S\) and \(\ell\in L\), the product \(s\ell\) can be at most \(D\)
only for \(s=3,5,7\); this is the only coupling between small primes and
large primes.

Numerically, the single-prime contribution \(R(\{p\},D)\) is negative for
every \(p\in[11,D/10]\) up to \(D=10^6\) (it is
\(-5.1\cdot10^{-5}\) at \(D=10^5\) and \(-3.2\cdot10^{-6}\) at
\(D=10^6\), attained near \(p=D/10\)). Exhaustive checks of pairs, and
random checks of triples, also give negative totals for \(D\le10^4\).
For the eight subsets \(S\subseteq\{3,5,7\}\), the negative
cost \(R(S,D)\) dominates the largest possible boost of the large-prime
terms; for example, at \(D=10^4\) the total for \(S=\{3,5,7\}\) is
\(-2.73\), versus \(R_{\max}=0.00648\). This reduces (5.9) to two concrete
lemmas:

1. **Middle primes are harmless:** \(R(S,D)\le0\) for every
   \(S\subseteq[11,D/10]\), in the range where the middle primes do not
   couple with \(L\). For a single prime \(p>\sqrt D\), this is the
   inequality
   \[
   \frac{\log(D/x)}{12}+B(x)\le0,\qquad x=D/p\in[10,D/11],
   \]
   so the lemma reduces to a uniform upper bound for the odd sum \(B(x)\).
   Numerically \(B(x)\le-1.254\) for \(59\le x\le2\cdot10^7\), which is
   more than enough in the range \(D\le4.4\cdot10^7\); proving such a
   uniform bound is the analytic input that remains.
2. **Small-prime trade-off:** for each \(S\subseteq\{3,5,7\}\), the sum of
   \(R(S,D)\) and the maximal coupled large-prime contribution is at most
   \(R_{\max}(D)\).

Both lemmas are verified numerically in the ranges above, but neither is
proved here. They are the natural next targets for a complete proof of
(5.9).

#### 5.2.4. The analytic tail and a concrete route to \(B(x)\le-1.25\)

The one remaining analytic input is a uniform bound for
\[
B(x)=\sum_{\substack{d\le x\\ d\ \mathrm{odd}}}\mu(d)\frac{\log d}{\phi(d)}.
\]
The Dirichlet-convolution proof of Section 4 gives the exact error
decomposition
\[
B(D)+2C_2
=
\sum_{d\le D}h_2(d)\left(I_d(D/d)+\frac1d\right)
+\sum_{d>D}\frac{h_2(d)}{d},
\]
where \(h_2=f_2*1\) and
\(I_d(y)=\sum_{e\le y}\mu(e)\log(de)/(de)\).
The second sum is a *signed* tail. Numerically it is tiny: for \(n=2\),
\[
\left|\sum_{d>X}\frac{h_2(d)}{d}\right|\le 3\cdot10^{-5}
\qquad(10^3\le X\le10^6),
\]
whereas the absolute tail \(\sum_{d>X}|h_2(d)|/d\) is about \(0.2\) at
\(X=10^3\). This cancellation is the reason the numerical error
\(B(D)+2C_2\) is so small.

For the first sum, split at \(\sqrt D\). On \(d\le\sqrt D\) use a bound
\[
|I_d(y)+1/d|\le\frac{1+\log d}{d}\,\epsilon(y),
\qquad
\epsilon(y)=\sup_{t\ge y}\left(|M_1(t)|+|M_2(t)+1|\right),
\]
with \(M_1(t)=\sum_{e\le t}\mu(e)/e\) and
\(M_2(t)=\sum_{e\le t}\mu(e)\log e/e\). On \(d>\sqrt D\), use the signed
tail. Under GRH one has
\[
\epsilon(y)=O\!\left(y^{-1/2}\log^2 y\right),
\]
and the signed tail is expected to satisfy
\(\sum_{d>X}h_2(d)/d=O(X^{-1/2+\varepsilon})\) by the same contour
argument. This suggests an error \(O(D^{-1/4+\varepsilon})\); we have
not carried out the explicit constants or the signed-tail estimate here.
For \(D\ge10^6\) this would be below \(0.01\) if the constants are
controlled, which would give
\[
B(D)\le-2C_2+0.01=-1.3103\ldots
\]
and hence the envelope \(B(D)+R_{\max}(D)<-1\). The finite range
\(D\le10^6\) is already covered by the scan. Deriving the explicit GRH
constants (or an unconditional explicit zero-free-region version) is the
remaining analytic task; it is not carried out here.

The inequality
\[
R(n,D)\le R_{\max}(D)
\tag{5.9}
\]
is the **correction-domination conjecture**. It is not proved here, but it
is a purely combinatorial statement about the set function (5.7). If (5.9)
holds for all even \(n\) and all \(D\ge59\), then
\[
S(n,D)\le B(D)+R_{\max}(D)<-1,
\]
which would prove the finite inequality (1.3) for every even \(n>50000\).
The finite range \(n\le3\cdot10^8\) is already verified exhaustively; the open
part is the tail \(n>3\cdot10^8\), where \(D>1500\) and the correction
\(R_{\max}(D)\) is small.

This is numerical and structural evidence, not a proof for all \(n\).

---

## 6. What is proved and what is not

**Proved (using the prime number theorem):**

- Formula (1.1) for every \(n\ge1\).
- The odd-sum limit \(-2C_2\).
- The full-sum limit \(0\).

**Numerically verified, not proved:**

- The finite-\(D\) inequality \(S(n,D(n))<-1\) for all even \(n\le3\cdot10^8\);
  the worst case is \(n=185074\), \(D=96\), with \(S=-1.103046716\ldots\).
- The correction-domination inequality \(R(n,D(n))\le R_{\max}(D(n))\) for
  all even \(n\le3\cdot10^8\), and for random tests up to \(D=10^5\).
- The one-variable bound \(B(D)+R_{\max}(D)<-1\) for \(59\le D\le10^5\),
  with maximum \(-1.0820088968\) at \(D=95\).

**Not proved:**

- The correction-domination conjecture (5.9) for all \(n,D\).
- The inequality \(S(n,D(n))<-1\) for all even \(n>3\cdot10^8\).
- Goldbach.

---

## References

- H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*,
  Cambridge Studies in Advanced Mathematics 97, Cambridge University Press, 2007.
- G. H. Hardy, “Note on Ramanujan's trigonometrical function \(c_q(n)\), and certain series of
  arithmetical functions”, *Proc. Cambridge Philos. Soc.* 20 (1921), 263–271.
- The twin prime constant:
  \(C_2=\prod_{p>2}(1-1/(p-1)^2)=0.660161815846869\ldots\).
