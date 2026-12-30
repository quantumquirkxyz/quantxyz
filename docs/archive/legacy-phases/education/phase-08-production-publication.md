# Phase 8 — Production, Governance and Publication

## Reproducibility chain

A publishable result should identify:

[
(\text{code revision},\text{data manifest},\text{configuration},\text{environment},\text{random seed},\text{outputs}).
]

A configuration hash is useful only if the serialized configuration is canonical and the referenced data/code are immutable or otherwise versioned.

## Monitoring

A monitoring snapshot should separate operational signals (latency, failures, missing data) from statistical signals (drift, calibration, residual behavior) and decision signals (risk limits, exposure, drawdown). Alerts require thresholds, severity, owner and response action. An alert is not proof that a model is wrong; it is a trigger for investigation.

## Model and data cards

A model card records purpose, target, training data, assumptions, validation, limitations, intended use and prohibited use. A data card records provenance, license, schema, time coverage, revisions, missingness, known biases and point-in-time semantics.

## Publication gate

A paper or technical report is not complete until another person can reproduce the stated figures from documented artifacts. Negative results, failed runs, sensitivity analyses and known limitations belong in the record. This repository does not claim a profitable strategy merely because an implementation or educational example passes tests.

## Incident exercise

Simulate an input-data outage, a stale quote stream and a breached risk limit. For each, record detection, automatic containment, human decision, recovery and post-incident change. Do not connect the exercise to live trading.
