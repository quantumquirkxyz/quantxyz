# Model cards, publication, and scholarly traceability

## 1. Model card minimum

A model card should state:

- model name and version;
- intended use;
- prohibited or unsupported uses;
- training and evaluation data;
- target definition and units;
- features and information boundary;
- assumptions;
- metrics and baselines;
- subgroup or regime analysis when relevant;
- limitations and known failure modes;
- monitoring and rollback expectations;
- authorship and review status.

A model card is not a marketing summary. It is a structured risk disclosure.

## 2. Figure traceability

Every published figure should map to:

\[
\text{figure}\rightarrow\text{script/notebook}\rightarrow\text{configuration}\rightarrow\text{data manifest}\rightarrow\text{source revision}.
\]

A reader should be able to identify which computation produced the displayed object.

## 3. Tables and uncertainty

A table should state:

- estimator definition;
- sample size;
- units;
- interval or standard-error convention;
- missing-value policy;
- selection procedure;
- whether the result was pre-specified.

A more precise decimal display does not imply more accurate knowledge.

## 4. Software and data citation

Cite the software version and the data source. Preserve the official URL, version, access date, license, and persistent identifier where available. Do not redistribute copyrighted Drive materials or commercial books; store bibliographic metadata and lawful links instead.

## 5. Publication claims

Use claim levels:

- **mechanical claim**: the code implements an equation;
- **synthetic claim**: the code behaves as expected on generated data;
- **empirical claim**: a specified dataset supports a result under a protocol;
- **deployment claim**: an operational system satisfies additional production controls.

Do not promote a synthetic or empirical result into a deployment claim without new evidence.
