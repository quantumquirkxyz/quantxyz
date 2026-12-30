# GARCH volatility and cointegration pairs

**Level:** Intermediate  
**Curriculum bridge:** Domain 08

## Objective

Simulate volatility clustering and inspect a spread z-score workflow.

## Research protocol

State a hypothesis, use the provided seed, compare a baseline, include costs or explain their omission, and report one falsification condition. The central contract is derived in math-walkthrough.md.

## Software walkthrough

src/project.py imports production APIs instead of copying formulas. The test protects a boundary or invariant. The notebook plots the synthetic result and asserts finiteness.

## Limitations

This is a deterministic educational slice, not a live-data or profitability claim.

## Extensions / How to Make It Your Own

- Replace synthetic input with a point-in-time dataset and preserve its manifest.
- Add transaction costs and report sensitivity.
- Write a negative test for an invalid unit or domain input.
- Compare two estimators with a predeclared out-of-sample metric.

## Reproduction

~~~bash
python -m pytest projects/intermediate-garch-vol-and-cointegration-pairs/tests -q
~~~

## Failure modes

Look-ahead bias, unit mismatch, unstable parameters, and interpreting a simulation as a live edge are reasons to reject a conclusion.
