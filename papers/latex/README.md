# Mathematical derivation layer

This directory contains publication-oriented LaTeX notes aligned with the executable
notebooks and research protocols.

## Phase notes

| Phase | Scope | Source |
|---|---|---|
| Phase 1 | Monte Carlo CLT/error, bootstrap, and numerical conditioning | [phase-01](phase-01/phase-01-foundations.tex) |
| Phase 2 | GBM Itô solution, Euler/Milstein, finite-difference Black--Scholes, and variance reduction | [phase-02](phase-02/phase-02-stochastic-computation.tex) |

Each phase directory includes its own build instructions. These notes contain derivations
and assumptions, not fabricated numerical outputs. Generated results must be linked to
their experiment configuration, seed, data provenance, and validation record.

The LaTeX layer complements—not replaces—the tested Python implementation, notebooks,
research protocols, and phase-gate evidence.