# Revision log — Draft 13 (2026-12-06)

The detailed LaTeX log is [revision_log.tex](revision_log.tex). This Markdown index records the trace-formula workflow stages.

1. Historical sources archived and Carbon's report assessed (Draft 1).
2. Corrected relative identities, explicit cusp normalization, and conditional integrated formula (Draft 1).
3. Cutoff removal and spherical Bessel-transform derivation for the stated positive test class (Draft 2).
4. Style and typesetting revision (Draft 3): replaced all three mathscr commands with mathcal, added font fallback, applied the attached style guide, revised the structure and bibliography, separated the revision log, and retained stable theorem labels. No new mathematical theorem.
5. PDF compilation: the new preamble and symbol passed a local pdfLaTeX smoke test. Full-file validation is delegated to the repository build workflow; see its actual status before treating this as complete.

Outstanding work: precise source and normalization concordance, independent referee review of the new arguments, broader admissible tests, asymptotic estimates, Galois symmetry and base change. The existing repository documents are CC BY 4.0; the publisher's rights to the historical article were not independently verified. No new historical material was posted.


Draft 4: Retitled the manuscript at the author's request; expanded the alphabetical glossary from 15 to 63 entries, with explicit formulas, examples, and cross-references; rewrote the introduction, applications, and acknowledgments for human readers. The mathematical results and labels are unchanged. Draft 3's full PDF build succeeded. Draft 4's build also succeeded.

Draft 5: Claude refereed Draft 4 (no mathematical errors found; rederivation plus numerical checks) and, at the author's request, made the edits. New Theorem 1.1 states the normalized sum formula with the spectral test on both sides; new Lemmas 2.3, 2.4, 6.2, 7.6 and Proposition 6.4 write out steps earlier drafts asserted; Section 2 became a Background section; Draft 4's Section 6 was split into Sections 6 and 7; examples were added to every section; error commentary was moved to the log. Labels are stable; the concordance is in revision_log.tex. Open: Remarks 2026.1–2026.3.

Draft 6: At David Joyner's request, added ChatGPT and Claude to the working-draft author line, retained the AI disclosures, and named Theorem 1.1 and equation (1.2) explicitly as the spherical Kuznetsov–Bruggeman formula. No mathematical changes or renumbering.

Draft 7: Added Section 9.1 on exceptional eigenvalues, finite L-function forced zeros, and scattering resonances; derived the Hecke scattering quotient in the paper's normalization; distinguished GRH from Ramanujan–Selberg; audited the glossary and inline definitions. All previous glossary headings retained, with remarks and examples separated from definitions; new L-function terminology added. New arguments use standard cited analytic properties and need independent review. Existing main theorem and proofs unchanged.

Draft 8: Claude refereed Draft 7's Sections 9–10 and, at the author's request, rewrote Section 9 (exceptional parameters in the formula, temperedness and known bounds, forced zeros and the two forms of GRH, Kloosterman sums and mixed parameters, outstanding work). Corrections: the impossible example λ = 3/16, the parity hypothesis, the vacuous zero-free-region bound, and the conductor and citations. The scattering coefficient moved to Section 4.2 with new Proposition 4.4 (no residual exceptional eigenvalues). New Remarks 2026.4–2026.5 mark unchecked sources and heuristics. Concordance in revision_log.tex.

Draft 9: added Sections 9.5–9.8 on the estimates of the 1990 article (Lemma 4.23, Corollary 4.24, Lemma 4.26 and the addendum's gap), with Proposition 9.5 (coefficient bound, proved) and proof plans for the weighted Weyl law and a Kloosterman-sum estimate with exponent 1/4 (heuristic; Remark 2026.6).

Draft 10: Section 8 rewritten so that Poincaré series and Parseval's identity prove the spectral expansion for convolution products (Lemma 8.1, Proposition 8.2; Remark 2026.3 narrowed). Section 9 split into Sections 9 and 10; unitary-dual classification moved to Section 2.3; summary is Section 11.

Draft 11: after Claude's assessment of Carbon's amplifier remarks, Section 9.3 opens with the conclusion that GRH for the finite Rankin–Selberg L-functions excludes every exceptional term; a paragraph after Proposition 10.3 records the Blomer–Brumley bound N(ν)^{7/64+ε} for Hecke eigenforms and why a Hecke amplifier does not improve the proposition; a paragraph after step 5 of Section 10.4 shows exceptional terms are absorbed at exponent 1/6 exactly when σ ≤ 1/12; the introduction and summary state what the Ramanujan–Selberg and Ramanujan–Petersson conjectures would change. No numbering changes.


Draft 12: ChatGPT added two introductory subsections explaining the four terms of (1.2), the absent residual contribution, and the conjectures affecting each term. Distinguished strengthened finite-function GRH from ordinary GRH, qualified the GL(2) passage and the status of the outlined asymptotic estimates, corrected the r=0 Bessel asymptotic wording, and expanded and alphabetized the glossary (80 to 108 entries). No main-formula, theorem or equation numbering changes. Existing labels retained. Full compilation and PDF inspection not performed; existing PDF unchanged. See revision_log.tex for details.


Draft 13: Defined seed at first use and in the glossary (109 entries), explained subgroup invariance and coset summation, and distinguished Eisenstein and translation-invariant Poincaré seeds, including compact-height and power seeds. No equation or theorem numbers changed. PDF not rebuilt.

Companion note, Draft 1 (2026-12-07): `conditional-exponent-1-6.tex`, "Sums of Kloosterman sums over boxes in real quadratic fields". Claude drafted the research plan, the proofs, and the scripts at David Joyner's request. New results, not yet refereed: for boxes with all signs of c and comparable sides, exponent 1/6 if there are no exceptional parameters, and exponent 23/96 from the bound 7/64. Imported results, read directly in BMP03: Theorem 1 (sum formula), (44) (Weil-type bound), and (76) (spectral measure). Not consulted directly: BMP01 (known from BMP03 and from Carbon's transcription of a scan) and the 2009 memoir BM09. Ku81 and BM98 were read through an automated page reader. The main manuscript is unchanged.
