# Independent referee assessment

Recommendation: major revision of the supplied historical transcription. The architecture is interesting, but the core formulas must be rederived. This assessment is not a collation against the published 1990 article.

## Carbon's findings

- **Translation subgroup and unit orbits:** confirmed. The unfolding in tr5_new.tex (source labels eq:3.2--3.9) is invalid as written. Nonzero translation double cosets are indexed by elements modulo sign. The diagonal is a unit-square orbit. Carbon's subsidiary claim of associate-invariance of the Kloosterman sum is incorrect: S(nu,eta;vc)=S(v^{-1}nu,v^{-1}eta;c).
- **Frequency lattice:** confirmed. Retain the historical pi in the character and name its lattice twice the inverse different. The ordinary trace dual is half that lattice.
- **Selberg parameters:** confirmed but insufficient. In tr3_new.tex (source lemmas 2.17--2.18) and tr4_new.tex (theorem 2.52), Galois conjugation cannot act by a scalar on an arbitrary joint eigenfunction. The operator is AU, and its eigenfunction formula contains Uf. The twisted kernel is obtained by applying T to its second argument.
- **Continuous spectral orders:** confirmed. The orders are r plus/minus pi*k/(2 log epsilon); the weight is the product of two distinct cosh denominators.
- **Mixed-order twisted Bessel integral:** disagree as a correction of the actual twisted identity. Carbon retains the incorrect same-basis second cusp factor. A change of second horizontal variable proves F^tau(nu,eta;y,y')=F(nu,bar eta;y,T y'). With cross-height restriction equal orders pair again. The mixed-order integral itself is corrected in the draft.
- **Poincare series and Parseval:** confirmed. Use translation cosets, all zero-modulus units, separate coordinate Mellin factors, and real rather than imaginary parts for the domain of the power parameters.
- **Continuous coefficient:** confirmed need for explicit formula. The new draft derives the coefficient from Fourier integrals and writes the Ramanujan divisor sum over a Hecke L-function.
- **Twisted geometric transform:** confirmed original frequency arguments and Jacobian are inconsistent. The revisit derives the orbital transform and avoids a separate unverified twisted prefactor.

## Additional issues

The historical full-kernel square integral is a Hilbert--Schmidt norm, not an operator norm, and need not be finite. Use spectral testing rather than asserting full-kernel Hilbert--Schmidt convergence. In the final cancellation proof, product smoothing creates boundary strips, not just a corner. Low-high and high-low spectral regions are omitted even in the absence of mixed exceptional eigenvalues; absolute-value Bessel arguments do not isolate positive moduli. The smoothing width powers disagree. The mean-square asymptotic and cancellation bound consequently need fresh proofs.

The mixed-order Bessel product is a four-Gamma product, with the real-part convergence condition and the scaling factor 1/(2 pi). Carbon's suggested classical denominator in the a >= 2 branch of Lemma 2.4 is not accepted without rederivation. The identity 2/(a+sqrt(a^2-4))=exp(-b) is confirmed.

## Local corrections and readability

Confirmed in the transcription: wrong Abel-transform numerator and inverse sign, imaginary unit in the Laplace eigenvalue, c=0 in a classical Kloosterman sum, doubled diagonal, inconsistent heights and factors of 1/2, wrong continuous/residual label, dropped conjugation, extraneous factor of two in the point-pair invariant, inconsistent frequency indices and unexpanded constants, duplicated Gamma factor, and prose cross-reference shifts. The text also oscillates between general degree and degree two and has spelling and formatting errors.

The condensed revised manuscript consistently restricts to degree two, defines the transforms and lattice, uses numbered cross-references and a glossary, and rederives the geometric and spectral identities. The historical classical appendix and general multi-cusp discussion are not reproduced or certified.

## Scope and limitations

The new manuscript is a substantive condensed working revision, not a line-by-line replacement of all six files. The fixed-height geometric identity, conjugation identity, and compact-height Poincare and Parseval formulas are rederived. The untruncated integrated formula is conditional on the interchange of limits; comparison with the conventional Bessel transform and the original estimates remains open in this draft. The original published paper and its addendum have not been collated. The original master calls trr_new.tex, which was not supplied; the historical source set is incomplete. Compilation of the new repository source has not yet been verified in this session.

## Draft 2 follow-up (2026-12-04)

The cutoff-removal and local-transform obligations are now addressed in the revised manuscript for the stated positive compact-profile test class and its finite linear span. The new local geometric reduction gives an explicit J0 integral, and the regularized Fourier argument identifies its classical spherical Bessel transform. Full comparison with the general Bruggeman–Miatello normalization, broader test classes, and the historical asymptotic estimates remain open. See the manuscript's future-work section. No PDF compilation or independent numerical comparison is claimed yet.

## Claude's referee report on Draft 4 (2026-12-04)

Recommendation: minor-to-moderate revision. No mathematical error was found.

**What was checked.** Sections 2–7 of Draft 4 were rederived by hand (level 1): the conventions for V, the inverse different and L; the Abel/Selberg normalization; Lemma 3.1 and Theorem 3.2; the Kloosterman identities; the Eisenstein coefficient (4.1) and the Ramanujan-sum formula; the continuous measure dr/(16π√D log ε) (via incomplete Eisenstein series); Proposition 5.1; W(r); the substitution, Jacobian, X_i and prefactor of §6.2; the diagonal p(0,0)/(4V); Lemmas 6.1, 6.2, 6.5, 6.6; Theorems 6.3 and 6.7; (6.7); and the Poincaré unfolding and Mellin factor. Numerically, Theorem 6.7 agrees to about 4×10⁻⁵ at X = 0.5, 2, 7 for a bump profile, and W(r) to ten digits. The one-place reduction of the normalized formula reproduces Kuznetsov's classical formula (level 3 for the classical statement).

**Main points.**
1. The normalized formula with the spectral test on both sides is never stated; it should be the main theorem.
2. The Galois-twisted identity is the untwisted one at the conjugate frequency; say so.
3. The pointwise spectral expansion (4.2) needs a reference, and the two-place arguments for non-separable profiles in (6.2) and (6.7) need to be written out.
4. Smaller gaps: the Weil-type bound needs a source or sketch; the diagonal-coset unfolding should say which variable unfolds; 𝒵_{p,I1,I2} is undefined; the proof of Lemma 6.2 is muddled; total positivity should be stated in the introduction; power-seed formulas should be labeled formal.
5. Readability: overloaded symbols (ν, A, v, t, q, u, L, X, δ, ε/ϵ), telegraphic proofs, dangling sentences, a degenerate twisted example, and 1990-error commentary left in the body.
6. Style guide: background not a section and thinner than the glossary; Sections 6–7 lack examples; error commentary belongs in the log; glossary entries point to other entries; D ≡ 2, 3 (mod 4) unexplained.

All points are addressed in Draft 5; see revision_log.tex, Section 1.

## Claude's referee report on Draft 7, Sections 9–10 (2026-12-06)

Recommendation: rewrite Section 9.1 rather than patch it. Its calculations are mostly correct (gamma-factor and Rankin–Selberg forced zeros, scattering coefficient and its completion, pole locations), but:

1. The example r₁ = i/4 (λ = 3/16) is impossible: Gelbart–Jacquet give λ > 3/16, and Blomer–Brumley give σ ≤ 7/64 over any number field.
2. The known bounds toward the Ramanujan–Selberg conjecture are missing.
3. The section never says where exceptional parameters sit in Theorem 1.1 (weight 1/cos πσ), what positivity of h requires there, or why mixed parameters obstruct the applications.
4. It says the forced zeros "do not contradict" GRH, but omits the converse: GRH for the finite Rankin–Selberg L-function, together with Gelbart–Jacquet, excludes exceptional parameters.
5. The parity hypothesis is essential for the standard-L forced zero, not a simplification; the Rankin–Selberg argument needs none.
6. The zero-free-region bound is vacuous, since zero-free regions near Re w = 1 cannot reach 2σ ≤ 7/32.
7. It misses that the scattering coefficient has no poles in Re s > 1/2 except s = 1, so there is no residual exceptional spectrum, and that the scattering coefficient enters the Selberg trace formula but not Theorem 1.1.
8. It omits the Linnik–Selberg conjecture, and the structure and hedging obscure the content.

All points are addressed in Draft 8; see revision_log.tex, Section 1.
