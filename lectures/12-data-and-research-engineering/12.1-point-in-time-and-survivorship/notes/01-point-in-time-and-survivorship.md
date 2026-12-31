# 12.1 Point-in-time schemas and survivorship

## Research question

Can a feature be used at decision time without importing information that was published later?
The falsifiable hypothesis is that a point-in-time join produces no larger an in-sample signal than an as-of-violating join once both are evaluated on the same dates.

## Event-time model

Represent each observation as `(entity, observation_time, publication_time, value, revision_id)`.
`observation_time` says what period the value describes; `publication_time` says when a researcher could know it.
For a decision at time $t$, the admissible set is

$$
\mathcal{I}_t=\{i: \text{entity}_i=e,\ \text{publication\_time}_i\leq t\}.
$$

The latest admissible revision is selected by maximum publication time, then maximum revision identifier.
This tie-break is part of the data contract, not an implementation detail.
An as-of join must use the decision timestamp, never the observation timestamp alone.

## Concrete example

Suppose the decision is made at 2024-02-01 09:30 UTC.
The January revenue observation is 100, first published on 2024-02-05, and revised to 104 on 2024-02-20.
Neither value is admissible on February 1, so the correct feature is missing or the latest prior release.
If a December release of 96 was published on 2024-01-10, the feature is 96.
Using 100 creates look-ahead leakage even though the observation month is historical.

## Survivorship

The investable universe is also time-indexed: membership must be reconstructed as known at each date.
Deleting a delisted ticker before computing returns conditions the sample on survival.
The correct return panel includes delisted instruments through their last observable price or corporate action.
Corporate actions require a clear distinction between raw prices, split-adjusted prices, and total-return series.
Ticker changes need a stable security identifier so an identifier is not mistaken for an economic entity.

## Provenance contract

Each release should record source URI, vendor dataset name, retrieval timestamp, timezone, schema version, and file digest.
The manifest also records the query window, filters, adjustment policy, and missing-value policy.
Store revisions rather than overwriting them; a current value is not a historical value.
Keep a release calendar that can answer when each field became visible.
A test fixture should contain one late publication, one revision, one delisting, and one ticker change.

## Calculation: leakage rate

For $N$ rows, define the violation indicator $L_i=1\{p_i>t_i\}$.
The leakage rate is $\hat L=N^{-1}\sum_iL_i$.
For publication times after decisions on three rows, with indicators $(0,1,1)$, $\hat L=2/3$.
This is a data-quality metric, not a model-performance metric.
The admissible feature for those two rows must be null or replaced by the preceding release.

## Implementation sketch

```python
rows = rows.sort_values(["entity", "publication_time", "revision_id"])
usable = rows[rows["publication_time"] <= decision_time]
feature = usable.groupby("entity", as_index=False).tail(1)
```

The code must preserve timezone-aware timestamps before comparison.
An equality at the decision instant is allowed only if the venue contract says the release is available then.
Batch jobs should fail closed when a timestamp is absent rather than silently treating it as earliest.

## Diagnostics and failure modes

Compare row counts before and after the as-of filter.
Report entities with no admissible release and the age of the selected release.
Run a negative control using a deliberately future field; it should be rejected.
Compare a survivor-only panel with a historical-universe panel to quantify selection distortion.
Test a known delisting and verify that its final return remains in the panel.
Check that revisions change only dates after their publication timestamp.

## Interpretation

Point-in-time integrity is necessary for a credible backtest but cannot establish causal validity.
The hypothesis is falsified if the cleaned and deliberately leaked joins are indistinguishable under a sensitive leakage test, or if the cleaned pipeline still contains violations.
The example uses synthetic timestamps; a live study must cite the vendor release policy and archive identifiers.

## Competence check

Build the four-row fixture described above, calculate $\hat L$, and explain which release is selected at each decision time.
Then state whether a restated macro series can be used for a historical forecast and justify the answer from publication time.

## Sources

See [references](../../references.md), the companion worked problem, and the repository data contract.

## Assumptions and audit record
The fixture assumes UTC timestamps and stable security identifiers.
Publication events are immutable once archived.
The release calendar is available independently of the feature table.
The audit stores decision time, selected revision, and excluded revisions.
The first invariant is \(publication_time <= decision_time\).
The second invariant is one selected revision per entity and feature.
The third invariant is that an absent release remains missing.
The fourth invariant is that a delisted asset is not silently dropped.
The fifth invariant is that corporate-action adjustment is declared.
The sixth invariant is timezone normalization before comparison.
The seventh invariant maps ticker aliases to stable identifiers.
The eighth invariant prevents revision publication times from moving backward.
The ninth invariant covers the release-calendar digest.
The tenth invariant includes a deliberately late release in tests.
These checks make the warning executable.
The leakage rate is recomputed after schema migration.
The migration report compares row counts and selected revision ids.
Any unexplained change blocks training.
The research log records the blocker and remediation owner.
The model card links limitations to this audit.
The capstone inherits the same information boundary.
The test also records a delisting return.
The test also records a ticker alias.
The test also records a missing release.
The test also records a revision tie.
The tie-break is part of the manifest.
The acceptance report exposes every excluded future row.
No current vendor snapshot is used as historical truth.
This is a data contract rather than a performance claim.
The release calendar itself is versioned.
The feature builder records the calendar revision.
A revised release cannot alter a prior replay.
The audit distinguishes unavailable from genuinely missing values.
The universe builder records entry and exit dates.
Delisting proceeds are included under the declared convention.
Ticker changes are resolved before joins.
Adjusted and unadjusted prices are never mixed in one column.
The unit test checks a split event explicitly.
The test checks a delisting explicitly.
The test checks a release arriving after the decision.
The test checks a revision arriving before the decision.
The test checks two simultaneous releases and the documented tie-break.
The leakage report shows counts by entity and date.
The capstone consumes the report as a release gate.
This prevents a correct formula from operating on an impossible information set.
The provenance record identifies the source archive.
The replay record identifies the code revision.
The model card identifies the coverage boundary.
All three identifiers are required for publication.
The audit output is retained with the run.
The reviewer can trace each feature to a release.
This is the required provenance chain.
The release identifier is cited in the final report.
The join policy is cited beside the feature definition.
The historical universe is cited beside the return panel.
The reviewer can reproduce the exclusion count.
No hidden current-state lookup remains.
The historical sample is explicitly reconstructable.
