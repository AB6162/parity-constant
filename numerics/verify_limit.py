#!/usr/bin/env python3
"""Verify the limit of the odd Mobius-totient sum.

    B(D) = sum_{n <= D, n odd} mu(n) log(n) / phi(n)

conjectured/proved to tend to -2*C2, where
C2 = prod_{p>2} (1 - 1/(p-1)^2) = 0.660161815846869...

Usage: python3 verify_limit.py [N]
"""
import math
import sys

import numpy as np


def mobius_and_phi(n: int):
    mu = np.ones(n + 1, dtype=np.int8)
    mu[0] = 0
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[:2] = False
    for p in range(2, int(n ** 0.5) + 1):
        if is_prime[p]:
            is_prime[p * p:n + 1:p] = False
    for p in range(2, n + 1):
        if is_prime[p]:
            mu[p::p] *= -1
            mu[p * p::p * p] = 0
    phi = np.arange(n + 1, dtype=np.int64)
    for p in range(2, n + 1):
        if is_prime[p]:
            phi[p::p] -= phi[p::p] // p
    return mu, phi


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    mu, phi = mobius_and_phi(n)
    c2 = 0.6601618158468696
    target = -2.0 * c2

    # partial sums of the odd and full sums
    odd = np.zeros(n + 1, dtype=np.float64)
    full = np.zeros(n + 1, dtype=np.float64)
    for d in range(1, n + 1):
        if mu[d]:
            v = mu[d] * math.log(d) / phi[d]
            full[d] = v
            if d % 2 == 1:
                odd[d] = v
    odd = np.cumsum(odd)
    full = np.cumsum(full)

    print(f"target -2*C2 = {target:.15f}")
    print(f"{'D':>10} {'B(D) odd':>18} {'B(D)-target':>18} {'full sum':>18}")
    d = 1
    while d <= n:
        print(f"{d:>10} {odd[d]:>18.12f} {odd[d] - target:>18.12f} {full[d]:>18.12f}")
        d *= 10
    print(f"{n:>10} {odd[n]:>18.12f} {odd[n] - target:>18.12f} {full[n]:>18.12f}")


if __name__ == "__main__":
    main()
