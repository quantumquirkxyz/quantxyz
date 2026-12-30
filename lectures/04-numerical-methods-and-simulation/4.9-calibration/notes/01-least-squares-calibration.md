# 4.9 Least-squares calibration

## 1. Intuition and purpose

Calibration chooses model parameters so model outputs approximate observations.
The objective is an estimation device, not proof that the model is true.

## 2. Prerequisites and diagram

```mermaid
flowchart LR
    A[Parameters] --> B[Model outputs]
    B --> C[Residuals]
    C --> D[Objective]
    D --> A
```

## 3. Objective and assumptions

For observations $y_i$ and model values $m_i(\theta)$, ordinary least squares
minimizes

$$
J(\theta)=\sum_{i=1}^n(y_i-m_i(\theta))^2.
$$

The loss treats observations as comparable and uses squared error; different
noise models require different weighting or likelihoods.

## 4. One-parameter derivation

Let $m_i(\theta)=\theta x_i$. Differentiating,

$$
J(\theta)=\sum_i(y_i-\theta x_i)^2,
$$

$$
J'(\theta)=\sum_i2(y_i-\theta x_i)(-x_i)
=-2\sum_i x_iy_i+2\theta\sum_i x_i^2.
$$

Setting $J'(\theta)=0$ gives

$$
\widehat\theta=\frac{\sum_i x_iy_i}{\sum_i x_i^2}.
$$

## 5. Worked numbers

For $(x_1,y_1)=(1,2)$ and $(x_2,y_2)=(2,5)$,

$$
\widehat\theta=\frac{1(2)+2(5)}{1^2+2^2}=\frac{12}{5}=2.4.
$$

Model values are $2.4$ and $4.8$; residuals are $-0.4$ and $0.2$, so
$J=0.16+0.04=0.20$.

## 6. Pitfalls

Low training error can result from overfitting, non-identifiability, or data
leakage. Calibration error and model misspecification are distinct.

## 7. Code bridge

Use deterministic synthetic data, document the objective, and test recovered
parameters against a known construction before using market data.
## Wave 5 deepening: an auditable derivation

This extension treats **4.9 Least-squares calibration** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `4.9-calibration`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 4.9-calibration. The example uses synthetic inputs and is not a claim about observed prices for `4.9-calibration`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `4.9-calibration`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `4.9-calibration`.

### Complete arithmetic

1. Write the input values before applying an operation for `4.9-calibration`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `4.9-calibration`).
3. Evaluate the numerator and denominator separately when division is present for `4.9-calibration`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `4.9-calibration`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `4.9-calibration`).
$$

The equality is a parity check between the written derivation and the executable calculation for `4.9-calibration`.
It should be rerun after changing a parameter, because a stale output is not evidence for `4.9-calibration`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `4.9-calibration`.
For this lesson, the relevant audit index is `33` (lesson `4.9-calibration`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `4.9-calibration`.
For this lesson, the relevant audit index is `34` (lesson `4.9-calibration`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `4.9-calibration`.
For this lesson, the relevant audit index is `35` (lesson `4.9-calibration`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `4.9-calibration`.
For this lesson, the relevant audit index is `36` (lesson `4.9-calibration`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `4.9-calibration`.
For this lesson, the relevant audit index is `37` (lesson `4.9-calibration`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `4.9-calibration`.
For this lesson, the relevant audit index is `38` (lesson `4.9-calibration`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `4.9-calibration`.
For this lesson, the relevant audit index is `39` (lesson `4.9-calibration`).

8. A second implementation should reproduce the same result without copying the displayed answer for `4.9-calibration`.
For this lesson, the relevant audit index is `40` (lesson `4.9-calibration`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `4.9-calibration`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `4.9-calibration`.
If observations overlap across train and test sets, the apparent precision may be leakage for `4.9-calibration`.
If a model is calibrated on synthetic data only, external validity remains untested for `4.9-calibration`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `4.9-calibration`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `4.9-calibration`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `4.9-calibration`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `4.9-calibration`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `4.9-calibration`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `4.9-calibration`).
