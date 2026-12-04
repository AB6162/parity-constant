# Numerical verification

Two scripts:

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

## `scan_parity.py`

Checks the finite Goldbach parity inequality

\[
S(n,D(n))<-1,
\qquad
D(n)=\left\lfloor\sqrt{n/\sqrt{\sqrt n}}\right\rfloor,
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

The scan is numerical evidence, not a proof for all \(n\). The worst case
\(n=185074=2\cdot37\cdot41\cdot61\) has \(S=-1.1030\ldots\), a margin of
\(0.1030\) below \(-1\).
