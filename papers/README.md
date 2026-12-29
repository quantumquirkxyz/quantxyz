# Papers and research artifacts

This directory contains literature reviews, research protocols, manuscript drafts, figures, and supplementary material.

Research artifacts must distinguish:

- established results supported by citations;
- modelling assumptions;
- empirical observations;
- heuristics;
- unresolved limitations.

Use the templates in papers/templates/ and link each paper to the project and experiment artifacts that support it.


## Mathematical source layer

- [LaTeX derivation index](latex/README.md)
- [Phase 1 foundations derivations](latex/phase-01/phase-01-foundations.tex)
- [Phase 2 stochastic-computation derivations](latex/phase-02/phase-02-stochastic-computation.tex)

Validate source structure with:

```bash
python tools/validate_latex.py
```

A full PDF build requires a functioning local TeX distribution. The repository stores source files and does not commit generated PDFs by default.
