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
- [Mathematical foundations monograph](latex/01-mathematical-foundations/mathematical-foundations.tex)
- [Stochastic calculus and numerics monograph](latex/03-stochastic-computation/stochastic-calculus-and-numerics.tex)

Historical phase manuscripts are retained only in
`docs/archive/legacy-phases/latex/` and are not part of the active curriculum.

Validate source structure with:

```bash
python tools/validate_latex.py
```

A full PDF build requires a functioning local TeX distribution. The repository stores source files and does not commit generated PDFs by default.
