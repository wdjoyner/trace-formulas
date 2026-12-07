#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 David Joyner
"""Exponent bookkeeping for plan-exponent-1-6.md.

Everything is an exponent of T, where T1 = T2 = T, in exact rational
arithmetic.  Epsilons and logarithms are dropped.  An exponent e of T is an
exponent e/2 of T1*T2.  The script checks the balancing only.  It does not
check the analytic bounds that are fed into it.

Notation: T^z_i = Z_i is the sharpness of a piece at place i (its edge has
relative width 1/Z_i), and T^c_i = C_i is the size of |c_i| on the piece.
Each estimate is the worst case, over all pieces, of the better of the
trivial (Weil) bound and the spectral bound, that is,
    maximize min(linear forms) over a polytope.
"""
from fractions import Fraction as F
from itertools import combinations


def solve(rows):
    """Solve a square system given as rows [a_1, ..., a_n, b]; None if singular."""
    m = [[F(x) for x in r] for r in rows]
    n = len(m)
    for i in range(n):
        p = next((k for k in range(i, n) if m[k][i] != 0), None)
        if p is None:
            return None
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for k in range(n):
            if k != i:
                m[k] = [x - m[k][i] * y for x, y in zip(m[k], m[i])]
    return [r[-1] for r in m]


def maxmin(forms, region):
    """Max over {x : a.x <= b} of min(f0 + f.x).  forms: (f0, *f); region: (*a, b)."""
    cons = [[-x for x in f[1:]] + [1, f[0]] for f in forms]
    cons += [list(r[:-1]) + [0, r[-1]] for r in region]
    best = None
    for rows in combinations(cons, len(cons[0]) - 1):
        x = solve(rows)
        if x and all(sum(a * y for a, y in zip(c, x)) <= c[-1] for c in cons):
            best = x[-1] if best is None else max(best, x[-1])
    return best


H = F(1, 2)
UNIT = [(-1, 0), (1, 1)]                            # 0 <= z <= 1
SQUARE = [(-1, 0, 0), (0, -1, 0), (1, 0, 1), (0, 1, 1)]


def one_scale(trivial, spectral):
    """Balance one smoothing scale: T^(trivial[0]-trivial[1] z) against T^(spectral z)."""
    z = F(trivial[0]) / (trivial[1] + spectral)
    return spectral * z


# --- tempered spectrum -----------------------------------------------------
def cross_main():
    """Box, two-parameter edge decomposition, C1 = C2 = T."""
    return maxmin([(1, -1, -1), (0, H, H)], SQUARE)


def cross_small_c1():
    """Pieces with C1 = T^(-q) < 1: a large Bessel argument, discrete series of
    weight about T^q.  Variables q, z2, c2 with c2 <= 1 and c2 >= q."""
    return maxmin([(0, -H, -1, H), (0, 1, H, 0)],
                  [(-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, 1, 1), (1, 0, -1, 0), (0, 1, 0, 1)])


def region_two_scale():
    """Norm/aspect-ratio region: spectral bound max(Z1, Z2); by symmetry Z1 >= Z2."""
    return maxmin([(1, -1, -1), (0, 1, 0)], SQUARE + [(-1, 1, 0)])


# --- exceptional spectrum, sigma = bound for the exceptional parameters ----
def double(s):
    return 4 * s


def mixed_paper(s):
    """Draft 13, Section 10.4: one scale with T/T0 = T^(1/3)."""
    return 2 * s + F(1, 6)


def mixed_trivial(s):
    """Cross; mixed forms with t2 ~ Z have total weight Z^2."""
    return maxmin([(1, -1), (2 * s, H)], UNIT)


def mixed_density(s):
    """Cross; total weight Z^(2 - 8 sigma) (density estimate, step 7 of the plan)."""
    return maxmin([(1, -1), (2 * s, H - 8 * s)], UNIT)


def mixed_density_ds(s):
    """Exceptional at one place, discrete series of weight ~ T^q at the other."""
    return maxmin([(H, -H), (2 * s, 1 - 8 * s)], UNIT)


def threshold(f, target=F(1, 3), den=960):
    """Largest sigma = k/den <= 1/4 such that f <= target on [0, sigma]."""
    good = None
    for k in range(den // 4 + 1):
        if f(F(k, den)) > target:
            break
        good = F(k, den)
    return good


def main():
    third, quarter, sixth = F(1, 3), F(1, 4), F(1, 6)
    rows = [
        ("Over Q (exponent of x), Kuznetsov", one_scale((H, 1), H), sixth),
        ("Box, one scale, Draft 13 Section 10.4", one_scale((1, 1), 1) / 2, quarter),
        ("Box, 1990 article, corner error only", one_scale((1, 2), 1) / 2, sixth),
        ("(a) Box, two-parameter decomposition", cross_main() / 2, sixth),
        ("(a) Pieces with C1 < 1", cross_small_c1() / 2, sixth),
        ("(b) Region, bounds of BMP03", one_scale((1, 1), 2) / 2, third),
        ("(b) Region, sharper transform", one_scale((1, 1), 1) / 2, quarter),
        ("(b) Region, two scales", region_two_scale() / 2, quarter),
    ]
    print("Tempered spectrum: exponent of T1*T2")
    for name, got, want in rows:
        assert got == want, (name, got, want)
        print(f"  {name:<42}{got}")

    print("\nLargest sigma absorbed at (T1*T2)^(1/6)")
    rows = [
        ("doubly exceptional", double, F(1, 12)),
        ("mixed, Draft 13 bookkeeping", mixed_paper, F(1, 12)),
        ("mixed, mechanism (a), trivial weight", mixed_trivial, F(0)),
        ("mixed, mechanism (a), density", mixed_density, sixth),
        ("mixed with discrete series, density", mixed_density_ds, sixth),
    ]
    for name, f, want in rows:
        got = threshold(f)
        assert got == want, (name, got, want)
        print(f"  {name:<42}{got}")

    s = F(7, 64)
    print(f"\nExponent of T1*T2 at sigma = {s}")
    for name, f, _ in rows:
        print(f"  {name:<42}{f(s) / 2} = {float(f(s) / 2):.4f}")
    assert double(s) / 2 == F(7, 32) < quarter
    assert max(mixed_density(s), mixed_density_ds(s)) <= third
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
