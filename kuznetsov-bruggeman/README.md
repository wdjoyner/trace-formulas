# Kuznetsov–Bruggeman formula: corrected and expanded version

- [Manuscript (Draft 3)](kuznetsov-bruggeman.tex)
- [Detailed revision log](revision_log.tex)
- [Revision workflow and status](revision_log.md)
- [Independent referee assessment](referee-assessment.md)
- [Historical transcription and Carbon report](historical/)

Draft 3 preserves Draft 2's mathematics, fixes the undefined math-script command, and applies the supplied mathematical-paper style guide. The new source uses pdfLaTeX, newtx Times fonts (mathptmx fallback), section-based equation numbers, and a separate revision log. To compile both files locally, run `latexmk -pdf -halt-on-error kuznetsov-bruggeman.tex revision_log.tex` in this directory. The repository build workflow checks both PDFs. The broader admissible test class, comparison with Bruggeman–Miatello, and historical asymptotic estimates remain open.
