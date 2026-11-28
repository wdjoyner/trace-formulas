# Direct comparison of SL(2) with its metaplectic cover

A manuscript by David Joyner and Claude (Anthropic), revised in November 2026 from the 1995 book manuscript *Multiplicity one for SL(2)*.

**The question.** By the work of Weil, Shimura and Waldspurger, genuine cuspidal automorphic representations of the 2-fold metaplectic cover of SL(2, 𝔸) correspond to cuspidal automorphic representations of PGL(2, 𝔸). The cover lies over SL(2), so its orbital integrals can be compared with those of SL(2) directly. Does that give a correspondence with SL(2) itself? If not, why not, and how far off is it?

**The answer in this draft.**

- Locally, on the split torus, the direct comparison works: characters, Fourier transforms, traces of principal series, and the spherical Hecke algebras match (odd residual characteristic and the real field).
- Globally it is wrong: no genuine cuspidal representation corresponds to a given cuspidal representation of SL(2, 𝔸) under this matching at almost all places (Theorem 5.16).
- It is off by a square. The direct comparison matches unramified parameters up to sign; the Shimura–Waldspurger correspondence followed by restriction from PGL(2) squares them. Section 5.4 traces this through the trace formula: the torus terms match, and the intertwining operators, the residual spectrum and the cuspidal spectrum do not.
- The 1995 strategy of deducing multiplicity one for SL(2) from Waldspurger's theorem by this comparison therefore cannot work (Proposition 5.10, Corollary 5.17). Multiplicity one for SL(2) is a theorem of Ramakrishnan (Ann. of Math. 152, 2000).

- Read through the trace formula of the cover (Chapter 6, new in Draft 7, based on the companion text [`sl2bar-trace`](../sl2bar-trace/)): the factor in the matching on the torus is the function Δ_ψ that defines stable conjugacy on the cover; the direct comparison is the known lifting to PGL(2) with the tori identified in the wrong way; and on the elliptic set it fails at the elements close to −1, where the unit elements of the Hecke algebras have their stable and κ-orbital integrals interchanged (Proposition 6.7).

**Status.** Current manuscript: **Draft 8 (November 28, 2026)**. Draft 8 responds to Carbon's referee report on Draft 7: the statements carried over from the 1995 manuscript without proof are replaced by proved statements about why they fail (Propositions 4.3.11 and A.4.2, Remark 2026.6), the history of errors moved to `revision_log.md`, and theorems are now numbered within sections (see `revised/concordance_draft7-to-draft8.md`). Draft 7 (November 26, 2026): Claude added Chapter 6, the running example of Section 1.7 (k = ℚ, S = {∞, 2}, the same as in `sl2bar-trace`), and cross-references to the companion text. Chapter 6 has not been refereed. Draft 6 (November 23, 2026) was revised by ChatGPT (OpenAI) from Draft 5 in response to Carbon's (Gemini's) referee report. The core global noncorrespondence theorem (Theorem 5.16) and Section 5.4 originated in Claude's revision and have not been independently checked by a specialist. Draft 6 repairs local cocycle and Gaussian-phase conventions, clarifies the global splitting and orbital-integral normalization, and explicitly qualifies the remaining formal Weil-character calculation. Unverified statements remain marked "Remark 2026.n" in the text.

## Layout

```
mult-one/
├── revised/
│   ├── direct-comparison-SL2.tex, .pdf    the manuscript (Draft 8)
│   ├── referee-report_draft7_carbon.md     Carbon's report on Draft 7
│   ├── concordance_draft7-to-draft8.md     old and new numbers of labeled statements
│   ├── referee-report_draft5_carbon.md     Carbon's report on Draft 5
│   ├── direct-comparison-SL2_draft6_revision-notes.md
│   ├── direct-comparison-SL2_draft5-to-draft6.patch
│   ├── referee-report_draft3.tex, .pdf    Claude's referee report on Draft 3
│   └── referee-report_draft1.md           referee report on Draft 1
├── scripts/
│   ├── local_formulas_check.py            exact checks of local formulas
│   └── referee_check.py                   cocycle checks, and the counterexample of Remark A.2
├── revision_log.md                        stages, AI usage, every change, open items
└── README.md
```

Earlier drafts are not kept in this directory. The revision log describes them.

## Building

In `revised/`, run `pdflatex direct-comparison-SL2.tex` three times. The bibliography is inline, so there is no BibTeX run. The document uses 12pt Times (`newtxtext`/`newtxmath` when installed, otherwise `mathptmx`), letter paper, and has 101 pages. The compiled PDF is committed beside the source.

The checks: `python3 scripts/local_formulas_check.py` (needs SymPy) and `python3 scripts/referee_check.py`, or `python3 run_checks.py` from the repository root.

## Open items

- Verify the conditional real and nonarchimedean Weil-character kernel formulas and reconcile their phase/normalization with Adams's conventions. The companion text proves the kernel formula and the character of r₊ − r₋ for Kubota's cocycle (`sl2bar-trace`, Lemma 7.4 and Proposition 7.5); what remains is to match the normalizations of the two texts (Section 6.1, item 6).
- Have Chapter 6 refereed, together with Chapter 8 of `sl2bar-trace`.
- Is there a matching on the elliptic set that exchanges stable and κ-orbital integrals (Section 5.7, open question 6)?

- Have a specialist check Theorem 5.16 and Section 5.4 against Waldspurger, Gelbart–Jacquet and Jacquet–Shalika.
- Is there a comparison of trace formulas built on the squaring correspondence, and what does it say about SL(2)?
- Do the direct matchings have a representation-theoretic meaning beyond the local identities?
- Bibliography: the volume of [J1], and several entries corrected from memory (see `revision_log.md`).

## License

Text and LaTeX sources are CC BY 4.0, and the scripts are MIT (see the top-level [LICENSE](../LICENSE)).
