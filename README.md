# trace-formulas

Trace formulas — local (p-adic), finite-group, and related — written up in LaTeX, with every explicit formula backed by a short script that checks it.

Maintained by David Joyner. Parts of this repository were prepared with the help of Claude (Anthropic); this is noted in each document where it applies.

## Contents

| Directory | What it is | Status |
|---|---|---|
| [`local-trace/`](local-trace/) | *Simple local trace formulas for unramified p-adic groups* (D. Joyner; Pacific J. Math. 154 (1992) 103–129; corrected version 1997) and its 2026 revision | Revision in progress |
| [`local-trace/original-1997/`](local-trace/original-1997/) | The 1997 version: scan, literal LaTeX transcription, errata log, referee report | Complete |
| [`local-trace/examples/pgl2/`](local-trace/examples/pgl2/) | Worked example for PGL(2): closed forms for the spectral distribution I(χ,γ) for every elliptic type, verified on the Bruhat–Tits tree | Complete, verified (q = 3) |
| [`local-trace/examples/sl2/`](local-trace/examples/sl2/) | SL(2) check: the spectral measure has an atom at the quadratic unramified character | Complete, verified (q = 3) |
| [`local-trace/examples/rank2/`](local-trace/examples/rank2/) | Exact check of the Brion vertex decomposition (Lemma 3.5A) for SL(3) and PGL(3) | Complete |
| [`local-trace/examples/pgl3/`](local-trace/examples/pgl3/) | PGL(3) on the Bruhat–Tits building: closed form for I(χ,γ) (γ of depth 0), the spectral identity with no singular part, and Hypothesis (R) failing | Complete, verified (q = 2, 3) |
| [`local-trace/paper/`](local-trace/paper/) | The revised, corrected and updated paper (PGL(2)/SL(2) examples, PGL(3) appendix, Route B sketch, glossary, literature review before/after 1997) | First complete draft (Nov. 2026) |
| [`local-trace/arthur/`](local-trace/arthur/) | Short guide: deriving the main identity from Arthur's local trace formula ("Route B") | Companion paper, Draft 5 (Nov. 2026): a working draft, normalizations not yet checked |
| [`sl2bar-trace/`](sl2bar-trace/) | *A hitch-hiker's guide to the metaplectic trace formula for SL(2)* (D. Joyner, 1995/2002) with chapters of the 1997 book manuscript, and its 2026 revision for the 2-fold cover | Draft 3 (Nov. 26, 2026), in book format: Chapters 1–7 (introduction, foundations, rank 0, geometric side, spectral side, invariant form, stable(r) form) drafted and checked; new Chapter 8 compares the result with SL(2) and with `mult-one` (not refereed) |
| [`sl2bar-characters/`](sl2bar-characters/) | *Two-orbit unramified elliptic character relations for depth-zero representations of metaplectic covers of SL(2)*: odd-degree tame covers (not the 2-fold cover of `sl2bar-trace/`), reconstructed in 2026 from unfinished notes of about 2000. Also holds *Notes on characters of supercuspidal representations of the twofold metaplectic cover of SL(2,F)* (`character_relations_twofold.tex`; D. Joyner, notes of 1996): edge discrepancy of the two compact splittings and elliptic character comparison for the 2-fold cover | Merged paper *Characters of supercuspidal representations of tame metaplectic covers of SL(2,F): a Bruhat–Tits tree approach* (`character_relations_tame_covers.tex`; D. Joyner, Gemini, ChatGPT and Claude): Draft 1 (Nov. 27, 2026; prepared by Claude, checked by `tame_cover_check.py`, not refereed), unites the two papers through a central sign of the cover and covers every degree prime to p. Odd-degree paper: working draft 5 (Nov. 2026); refereed once, pinpoint citations still to be checked. Twofold notes: Draft 2 (Nov. 26, 2026; Sol-ChatGPT's Draft 1 revised by Claude, checked by `twofold_cover_check.py`); Carbon's referee report on Draft 1 incorporated (see `character_relations_twofold_revision_log.tex`) |
| [`sl2bar-unitary-dual/`](sl2bar-unitary-dual/) | *On the unitary dual of SL(2,F)-bar, F p-adic* (D. Joyner, unpublished manuscript, 1999): genuine representations of the covering torus, split orbital integrals, principal-series characters, and a split-torus character identity for n odd or 4 \| n | Draft 3 (Nov. 2026): Sol-ChatGPT's corrected edition, rewritten by Claude to the style guide, refereed once by Sol-ChatGPT, and revised in response; Draft 3 not yet refereed (see `revised/revision-log.pdf`) |
| [`sl2-invariant-distributions/`](sl2-invariant-distributions/) | *A hitch-hiker's guide to invariant distributions on SL(2) over a p-adic field* (D. Joyner, notes of 1994): the ordinary-group companion to the two metaplectic directories, with the 1994 source, its Argon–Gemini revision, the referee report on that revision, and the 2026 expository rewrite | Draft 2 (Nov. 2026): ChatGPT's rewrite with a style-guide pass by Claude; not independently refereed (see its `revision_log.md`) |
| [`sl2bar-invariant-distributions/`](sl2bar-invariant-distributions/) | *A hitch-hiker's guide to genuine invariant distributions on metaplectic covers of SL(2) over a p-adic field* (D. Joyner, unpublished notes 1994): corrected and expanded version that keeps all six original sections, with explicit AI disclosure | Draft 2 of the preservation-first revision (Nov. 24, 2026, 60 pages): covering torus for every residue characteristic, Gindikin–Karpelevich formula from the cocycle, the 1994 conjectures restated with their present status (one case open), the three Paley–Wiener theorems with proved, cited and conditional parts separated; not yet refereed. Replaces the earlier synthesis draft, which is in the git history |
| [`g2stuff/`](g2stuff/) | *On the transfer of Shalika germs for G₂* (D. Joyner, unpublished manuscript, 1994): the 1994 AMS-TeX source, a literal single-file amsart transcription, a referee report, exact checks of the Igusa variety and the endoscopic data, and a corrected edition | Draft 6 of the corrected edition (Nov. 2026; AI-refereed only): biquadratic (X₂) computed under geometric hypotheses; cyclic cubic (X₃) remains conditional; independent shell-sum note and checker added (see its README) |
| [`mult-one/`](mult-one/) | *Direct comparison of SL(2) with its metaplectic cover* (D. Joyner and Claude; revised from the 1995 book manuscript *Multiplicity one for SL(2)*): asks why the cover of SL(2), which corresponds to PGL(2), cannot be compared with SL(2) directly, and how far off the direct comparison is | Draft 8 (Nov. 28, 2026): response to Carbon's report on Draft 7; statements carried over from 1995 without proof are replaced by proofs of why they fail, and theorems are numbered within sections. Draft 7 (Nov. 26, 2026): new Chapter 6 reads the comparison through the trace formula of the cover in `sl2bar-trace` (stable conjugacy, the elliptic terms; not refereed), and a running example. Draft 6 (Nov. 23, 2026): Carbon-refereed local corrections and clearer qualifications of the Weil-character calculations; the split-torus matching still fails globally (off by a square); the main theorem remains unverified by a specialist (see its `revision_log.md`) |
| [`adjoint-lift/`](adjoint-lift/) | *On the twisted adjoint lifting for p-adic PGL(3)* (D. Joyner, ChatGPT and Claude; corrected and expanded from *On twisted orbital integral identities for PGL(3) over a p-adic field*, Canad. J. Math. 42 (1990)): the twisted fundamental lemmas for the unit element, comparing PGL(3) with SL(2) and PGL(2) through fixed vertices in buildings | Draft 3 (Nov. 26, 2026; prepared by Claude): retitled and reorganized, with a running example over Q₃ checked by `scripts/running_example_q3_check.py` and a new description of the fixed vertices in the Levi subcomplex. The historical building lemmas and the transfer-factor sign are not independently verified, and Draft 3 is not refereed (see its revision log) |
| [`finite-trace/`](finite-trace/) | Trace formulas for finite groups: the 1996–2003 notes and their 2026 corrected and expanded version | Notes posted; refereeing of the 2026 corrections pending |
| [`common/`](common/) | Shared notation, glossary and bibliography | Started |

## What is proved, what is checked, what is open

The 1997 paper contains errors and two genuine gaps; see the [referee report](local-trace/original-1997/referee_report_ltf.pdf) and the [errata log](local-trace/original-1997/transcription_log.md). Current state:

- **Proved and numerically verified:** the main identity for G = PGL(2), with explicit I(χ,γ) for all elliptic γ ([worked example](local-trace/examples/pgl2/pgl2_worked_example.pdf); §6.1 of the [revised paper](local-trace/paper/)).
- **Proved for semisimple G** (more generally, anisotropic center): the truncated identity (Theorem 4.5(a)) and the Brion combinatorics (Lemmas 3.5A–C). The vertex decomposition of the truncated kernel (Props. 3.6, 4.2) and the spectral identity under Hypothesis (R) (Theorem 4.5(b)) are proved in rank one, and in rank ≥ 2 they are conditional on a uniform form (C) of Casselman's asymptotics.
- **Corrected:** the 1997 claim that I(χ,γ) is always a rational function. For SL(2) the spectral measure has an atom at the quadratic unramified character, given by the κ-orbital integral (§6.2, [`examples/sl2/`](local-trace/examples/sl2/)). All normalization errors in the errata log are corrected in the revision; see [`CHANGES.md`](local-trace/paper/CHANGES.md).
- **Rank two (PGL(3), numerical):** for an unramified elliptic γ of depth 0, the spectral identity holds with no singular part, but Hypothesis (R) *fails*. So (R) is not necessary, and the paper proposes a weaker hypothesis (R′) (Appendix A, [`examples/pgl3/`](local-trace/examples/pgl3/)).
- **Open (rank ≥ 2):** a proof of (R′) or of Conjecture 4.6 (the shape of the singular part); a proof of the PGL(3) displacement table (Observation A.2); other conjugacy classes.

## Reproducing the checks

Requires Python 3 with NumPy and SymPy (also runs under SageMath's Python).

```
python3 run_checks.py
```

This runs every verification script in the repository (currently PGL(2), SL(2), a rank-two lattice-point check for SL(3)/PGL(3), the PGL(3) building computation, the checks of Chapters 2–8 of the metaplectic double cover of SL(2) in `sl2bar-trace/revised/checks/`, the Kubota-cocycle checks in `sl2bar-unitary-dual/scripts/`, `sl2bar-invariant-distributions/scripts/` `sl2bar-characters/twofold_cover_check.py` and `sl2bar-characters/tame_cover_check.py`, the local-formula checks in `mult-one/scripts/`, and the fixed-vertex enumeration for the running example in `adjoint-lift/scripts/`; under a minute; the PGL(3) and `sl2bar-trace` checks also need SymPy and mpmath).

The scripts in `g2stuff/scripts/` are not run by `run_checks.py`. They need SciPy as well, and one takes about 75 seconds; run them one at a time.

## Building the documents

Each `.tex` file is self-contained and builds with `pdflatex` (or `latexmk -pdf`). Compiled PDFs are committed alongside the sources.

## License

- **Code** (`*.py`, `*.sage`): [MIT](LICENSES/MIT.txt)
- **Text and LaTeX sources and their PDFs** (`*.tex`, `*.md`, `*.pdf`): [CC BY 4.0](LICENSES/CC-BY-4.0.txt)

See [LICENSE](LICENSE) for details. The 1992 published version in Pacific J. Math. is not included; the 1997 scan is the author's own preprint.
