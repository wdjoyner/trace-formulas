# Research plan: from exponent 1/4 to 1/6 in the box Kloosterman estimate

December 6, 2026. Drafted by Claude for David Joyner. Nothing here is proved, and the paper has not been edited.

The target is `S_{ν,ν'}(T1,T2) ≪ (T1T2)^{1/6+ε}` for `T1 ≍ T2 ≍ T`, that is, `T^{1/3+ε}`. Section and equation numbers refer to Draft 13, the current draft. Sections 2.4, 9.4, 10.4, and 10.5 have the same numbers as in Draft 11.

## 1. Conclusions

1. **The 1/6 box estimate was not found in the literature.** The best box result found is exponent 1/4. It is due to [BMP01], as quoted in [BMP03, (1)], for dyadic boxes with all signs of `c`, assuming no exceptional eigenvalues. So Section 10.4 of the paper outlines a known exponent, and 1/6 appears to be new.
2. **Mechanism (a) reaches 1/6 if it is run with two independent smoothing scales.** The scale `T0 ≈ T^{2/3}` at every edge is not the right one. A single edge is smoothed down to width `T^{1/3}`, and the constraint is on the product of the two sharpnesses. No cancellation beyond the sum formula is needed.
3. **Mechanism (b) does not reach 1/6.** [BMP03] gets 1/3. A sharper transform bound should give 1/4, and I see no way past that by bounding the spectral side in absolute value.
4. **Sign classes need the odd-parity sum formula, not the opposite-sign one.** This differs from Section 10.4, step 1, and from the brief.
5. **The discrete series is a sixth obstacle.** Theorem 1.1 is spherical. A prescribed weight on the Kloosterman side also brings in holomorphic and mixed-weight forms.
6. **The threshold 1/12 survives only for doubly exceptional forms.** For mixed forms it becomes 0 with trivial weights and 1/6 with a density estimate (step 7). Since 7/64 < 1/6, mixed forms should then drop out unconditionally.

## 2. Recommendation

Pursue mechanism (a) with the two-parameter edge decomposition of Section 4. Prove it first for the box with all signs, `|c1| ≤ T1`, `|c2| ≤ T2`, which avoids the sign-class problem. Aim first for the conditional statement (no exceptional parameters), because it needs only steps 1–6 and contains the whole new idea. Then add the density estimate of step 7, which should give the unconditional statement `(T1T2)^{1/6+ε} + Σ T1^{2σ1+ε} T2^{2σ2+ε}`, summed over the finitely many doubly exceptional forms. With `σ ≤ 7/64` that is at most `(T1T2)^{7/32+ε}`, already better than 1/4. Restrict to totally positive `c` last. The step most likely to fail is step 5, the discrete-series ranges where one of `|c1|`, `|c2|` is less than 1.

## 3. What is known

### Over Q

| Source | Statement | How 1/6 arises |
|---|---|---|
| [Ku81], Theorem 3 (p. 305, (2.26)) | The bound for `Σ_{c≤T} S(m,n;c)/c`. [ST09, Theorem 1] states it as `x^{1/6}(log x)^{1/3}`. | Section 7.2, pp. 333–334: smooth at width `T0`, project `φ` to `φ_H` (2.18), bound the spectral side with Theorem 6 (mean square, p. 306, (2.29)), and take `T0 ≈ (T/log T)^{2/3}`. |
| [ST09], Theorem 2 and Proposition 5 | `(x^{1/6} + (mn)^{1/6} + (m+n)^{1/8}(mn)^{θ/2})(xmn)^ε` | Smoothing error `T x^{-1/2}` (41). Transform bounds `r^{-3/2}` (47) and `(x/T) r^{-5/2}` (48). Spectral side `(x/T)^{1/2}` (70). Balance at `T = x^{2/3}`. |
| [ST09], Theorem 1′ | `x^{1/6}(log x)^{1/3}` for `c ≡ 0 (q)` | Needs `θ ≤ 1/6` at the real place. |
| [DI82] | Not opened, so not summarized. | [BMP03, 3.3] says that it follows the Deshouillers–Iwaniec treatment of the Bessel transforms. |

**Correction to the brief.** The exponent in [ST09] is not `1/6 + θ`. The `x`-exponent is 1/6, and `θ` enters only through `(mn)^{θ/2}`.

**The barrier.** [ST09, (72)] explains that going below 1/6 needs cancellation in `Σ |ρ_j(1)|² x^{it_j}/cosh(πt_j)` over `t_j ~ x^{1/3}`. So 1/6 is also the natural limit here.

### Over totally real fields

Here `S/|N(c)|` is summed and `C` is the size of `|N(c)|`. [BMP03] states (1) and (3) for `S/|N(c)|^{1/2}`, which adds 1/2 to each exponent.

| Source | Region | Bound |
|---|---|---|
| [BMP01], quoted in [BMP03, (1)] | `√C ≤ \|c_j\| ≤ 2√C`, all signs | `C^{1/4+ε}`, no exceptional eigenvalues |
| [BMP03], Theorem 5, (42) | `C ≤ \|N(c)\| < 2C`, `A ≤ \|c/c'\| < B` | `C^{1/3+ε} + C^{1/4+β(1)} + C^{1/6+2β(2)}`, with `β(1)` for mixed and `β(2)` for doubly exceptional forms |
| [BMP03], Theorem 6, (43) | same | `C^{1/4+β+ε}` for `1/12 < β < 1/4` |
| [BMP03], Proposition 7 | same | `C^{1/2+ε}` from the Weil–Salié bound |
| [BMP03], (79) | same, smooth cutoffs | `log² C`, no exceptional eigenvalues |
| [BMP03], Theorem 4 | sum formula | any test in `C_c^∞((0,∞)^d)` on the Kloosterman side, all even weights |
| [BM10], Theorem 2.1 | sum formula | test on the spectral side, any parity `ξ ∈ {0,1}^d` |
| [BM98], (2) and Theorem 6.1 | spherical sum formula | `λ ≥ 3/16` at real places |
| [BB11], Theorem 1 | all number fields | `δ_2 = 7/64` |

**Is 1/6 for boxes already known?** Not in any source opened here. Searches for later work on sharp-cutoff sums over number fields also found nothing. Two sources could change this answer: [BMP01], which is available only as a scan I could not read, and the memoir [BM09]. Step 0 closes that gap.

## 4. Obstacle 1: the boundary strips

### Mechanism (a), with two independent scales

**Decomposition.** Work in the coordinates `log|c_i|`. Write each one-place cutoff as `a_0 + a_1 + a_2 + …`. Here `a_0` is smooth, and `a_k` is the difference of the mollified cutoffs with sharpness `Z = 2^k` and `2^{k-1}`. It is `O(1)` and is supported within relative distance `1/Z` of the edge. The box is the double sum of the products `a_k ⊗ a_l`. A "strip" is a product with `Z2 = 1` and `Z1` large.

**Two bounds for the piece with sharpness `(Z1, Z2)`.**

- *Trivial.* A box of side lengths `Δ1, Δ2` contains `≪ 1 + Δ1Δ2` points of `O_K`. Units of `O_K` rescale it to a nearly square box, and nonzero elements have norm at least 1. With (2.8) this gives `T/(Z1Z2)`.
- *Spectral.* The transform of `a_k` at `r = t` is `≪ t^{-1/2} Z^{-1} min(1, t/Z)(1 + t/Z)^{-A}`. The spectral weight in a unit cell at `(t1, t2)` is `≪ (1+t1)(1+t2)`. The sum over cells factors and gives `(Z1Z2)^{1/2}`.

**Balance.** `min(T/(Z1Z2), (Z1Z2)^{1/2}) ≤ T^{1/3}`, with equality at `Z1Z2 = T^{2/3}`. Use the spectral bound when `Z1Z2 ≤ T^{2/3}`. The remainder is a sum of `O(log T)` products, each bounded trivially.

**Why Section 10.4 stops at 1/4.** It uses one scale `Z1 = Z2 = Z`, so the strip error `T/Z` competes with the corner's spectral cost `Z`. But a strip costs only `Z^{1/2}`, because its other factor is smooth.

**Transform bounds at the narrow place.** Only the displayed bound for `a_k` is needed. For `|c_i| ≥ 1` the Bessel argument is bounded, and the power series `J_{2it}(x) = (x/2)^{2it}/Γ(1+2it) · (1 + O(x²/(1+|t|)))` reduces the bound to a Mellin transform.

**Moduli with one small conjugate.** The box contains `c` with `|c1| ~ 1/Q < 1`. There the argument at place 1 is about `Q`, and the main terms are discrete series of weight about `Q`, as in [ST09, Theorem 4]. The two bounds become `(T/Q)^{1/2}/Z2` and `Q Z2^{1/2}`. Their minimum is at most `T^{1/3}`, with equality at `Q = T^{1/3}`, `Z2 = 1`. So this range is as critical as the main one.

**Most likely to fail.** The uniform discrete-series and transition-range bounds for `1 ≤ Q ≤ T^{1/3}` (step 5).

### Mechanism (b): norm and aspect-ratio regions

**Is the boundary cheaper?** No. A norm strip of relative width `1/Y` holds about `C/Y` moduli, the same proportion as a box strip. Lemmas 6.3 and 10.2 control the sum along a unit orbit, but they do not reduce this count.

**Balance.**

- [BMP03] bounds the spectral side by `Y²` against the smoothing error `C^{1/2}/Y`. This gives `C^{1/3}`.
- The region's Mellin transform is concentrated near `t1 = ±t2`, and [BMP03, Lemma 8] does not use this. Using it, I find `Y log Y` in place of `Y²`. That would give `C^{1/4}`, an improvement on Theorem 5 of [BMP03] in the absence of exceptional eigenvalues.
- With separate scales `Y1` (norm) and `Y2` (ratio), the spectral bound is `max(Y1, Y2)`. The case `Y2 = 1` still gives `C^{1/4}`.

**Why it stops there.** A norm edge is diagonal in `(log|c1|, log|c2|)`. Sharpening it excites both spectral parameters at once, which costs `Y` instead of `Y^{1/2}`.

**Can the box be recovered from regions?** Not efficiently. Box edges are diagonal in norm and ratio coordinates, so a tiling leaves a sawtooth boundary. Each tile also costs at least what a region costs.

**Most likely to fail.** The recovery of the box.

### Comparison

| Mechanism | Trivial bound | Spectral bound | Exponent of `T1T2` |
|---|---|---|---|
| Section 10.4, one scale | `T/Z` | `Z` | 1/4 |
| (a), two scales | `T/(Z1Z2)` | `(Z1Z2)^{1/2}` | **1/6** |
| (b), as in [BMP03] | `C^{1/2}/Y` | `Y²` | 1/3 |
| (b), sharper transform | `C^{1/2}/Y` | `Y log Y` | 1/4 |

## 5. Obstacle 2: sign classes

**The opposite-sign formula does not separate them.** In every even-parity formula, same-sign or opposite-sign, the weight depends on `c` only through `c²` ([BMP03, (7)]). "Opposite sign" refers to the signs of `νν'`, not to the signs of `c`. If `N(ε) = -1`, multiplying by `ε` exchanges the two classes and replaces `(ν, ν')` by `(ε^{-1}ν, ε^{-1}ν')`. The product `ε^{-2}νν'` is still totally positive, so the same full sum comes back.

**The odd-parity formula does.** Take functions on `SL2(O)\SL2(R)²` that are odd under the center at both places, `ξ = (1,1)`. The compatibility condition [BM10, (8)] holds with trivial `χ`. The transform `B_1` in [BM10, (38)] carries a factor `sign(t)` at each place, so the Kloosterman terms carry `sign N(c)`. Half the sum of the even and odd formulas isolates `N(c) > 0`. Since `c` and `-c` give equal terms, half of that is the sum over totally positive `c`.

**Import or derive?** Import. What is needed is the version with the test function on the Kloosterman side for `ξ = (1,1)`. I expect it in Chapter 2 of [BM09] ("Kloosterman sum formula"), which I have not opened. [BM10, Theorem 2.1] is the spectral-side version, with `ν = ν'`. The odd spectrum has no exceptional parameters ([BM10, (10)]), so this step adds no exceptional terms.

**Normalization.** Use this dictionary:

- `r = ν/2`, because the characters in (1.3) carry `πi`. Then `4π|r/c| = 2πν/|c| = X`.
- [BM10] sums over all `c ≠ 0`, and Theorem 1.1 sums over `c` modulo `±1`.
- `√|D_F| = V`, `B_0 = (π/2)H` on spherical tests, and `Pl_0 = 2∫_0^∞ h(r) r tanh(πr) dr`.

I checked by hand that the ratio of the diagonal term to the Kloosterman term then agrees exactly: both formulas give `(4V/π⁴)∫∫ h Π r_i tanh(πr_i)` over the positive quadrant, against `Σ_{c mod ±1} S/|N(c)| · (H⊗H)h`. The normalization of the Fourier coefficients `c_r(ϖ)` against `ρ_j(ν)` remains to be compared.

## 6. Obstacle 3: the spectral ranges

For the piece with sharpness `(Z1, Z2)`, with the unit-cell weight bound of step 2:

| Range | Contribution |
|---|---|
| `t1 ≤ Z1`, `t2 ≤ Z2` | `(Z1Z2)^{1/2}` |
| `t1 > Z1`, `t2 ≤ Z2` | `(Z1Z2)^{1/2}`, with rapid decay in `t1/Z1` |
| `t1 ≤ Z1`, `t2 > Z2` | `(Z1Z2)^{1/2}`, with rapid decay in `t2/Z2` |
| both large | `(Z1Z2)^{1/2}`, with rapid decay in both |

The mixed ranges that the 1990 proof omits need no separate argument, because the transform and the cell weight both factor. For bounded `t_i` the transform may grow like `log T`. The continuous spectrum has polylogarithmic density ([BM10, (37)]) and contributes `T^ε`.

**Discrete series.** Kuznetsov avoids these terms by replacing `φ` with `φ_H`. With two places the discarded part includes `(φ_1 - φ_{1,H}) ⊗ φ_2`. Bounded trivially it costs about `T^{1/2}`, which is exponent 1/4 again. So the holomorphic and mixed-weight terms must be kept, through [BMP03, Theorem 4].

## 7. Obstacle 4: exceptional parameters

| Type | Contribution | Absorbed at 1/6 when | Exponent of `T1T2` at σ = 7/64 |
|---|---|---|---|
| Doubly exceptional | `T^{2σ1+2σ2}` | σ ≤ 1/12 | 7/32 |
| Mixed, Draft 13 bookkeeping | `T^{2σ+1/6}` | σ ≤ 1/12 | 37/192 |
| Mixed, mechanism (a), trivial weight | `T^{1/3+4σ/3}` | σ = 0 only | 23/96 |
| Mixed, mechanism (a), with density | `T^{2σ} Z^{1/2-8σ}` | σ ≤ 1/6 | 7/64 |

**Why 1/12 changes for mixed forms.** The 1/12 of Section 10.4 assumes that the second place is smoothed at sharpness `T^{1/3}`. Mechanism (a) sharpens a single edge up to `T^{2/3}`, so mixed forms cost more unless they are rare.

**The density estimate (step 7).** The claim is that the total weight of forms with parameter at least `σ` at place 1 and `t2 ≤ Z` is `≪ Z^{2-8σ+ε}`.

- Apply Theorem 1.1 with `ν = ν'` and a positive test. At place 1, use a convolution square whose Bessel transform reaches moduli `|c1| ≤ Q`. It has size `Q^{2σ}` at `iσ`. At place 2, use a window `t2 ≤ Z`.
- The diagonal term is `Z²`, and (2.8) bounds the Kloosterman terms by `Q^{1/2+ε}`. Take `Q = Z⁴`.
- *Consistency check.* As `σ → 1/4` the weight falls to `Z^ε`, which matches the Selberg-type bound `λ ≥ 3/16` of [BM98].

**Targets.**

- *Conditional* (no exceptional parameters): `(T1T2)^{1/6+ε}`.
- *Unconditional*: `(T1T2)^{1/6+ε} + Σ_{doubly exceptional} T1^{2σ1+ε} T2^{2σ2+ε}`. There should be no mixed term and no hypothesis on mixed forms.

The finitely many doubly exceptional forms could perhaps be excluded numerically for `Q(√2)`.

## 8. Obstacle 5: uniform test classes

For fixed `ν, ν'` the mechanism needs the following.

1. **Unit-cell weights.** Positive tests concentrated at `(R1, R2)`, with `H`-transforms bounded by `R^{1/2} min(X, X^{1/2})` at each place. This uses Theorem 7.4 with constants uniform in `R`. In Lemma 10.1 the constant depends on `p`.
2. **A variant of Lemma 10.2** for `f(x) = min(x, x^{1/2})`. The orbit sum still converges, because `x^{1/2} · (P/x)` decays.
3. **Windows `t ≤ Z`.** `H h(X) ≪ min(X, X^{1/2})`, uniformly in `Z`.
4. **Long tests at the exceptional place.** `H h(X) ≪ Q^ε min(1, XQ)` for `X ≤ 1`, and `≪ Q^ε` for `X ≥ 1`.
5. **Tests with a positive majorant.** The extension of Theorem 1.1 in Section 10.3, step 1, is not needed if [BMP03, Theorem 4] is imported. Items 1, 3, and 4 use convolution squares, which are already admissible.

## 9. Work plan

| Step | Inputs | Expected output | Status | Depends on | Difficulty |
|---|---|---|---|---|---|
| 0. Finish the literature check | [BMP01], [BM09], [DI82] | Confirmation that 1/6 for boxes is new; exact theorem numbers | open (access) | none | low |
| 1. Uniform `H`-bounds | Lemma 7.3, Theorem 7.4 | Section 8, items 1–4 | provable by standard methods | none | medium |
| 2. Unit-cell weights, spherical forms | Theorem 1.1, (2.8), step 1 | Weight `≪ (1+t1)(1+t2)` per cell | provable by standard methods | 1 | medium |
| 3. Edge decomposition | Lattice count, (2.8) | Trivial bound `T/(Z1Z2)` for pieces and remainder | provable by standard methods | none | low |
| 4. Main range, `\|c1\|, \|c2\| ≥ 1` | [BMP03, Theorem 4], steps 2 and 3 | `T^{1/3+ε}` from tempered spherical forms | provable by standard methods | 2, 3 | medium |
| 5. Small-conjugate range | [BMP03, Theorem 4], Bessel asymptotics as in [ST09] | Cell weights with discrete series; the bound `Q Z2^{1/2}` | expected from standard methods, main risk | 2, 3 | high |
| 6. Conditional theorem, all signs | Steps 4 and 5 | `(T1T2)^{1/6+ε}`, no exceptional parameters | follows | 4, 5 | low |
| 7. Density estimate | Theorem 1.1, step 1; a discrete-series analogue | Mixed weight `≪ Z^{2-8σ+ε}` | provable by standard methods; analogue to be checked | 1, 5 | medium to high |
| 8. Unconditional theorem, all signs | Steps 6 and 7, [BB11] | 1/6 plus doubly exceptional terms; `(T1T2)^{7/32+ε}` overall | follows | 6, 7 | low |
| 9. Totally positive `c` | Odd-parity formula, `ξ = (1,1)` | Steps 6 and 8 for the original box | known formula (to be located), then repeat steps 2–5 | 0, 5 | medium |
| 10. Optional: improve [BMP03, Theorem 5] | Section 4, mechanism (b) | `C^{1/4+ε}` for norm and ratio regions, no exceptional parameters | provable by standard methods | 2 | medium |

## 10. Checks made

- `exponent_bookkeeping.py` (MIT license) verifies every balance and every threshold above in exact arithmetic. It does not verify the analytic bounds fed into it.
- Numerical spot checks, with scripts not kept:
  - the one-place spectral sum divided by `Z^{1/2}` is constant for `Z` from 16 to 1024;
  - the region spectral sum divided by `Y log Y` is constant to within 1% for `Y` from 16 to 256;
  - the count of points of `Z[√2]` in 4000 random boxes (those with `Δ1Δ2 ≤ 3·10⁴`) never exceeded `1 + Δ1Δ2`;
  - the window bound of Section 8, item 3, holds for `Z = 5` and `20` and `X` from 0.01 to 150;
  - the long-test bound of item 4 was checked at one width only.
- Not checked numerically: the discrete-series bounds of step 5 and the density estimate of step 7.

## 11. Passages of the paper to revisit if the plan is approved

- Section 1.1, the summary (Section 11), and Section 10.4: the statements that 1/6 needs cancellation along the strips.
- Section 10.4, step 1, and Section 10.5, item 1: the opposite-sign formula should be the odd-parity formula.
- Section 10.4, step 3: the discrete series is missing.
- Section 10.4, last paragraph: the mixed threshold 1/12.
- Section 1.4 and Section 10.4: credit the exponent 1/4 to [BMP01].

Anything not fully verified would enter the paper as a "Remark 2026.n", and error commentary would go only in the revision log.

## 12. Sources

**Opened as full text**

- [BMP03] R. W. Bruggeman, R. J. Miatello, I. Pacharoni, Sums of Kloosterman sums for real quadratic number fields, J. Number Theory 99 (2003), 90–119. Attached as `BMP03a.pdf`.
- [ST09] P. Sarnak, J. Tsimerman, On Linnik and Selberg's conjecture about sums of Kloosterman sums. Attached.

**Opened, relevant parts only**

- [BM10] R. W. Bruggeman, R. J. Miatello, Density results for automorphic forms on Hilbert modular groups II, arXiv:0905.3247. Attached as `BM09.pdf`. **It is not the memoir that the paper cites as [BM09].** Sections 1.1, 1.2, and 2.1 were read.
- [BB11] V. Blomer, F. Brumley, On the Ramanujan conjecture over number fields. Attached. Theorem 1 was read.

**Opened online through an automated page reader**

- [Ku81] N. V. Kuznetsov, Math. USSR Sbornik 39 (1981), 299–342, from Math-Net.Ru. Some formulas are garbled in that text, so check the theorem and equation numbers above against a clean copy.
- [BM98] R. W. Bruggeman, R. J. Miatello, GAFA 8 (1998), 627–655, from Bruggeman's web page.

**Attached but not used**

- `BMP03b.pdf` (Density results for automorphic forms on Hilbert modular groups, GAFA 13, 2003), skimmed.
- `BM02.pdf`, which is Bruggeman–Motohashi on the Gaussian field.
- `BTZ19.pdf` (Brumley, Thorner, Zaman).

**Not opened**

- [BMP01] J. reine angew. Math. 535 (2001), 103–164. The scan at `webspace.science.uu.nl/~brugg103/notes/01BMP-eKstrnf-scan.pdf` has no text layer. Its results are cited here only as [BMP03] quotes them.
- [BM09] Memoirs of the AMS 197, no. 919. Only a library catalog entry with chapter titles was seen.
- [DI82] J.-M. Deshouillers, H. Iwaniec, Invent. Math. 70 (1982), 219–288. Paywalled.
