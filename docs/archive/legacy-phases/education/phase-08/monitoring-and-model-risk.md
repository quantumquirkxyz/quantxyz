# Monitoring and model risk

Monitoring is an observation and escalation layer. It is not a trading
strategy, a broker control, or proof that a model is valid.

## 1. Snapshot semantics

`MonitoringSnapshot` contains five values supplied by an external runner:

- `run_id`: the lineage identifier being observed;
- `data_age_seconds`: current time minus the newest usable observation;
- `gross_exposure`: the absolute notional exposure divided by the chosen
  capital denominator;
- `drawdown`: the current loss from the historical equity peak, expressed as a
  non-negative fraction under the repository contract;
- `reconciled`: whether the external position/order reconciliation passed.

For a capital series (V_t), the drawdown used by this contract is

\[
  D_t = 1 - \frac{V_t}{\max_{u\le t}V_u}, \qquad D_t\ge 0.
\]

If a system reports signed drawdown, negative values, or a percentage in the
range 0–100 rather than a fraction in 0–1, it must normalize before creating a
snapshot. The helper does not infer units.

## 2. Alert equations

Given non-negative limits (a_d,a_e,a_D), the pure function emits:

\[
  \texttt{stale\_data} \quad\text{iff}\quad d>a_d,
\]

\[
  \texttt{gross\_exposure\_limit} \quad\text{iff}\quad e>a_e,
\]

\[
  \texttt{drawdown\_limit} \quad\text{iff}\quad D>a_D,
\]

and emits `reconciliation_failure` iff the boolean reconciliation result is
false. Equality is not a breach in the current implementation. That boundary
choice must be documented when limits are configured; a production policy may
choose a different convention, but it must be tested explicitly.

The output is an ordered tuple of codes. It has no side effects: it does not
cancel orders, liquidate positions, page an operator, or change a model state.

## 3. Model-risk review questions

Every model card should answer the following before publication or paper
trading:

1. What decision, if any, may consume the model output?
2. Which population, instrument, venue, and horizon were evaluated?
3. What is the mathematical model, including units and parameter constraints?
4. What data were used, and what point-in-time and survivorship controls apply?
5. Which metrics are primary, which are diagnostic, and which are excluded?
6. What uncertainty intervals or sensitivity analyses accompany the metrics?
7. What conditions invalidate the model or require human review?
8. Which alerts are monitored, at what cadence, and who owns escalation?
9. What is prohibited (for example, live execution without approval)?
10. What evidence supports promotion, and what evidence would falsify the claim?

The model-card concept is grounded in the recommendation that released models
describe intended use and evaluation characteristics, not only a headline
score: [Model Cards for Model Reporting](https://research.google/pubs/model-cards-for-model-reporting/).

## 4. Alert handling contract

For each alert event, record:

```yaml
event_id: <unique event identifier>
run_id: <lineage identifier>
observed_at: <UTC timestamp>
alert_code: stale_data|gross_exposure_limit|drawdown_limit|reconciliation_failure
observed_value: <number or boolean>
threshold: <number or null>
unit: seconds|fraction|boolean
severity: informational|warning|critical
acknowledged_by: <person or service>
resolution: <free text plus linked evidence>
```

Severity is a governance decision; it is not assigned by `monitoring_alerts`.
The repository therefore avoids implying that the same threshold is suitable
for every asset, strategy, venue, or research stage.

## 5. External dependencies and blockers

The current repository supplies deterministic alert evaluation and tests. It
does not supply:

- a trusted clock or market-data feed;
- a position and order source of truth;
- a paging/notification system;
- a model registry or approval database;
- a production risk limit service;
- calibration evidence for any threshold.

NIST's AI RMF guidance treats post-deployment monitoring, incident response,
recovery, and change management as lifecycle controls rather than as a single
metric. See the [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/).
Those controls remain external integration work for `quantxyz`.
