# Protocols, estimands, and falsification

## Assumptions

The protocol is fixed before evaluation, the estimand is defined independently
of the observed result, and synthetic examples are used when licensed data are
not available. Reproducibility does not by itself establish truth.

## 1. Research question

A research question must identify:

- population or market scope;
- observation unit;
- intervention or predictor;
- outcome;
- horizon;
- information boundary;
- evaluation metric;
- conditions under which the hypothesis would be rejected.

An informal question such as “does this signal work?” is not an estimand.

## 2. Estimand

An estimand is the quantity the study intends to learn. For a forecast model (f_	heta), one possible estimand is the expected test loss:

\[
\mathcal{L}(\theta)=\mathbb{E}\left[(Y_{t+h}-f_\theta(X_t))^2\right].
\]

The empirical estimate on a fixed test set (T) is

\[
\widehat{\mathcal{L}}_T(\theta)
=\frac{1}{|T|}\sum_{t\in T}(Y_{t+h}-f_\theta(X_t))^2.
\]

The expectation is theoretical; the empirical value is sample-dependent.

## 3. Falsification

A protocol should specify failure before results are seen. Examples:

- the model does not beat the naive baseline on the untouched test set;
- performance disappears under a plausible cost range;
- results are not stable across declared subperiods;
- a leakage audit cannot certify the information boundary;
- independent reproduction cannot regenerate the reported table.

A failed hypothesis is a useful research outcome. It should not be silently removed from the record.

## 4. Protocol order

1. Define target and units.
2. Freeze data-selection rules.
3. Choose validation splits.
4. Declare model family and tuning budget.
5. Declare metrics and cost model.
6. Declare robustness and stress tests.
7. Execute without changing the protocol in response to results.
8. Record deviations as amendments.

## 5. Research versus deployment

A research artifact may be deterministic and complete while still being unsuitable for production. Deployment requires operational controls, security review, monitoring, rollback, access management, and legal/compliance analysis.
