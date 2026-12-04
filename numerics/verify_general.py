#!/usr/bin/env python3
"""Numerical check of the general formula

    S(n,D) = sum_{d <= D, (d,n)=1} mu(d) log(d) / phi(d)
           -> - n/phi(n) * prod_{p not | n} (1 - 1/(p-1)^2).

Usage: python3 verify_general.py [D]
"""
import math
import sys

import numpy as np


def main():
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    n_max = max(D, max([6, 74, 202, 185074]))
    mu = np.ones(n_max + 1, dtype=np.int8)
    mu[0] = 0
    is_prime = np.ones(n_max + 1, dtype=bool)
    is_prime[:2] = False
    for p in range(2, int(n_max ** 0.5) + 1):
        if is_prime[p]:
            is_prime[p * p:n_max + 1:p] = False
    for p in range(2, n_max + 1):
        if is_prime[p]:
            mu[p::p] *= -1
            mu[p * p::p * p] = 0
    phi = np.arange(n_max + 1, dtype=np.int64)
    for p in range(2, n_max + 1):
        if is_prime[p]:
            phi[p::p] -= phi[p::p] // p

    def formula(n):
        prod = 1.0
        for p in range(2, n_max + 1):
            if is_prime[p] and n % p != 0:
                prod *= 1.0 - 1.0 / ((p - 1) ** 2)
        return -n / phi[n] * prod

    def S(n):
        s = 0.0
        for d in range(1, D + 1):
            if mu[d] and math.gcd(d, n) == 1:
                s += mu[d] * math.log(d) / phi[d]
        return s

    print(f"{'n':>8} {'formula':>18} {'S(n,D)':>18} {'difference':>14}")
    for n in [6, 74, 202, 185074]:
        f = formula(n)
        s = S(n)
        print(f"{n:>8} {f:>18.12f} {s:>18.12f} {s - f:>14.6f}")


if __name__ == "__main__":
    main()
