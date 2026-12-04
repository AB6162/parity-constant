#!/usr/bin/env python3
"""Scan the finite Goldbach parity inequality

    S(n, D(n)) = sum_{d <= D(n), (d,n)=1} mu(d) log(d) / phi(d) < -1

for all even n <= NMAX, where D(n) = floor(sqrt(n / sqrt(sqrt(n)))).

The scan uses the exact inclusion-exclusion formula over the distinct prime
factors of n:

    S(n, D) = sum_{e | rad(n)} mu(e) C_e(D),
    C_e(D)  = sum_{d <= D, e | d} mu(d) log(d) / phi(d).

Usage: python3 scan_parity.py [NMAX]     (default 2_000_000)
For NMAX = 10^7 the scan takes a few minutes. For NMAX = 10^8 use the
compiled scanner scan_parity_fast.cs (a few seconds); the Python script
becomes memory-bound above 10^7.
"""
import math
import sys

import numpy as np


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
    dmax = math.isqrt(nmax // math.isqrt(math.isqrt(nmax))) + 5
    print(f"NMAX={nmax}  Dmax={dmax}")

    # Sieve mu and the smallest prime factor up to nmax.
    mu = np.ones(nmax + 1, dtype=np.int8)
    mu[0] = 0
    spf = np.zeros(nmax + 1, dtype=np.int32)
    is_prime = np.ones(nmax + 1, dtype=bool)
    is_prime[:2] = False
    for p in range(2, int(nmax ** 0.5) + 1):
        if is_prime[p]:
            is_prime[p * p:nmax + 1:p] = False
    for p in range(2, nmax + 1):
        if is_prime[p]:
            mu[p::p] *= -1
            mu[p * p::p * p] = 0
            idx = np.arange(p, nmax + 1, p)
            mask = spf[idx] == 0
            spf[idx[mask]] = p
    for p in range(2, nmax + 1):
        if is_prime[p] and spf[p] == 0:
            spf[p] = p

    # Euler phi up to dmax.
    phi = np.arange(dmax + 1, dtype=np.int64)
    for p in range(2, dmax + 1):
        if is_prime[p]:
            phi[p::p] -= phi[p::p] // p

    # C[e][D] = sum_{d <= D, e | d} mu(d) log(d) / phi(d)
    C = np.zeros((dmax + 1, dmax + 1), dtype=np.float64)
    for e in range(1, dmax + 1):
        if mu[e] == 0:
            continue
        s = 0.0
        for d in range(e, dmax + 1, e):
            if mu[d]:
                s += mu[d] * math.log(d) / phi[d]
            C[e][d] = s
        last = 0.0
        for D in range(1, dmax + 1):
            if D % e == 0:
                last = C[e][D]
            else:
                C[e][D] = last

    # The universal part B(D) = C_1(D) - C_2(D) (n is even).
    B = np.array([C[1][D] - C[2][D] for D in range(dmax + 1)])

    def D_of(n):
        return math.isqrt(n // math.isqrt(math.isqrt(n)))

    best = (-1e9, None, None)       # max S
    best_corr = (-1e9, None, None)  # max S - B(D)

    for n in range(50002, nmax + 1, 2):
        D = D_of(n)
        if D > dmax:
            break
        x = n
        primes = []
        while x > 1:
            p = int(spf[x])
            if p == 0:
                p = x
            primes.append(p)
            while x % p == 0:
                x //= p
        s = 0.0
        k = len(primes)
        for mask in range(1 << k):
            e = 1
            bits = 0
            for i in range(k):
                if mask >> i & 1:
                    e *= primes[i]
                    bits += 1
            if e <= D:
                s += (-1) ** bits * C[e][D]
        if s > best[0]:
            best = (s, n, D)
        corr = s - B[D]
        if corr > best_corr[0]:
            best_corr = (corr, n, D)

    print(f"max S = {best[0]:.12f} at n={best[1]}, D={best[2]}")
    print(f"max correction S-B(D) = {best_corr[0]:.12f} at n={best_corr[1]}, D={best_corr[2]}")
    print(f"B(59) = {B[59]:.12f}, B(96) = {B[96]:.12f}")


if __name__ == "__main__":
    main()
