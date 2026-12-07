#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 David Joyner
"""Box sums of Kloosterman sums for K = Q(sqrt 2), r = r1 = 1/2.

    Sigma(X) = sum over nonzero c in Z[sqrt 2] with |c_1|, |c_2| <= X
               of S(1/2, 1/2; c) / |N(c)|,
    S(r, r1; c) = sum over d in (O/c)^* of e(Tr((r d + r1 d^{-1}) / c)).

Illustration for conditional-exponent-1-6.tex.  Nothing is proved by it.
Usage: python3 box_sums_check.py [Xmax]
"""
import sys
from math import floor, gcd, log, sqrt

import numpy as np

R2 = sqrt(2)


def prime_factors(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return out + ([n] if n > 1 else [])


def euler_phi(a, b):
    """Order of (O/c)^* for c = a + b sqrt 2."""
    n = phi = abs(a * a - 2 * b * b)
    for p in prime_factors(n):
        if p == 2:
            phi = phi // 2                          # ramified
        elif p % 8 in (3, 5):
            phi = phi // p**2 * (p**2 - 1)          # inert
        else:
            phi = phi // p * (p - 1)                # split, one prime above p
            if a % p == 0 and b % p == 0:
                phi = phi // p * (p - 1)            # split, both primes
    return phi


def kloosterman(a, b):
    n = abs(a * a - 2 * b * b)
    if n == 1:
        return 1.0
    # (c) is spanned by a + b s and 2b + a s.  Its s-components generate gZ,
    # so x + y s with 0 <= x < n/g, 0 <= y < g represents O/c.
    g = gcd(a, b)
    x, y = (v.ravel() for v in np.meshgrid(np.arange(n // g), np.arange(g)))

    def mul(u, v):
        return (u[0] * v[0] + 2 * u[1] * v[1]) % n, (u[0] * v[1] + u[1] * v[0]) % n

    phi = euler_phi(a, b)
    inv, base, e = (np.ones_like(x), np.zeros_like(x)), (x, y), phi - 1
    while e:
        if e & 1:
            inv = mul(inv, base)
        base, e = mul(base, base), e >> 1
    p, q = mul(inv, (x, y))
    p = p - 1                                       # unit iff c divides p + q s
    unit = ((p * a - 2 * q * b) % n == 0) & ((q * a - p * b) % n == 0)
    assert unit.sum() == phi, (a, b)
    u, v = x[unit] + inv[0][unit], y[unit] + inv[1][unit]
    # Tr((u + v s)/(2c)) = (u a - 2 v b) / N(c)
    return float(np.cos(2 * np.pi * ((u * a - 2 * v * b) % n) / n).sum())


def main(xmax):
    terms = []
    for b in range(0, floor(xmax / R2) + 1):        # c and its conjugate: same term
        for a in range(0, floor(xmax) + 1):         # c and -c: same term
            m = a + b * R2                          # max(|c_1|, |c_2|)
            if (a or b) and m <= xmax:
                mult = (2 if a else 1) * (2 if b else 1)
                t = mult * kloosterman(a, b) / abs(a * a - 2 * b * b)
                terms.append((m, abs(a - b * R2) >= 1, t))
    terms.sort()
    print("    X   Sigma(X)  Sigma/log^2 X  Sigma/X^(1/2)   |c_1|,|c_2|>=1   sum|terms|")
    for x in (5, 10, 20, 40, 80, 120, 160, 200, 240, 280, 320):
        if x <= xmax:
            sel = [t for t in terms if t[0] <= x]
            total = sum(t[2] for t in sel)
            core = sum(t[2] for t in sel if t[1])
            print(f"{x:5d} {total:10.3f} {total / log(x)**2:14.3f} {total / sqrt(x):14.3f}"
                  f" {core:16.3f} {sum(abs(t[2]) for t in sel):12.2f}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
