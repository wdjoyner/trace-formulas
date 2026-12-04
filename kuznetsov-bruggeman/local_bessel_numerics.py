# SPDX-License-Identifier: MIT
# Copyright (c) 2026 David Joyner
"""Numerical check of Theorem 7.4 and Example 7.5 (Draft 5).

For the bump profile p(u) = exp(-1/(1-u)) on [0,1), compare
    H h_p(X) = (2i/pi) int_R J_{2ir}(X) r h_p(r) / cosh(pi r) dr
with
    X int_0^inf p(u) J_0(X sqrt(u+4)/2) du
at X = 0.5, 2, 7, and check Selberg inversion p(0) = (1/2pi) int_0^inf h r tanh(pi r) dr.
The r-integral is truncated at |r| = 60.  Requires numpy, scipy, mpmath.
Runtime: a few minutes.
"""
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.special import j0

mp.mp.dps = 15


def p(u):
    return np.exp(-1 / (1 - u)) if 0 <= u < 1 else 0.0


def abel(w):
    """Q(w) = int_w^inf p(t)/sqrt(t-w) dt, with t = w + s^2."""
    if w >= 1:
        return 0.0
    return 2 * quad(lambda s: p(w + s * s), 0, np.sqrt(1 - w),
                    limit=400, epsabs=1e-15, epsrel=1e-13)[0]


def simpson_weights(x):
    w = np.ones_like(x)
    w[1:-1:2] = 4
    w[2:-1:2] = 2
    return w * (x[1] - x[0]) / 3


def main():
    vmax = np.arccosh(1.5)            # g(v) = Q(2cosh v - 2) vanishes beyond
    v = np.linspace(0, vmax, 8001)
    g = np.array([abel(2 * np.cosh(t) - 2) for t in v])
    wv = simpson_weights(v)

    def h(r):                         # h(r) = int_R g(v) e^{irv} dv
        return 2 * np.sum(wv * g * np.cos(r * v))

    r = np.linspace(0, 60, 2401)
    hr = np.array([h(t) for t in r])
    wr = simpson_weights(r)
    inv = np.sum(wr * hr * r * np.tanh(np.pi * r)) / (2 * np.pi)
    print(f"Selberg inversion: {inv:.6f}   p(0) = {np.exp(-1):.6f}")
    for X in (0.5, 2.0, 7.0):
        # integrand over R folded onto r >= 0
        vals = np.array([complex(mp.besselj(2j * t, X) - mp.besselj(-2j * t, X))
                         * t / np.cosh(np.pi * t) for t in r])
        lhs = (2j / np.pi) * np.sum(wr * vals * hr)
        rhs = X * quad(lambda u: p(u) * j0(X * np.sqrt(u + 4) / 2), 0, 1,
                       limit=400, epsabs=1e-15)[0]
        print(f"X = {X}: Hh = {lhs.real:.6f}   X int p J0 = {rhs:.6f}")


if __name__ == "__main__":
    main()
