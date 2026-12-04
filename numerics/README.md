# Numerical verification

Three scripts.

## `verify_limit.py`

Directly computes

\[
B(D)=\sum_{\substack{n\le D\\ n\ \mathrm{odd}}}\mu(n)\frac{\log n}{\phi(n)}
\]

and compares it with \(-2C_2=-1.320323631619\ldots\).

```bash
python3 verify_limit.py 1000000
```

Expected (rounded):

```
target -2*C2 = -1.320323631693739
         D            B(D) odd      B(D)-target          full sum
      1000     -1.341132036385      -0.020808404691     0.102198112542
     10000     -1.344971871214      -0.024648239520    -0.029587739116
    100000     -1.324306651417      -0.003983019723    -0.010709445362
   1000000     -1.317101995442       0.003221636251     0.004269659894
```

The full sum (all \(n\)) oscillates around \(0\), while the odd sum approaches
\(-2C_2\).

## `verify_general.py`

Checks the general formula

\[
S(n,D)\longrightarrow
-\frac{n}{\phi(n)}
\prod_{p\nmid n}\left(1-\frac{1}{(p-1)^2}\right)
\]

for selected \(n\) at \(D=10^6\):

```bash
python3 verify_general.py 1000000
```

Expected:

```
       n            formula             S(n,D)     difference
       6    -2.640647442359    -2.639446426640       0.001201
      74    -1.358047256071    -1.355240181943       0.002807
     202    -1.333660324424    -1.331013812502       0.002647
  185074    -1.416476929409    -1.414910268943       0.001567
```

The differences are due to the slow convergence of the truncated sums.

## `scan_parity.py`

Checks the finite Goldbach parity inequality

\[
S(n,D(n))<-1,
\qquad
D(n)=\operatorname{isqrt}\!\left(n\ \operatorname{div}\ \operatorname{isqrt}(\operatorname{isqrt}(n))\right),
\]

for all even \(n\le N\), using the exact inclusion–exclusion formula

\[
S(n,D)=\sum_{e\mid \operatorname{rad}(n)}\mu(e)C_e(D),
\qquad
C_e(D)=\sum_{\substack{d\le D\\ e\mid d}}\mu(d)\frac{\log d}{\phi(d)}.
\]

```bash
python3 scan_parity.py 10000000
```

Expected:

```
max S = -1.103046716136 at n=185074, D=96
max correction S-B(D) = 0.357291979861 at n=52762, D=59
```

The scan is numerical evidence, not a proof for all \(n\). The integer definition of
\(D(n)\) is the one used in the Goldbach reduction; the real shorthand
\(\lfloor\sqrt{n/\sqrt{\sqrt n}}\rfloor\) gives a different value for \(n=185074\).
