# Phase 1 LaTeX derivations

This directory contains a standalone mathematical note for Monte Carlo error and the central limit theorem, bootstrap uncertainty, and numerical conditioning.

The document is derivational. It contains no fabricated numerical results or empirical market claims. Numerical values must come from declared repository experiments with recorded configuration, seed, and provenance.

## Build

From the repository root:

```bash
cd papers/latex/phase-01
latexmk -pdf -interaction=nonstopmode -halt-on-error phase-01-foundations.tex
```

Fallback:

```bash
pdflatex -interaction=nonstopmode -halt-on-error phase-01-foundations.tex
pdflatex -interaction=nonstopmode -halt-on-error phase-01-foundations.tex
```

Generated auxiliary files and PDFs should not be committed unless the publication workflow explicitly requires them.

## Scope

- Monte Carlo estimators, variance, iid CLT, standard error, and confidence intervals.
- Bootstrap resampling, standard-error estimation, percentile intervals, and assumptions.
- Condition numbers, perturbation bounds, and conditioning versus algorithmic stability.
- Separation of mathematical statements, modelling assumptions, and finite-sample diagnostics.

The executable implementation is under `src/quantxyz` and `projects/phase-01-foundations`.
