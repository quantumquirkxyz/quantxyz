# Quant Finance Repository Engineering Guide

## Mission

This repository is a learning and research environment for quantitative finance. Every contribution should connect theory, computation, empirical evidence, and reproducibility.

## Working rules

- State the research question and falsifiable hypothesis before implementing a model.
- Separate educational examples from research evidence and production candidates.
- Never commit credentials, private data, or generated datasets.
- Keep data provenance, units, timezone, frequency, and point-in-time availability explicit.
- Treat transaction costs, slippage, liquidity, capacity, and leakage as first-class concerns.
- Prefer small, reviewable commits. One conceptual change per commit.
- A backtest is not evidence of a live edge until costs, robustness, and multiple-testing risks are addressed.
- Every research artifact must identify assumptions, limitations, and a reproducible execution command.

## Directory conventions

- curriculum/: dependency-ordered learning path and competency checks.
- docs/: repository architecture, standards, and operating procedures.
- src/quantxyz/: reusable Python code.
- notebooks/: exploratory and teaching notebooks; promote stable logic into src/.
- projects/: end-to-end applications with explicit scopes and READMEs.
- papers/: literature reviews, research protocols, drafts, and figures.
- data/README.md: data contracts and provenance; raw data stays out of Git.
- tests/: unit, property, and statistical regression tests.

## Validation

Before opening a pull request, run:

    make quality

If a command cannot be run locally, document the limitation and the expected environment.
