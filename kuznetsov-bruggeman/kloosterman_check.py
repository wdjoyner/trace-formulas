# SPDX-License-Identifier: MIT
# Copyright (c) 2026 David Joyner
"""Check the Kloosterman sums of Example 2.6 (Draft 5).

K = Q(sqrt 2), O_K = Z[sqrt 2], fundamental unit eps = 1 + sqrt 2.
Convention (2.6):
    S(nu, eta; c) = sum_{d in (O/c)^x} exp(-pi i Tr((nu d^{-1} + eta d)/c)).
Elements a + b sqrt2 are stored as pairs of Fractions.
"""
from fractions import Fraction as Fr
import cmath
import math

D = 2


def mul(x, y):
    return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def norm(x):
    return x[0] * x[0] - D * x[1] * x[1]


def inv(x):
    n = norm(x)
    return (Fr(x[0], 1) / n, Fr(-x[1], 1) / n)


def trace(x):
    return 2 * x[0]


def integral(x):
    return Fr(x[0]).denominator == 1 and Fr(x[1]).denominator == 1


def residues(c):
    """Representatives of O/(c), using N(c) O contained in c O."""
    n = abs(norm(c))
    reps = []
    ci = inv(c)
    for a in range(n):
        for b in range(n):
            x = (a, b)
            if all(not integral(mul((x[0] - r[0], x[1] - r[1]), ci)) for r in reps):
                reps.append(x)
    assert len(reps) == n
    return reps


def kloosterman(nu, eta, c):
    ci = inv(c)
    reps = residues(c)
    total = 0
    for d in reps:
        dinv = next((e for e in reps
                     if integral(mul(add(mul(d, e), (-1, 0)), ci))), None)
        if dinv is None:
            continue
        arg = trace(mul(add(mul(nu, dinv), mul(eta, d)), ci))
        total += cmath.exp(-1j * math.pi * float(arg))
    return total


def main():
    eps = (1, 1)
    one = (1, 0)
    three = (3, 0)
    cases = [
        ("S(1,1;3)", kloosterman(one, one, three), 5),
        ("S(1,1;3 eps)", kloosterman(one, one, mul(three, eps)), -1),
        ("S(1,1;3 eps^2)", kloosterman(one, one, mul(three, mul(eps, eps))), 2),
        ("S(eps^-1,eps^-1;3)", kloosterman(inv(eps), inv(eps), three), -1),
    ]
    ok = True
    for name, value, expected in cases:
        good = abs(value - expected) < 1e-9
        ok = ok and good
        print(f"{name:20s} = {value.real:+.6f}{value.imag:+.1e}i  expected {expected}  {'ok' if good else 'FAIL'}")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
