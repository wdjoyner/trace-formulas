# On the Kuznetsov–Bruggeman formula for a Hilbert modular surface, revisited

- [Manuscript (Draft 15)](kuznetsov-bruggeman.tex)
- [Detailed revision log](revision_log.tex)
- [Revision workflow and status](revision_log.md)
- [Independent referee assessments](referee-assessment.md)
- Scripts: [kloosterman_check.py](kloosterman_check.py) (exact check of Example 2.6), [local_bessel_numerics.py](local_bessel_numerics.py) (numerical check of Theorem 7.4 and Example 7.5; needs numpy, scipy, mpmath)
- Exponent 1/6: [research plan](plan-exponent-1-6.md) with [exponent_bookkeeping.py](exponent_bookkeeping.py), and the [companion paper with the conditional theorem (Draft 7; ChatGPT refereed Drafts 1 and 3 and performed the Draft 6 style review)](conditional-exponent-1-6.tex) ([PDF](conditional-exponent-1-6.pdf)) with [box_sums_check.py](box_sums_check.py) (numerical illustration; needs numpy)
- [Historical transcription and Carbon report](historical/)

Draft 3 preserves Draft 2's mathematics, fixes the undefined math-script command, and applies the supplied mathematical-paper style guide. The new source uses pdfLaTeX, newtx Times fonts (mathptmx fallback), section-based equation numbers, and a separate revision log. To compile both files locally, run `latexmk -pdf -halt-on-error kuznetsov-bruggeman.tex conditional-exponent-1-6.tex revision_log.tex` in this directory. The repository build workflow builds all three PDFs. The broader admissible test class, comparison with Bruggeman–Miatello, and historical asymptotic estimates remain open.

Draft 4 expands the glossary into an educational reference and improves the exposition without altering the mathematical results.

Draft 5 responds to Claude's referee report on Draft 4. It states the normalized Kuznetsov–Bruggeman formula as Theorem 1.1 and proves it, writes out several convergence steps that Draft 4 only asserted, adds a Background section and worked examples in every section, renames overloaded symbols, and moves the discussion of 1990 errors to the revision log. Three items remain marked as Remark 2026.n: the cited spectral expansion, the Weil-type bound, and the extension to D ≡ 1 (mod 4).

Draft 6 adds ChatGPT (OpenAI) and Claude (Anthropic) as co-authors of the working revision and explicitly identifies equation (1.2) in Theorem 1.1 as the spherical Kuznetsov–Bruggeman formula.

Draft 7 adds an educational subsection on exceptional eigenvalues, L-functions, and scattering resonances, and rewrites the glossary as a definition-only reference. Existing mathematical results remain unchanged.

Draft 8 responds to Claude's referee report on the exceptional-spectrum material. Section 9 is reorganized into five subsections: where exceptional parameters enter the sum formula; temperedness and the Ramanujan–Selberg conjecture (with the known bounds, down to Blomer–Brumley's σ ≤ 7/64); forced zeros of L-functions and the two forms of GRH (GRH for the finite Rankin–Selberg L-functions implies the Ramanujan–Selberg conjecture at the real places); sums of Kloosterman sums and mixed parameters; and outstanding analytic work. The scattering coefficient moved to the new Section 4.2, with a new Proposition 4.4 showing there are no residual exceptional eigenvalues. Draft 7's example λ = 3/16, which known theorems exclude, was replaced.

Draft 9 restates the two estimates of the 1990 article (the mean-square estimate, Lemma 4.23 with Corollary 4.24, and the Kloosterman-sum estimate, Lemma 4.26, whose proof the addendum corrected) and adds proof strategies. It proves the Fourier-coefficient bound |ρ_j(ν)| ≪ N(ν)^{1/4+ε} (now Proposition 10.3), outlines a weighted Weyl law, and outlines a Kloosterman-sum estimate with exponent 1/4 that needs no hypothesis on mixed parameters.

Draft 10 gives Section 8 a role: for convolution-product test functions, the relative coefficient is an inner product of two Poincaré series, and Parseval's identity proves the spectral expansion (Lemma 8.1, Proposition 8.2). For those tests the main theorem then rests on the L² spectral decomposition alone. The former Section 9 is split into Section 9 (exceptional eigenvalues) and Section 10 (the estimates of the 1990 article), and the classification of spherical unitary representations moved to Background (Section 2.3).

Draft 11 says plainly what the conjectures would change. The Ramanujan–Selberg conjecture at the real places, which follows from GRH for the finite Rankin–Selberg L-functions, would remove all exceptional terms from Theorem 1.1 and reduce the 1990 Kloosterman-sum estimate to the conditional form (T₁T₂)^{1/6+ε}, though proving that still needs cancellation along boundary strips. The Ramanujan–Petersson conjecture would improve Proposition 10.3 to N(ν)^ε; the Blomer–Brumley bound already gives N(ν)^{7/64+ε}. A Hecke amplifier does not improve Proposition 10.3.

Draft 15 (and companion Draft 7) add a dated remark: a December 2026 repository claims proofs of the Ramanujan, Selberg and grand Riemann statements for GL(n) over number fields. It is under verification, so every conditional result here stays conditional.
