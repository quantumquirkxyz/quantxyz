# 7.1 Bond price, duration, and convexity

## Intuition

A fixed-coupon bond is a list of future cash flows. Its price is the present
value of those cash flows. Duration measures first-order sensitivity to yield;
convexity measures the leading curvature correction.

## Definitions and assumptions

For cash flow $CF_t$ at time $t$ and continuously compounded yield $y$,

$$P(y)=\sum_{t=1}^{n}CF_t e^{-yt}.$$

We assume annual periods, no default, no tax, and a flat continuously
compounded curve.

## Derivation

Differentiate term by term:

$$
\frac{dP}{dy}=\sum_{t=1}^{n}(-t)CF_t e^{-yt}.
$$

Divide by $P$ and define Macaulay duration

$$D_M=\frac{\sum_t tCF_te^{-yt}}{P}.
$$

Then $dP/dy=-PD_M$. The second derivative is

$$
\frac{d^2P}{dy^2}=\sum_t t^2CF_te^{-yt},
$$

which gives convexity $K=P^{-1}d^2P/dy^2$ and the approximation

$$
\Delta P\approx-PD_M\Delta y+\frac12PK(\Delta y)^2.
$$

## Worked numbers

Take a two-year bond with $CF_1=5$, $CF_2=105$, and $y=0.04$.

$$
PV_1=5e^{-0.04}=4.803947,
\qquad PV_2=105e^{-0.08}=96.927217,
$$

so $P=101.731164$. The duration numerator is

$$
1(4.803947)+2(96.927217)=198.658381,
$$

and $D_M=198.658381/101.731164=1.952778$. A yield increase of
$\Delta y=0.001$ predicts $\Delta P\approx-0.1986$ before the convexity
correction.

## Pitfalls and bridge

Duration depends on the cash-flow and discount convention. DV01 is a money
sensitivity, not a percentage sensitivity. The notebook recomputes the cash
flows and compares the approximation with exact repricing.
## Wave 5 deepening: an auditable derivation

This extension treats **7.1 Bond price, duration, and convexity** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `07-fixed-income-rates-and-credit`.

### Intuition and scope

The quantity `duration` represents cash-flow-time weighted duration. The example uses synthetic inputs and is not a claim about observed prices for `07-fixed-income-rates-and-credit`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `07-fixed-income-rates-and-credit`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `07-fixed-income-rates-and-credit`.

### Complete arithmetic

1. Write the input values before applying an operation for `07-fixed-income-rates-and-credit`.
2. Substitute into the definition: `duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0)` (lesson `07-fixed-income-rates-and-credit`).
3. Evaluate the numerator and denominator separately when division is present for `07-fixed-income-rates-and-credit`.
4. The resulting value is `1.9807692307692308`.
5. Compare the sign with the economic interpretation and record the units for `07-fixed-income-rates-and-credit`.

In mathematical notation, the same operation is

$$
duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0) = 1.9807692307692308 (lesson `07-fixed-income-rates-and-credit`).
$$

The equality is a parity check between the written derivation and the executable calculation for `07-fixed-income-rates-and-credit`.
It should be rerun after changing a parameter, because a stale output is not evidence for `07-fixed-income-rates-and-credit`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `14` (lesson `07-fixed-income-rates-and-credit`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `15` (lesson `07-fixed-income-rates-and-credit`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `16` (lesson `07-fixed-income-rates-and-credit`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `17` (lesson `07-fixed-income-rates-and-credit`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `18` (lesson `07-fixed-income-rates-and-credit`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `19` (lesson `07-fixed-income-rates-and-credit`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `20` (lesson `07-fixed-income-rates-and-credit`).

8. A second implementation should reproduce the same result without copying the displayed answer for `07-fixed-income-rates-and-credit`.
For this lesson, the relevant audit index is `21` (lesson `07-fixed-income-rates-and-credit`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `07-fixed-income-rates-and-credit`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `07-fixed-income-rates-and-credit`.
If observations overlap across train and test sets, the apparent precision may be leakage for `07-fixed-income-rates-and-credit`.
If a model is calibrated on synthetic data only, external validity remains untested for `07-fixed-income-rates-and-credit`.

### Python parity check

```python
duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0) (lesson `07-fixed-income-rates-and-credit`).
expected = 1.9807692307692308
assert abs(duration - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `07-fixed-income-rates-and-credit`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `07-fixed-income-rates-and-credit`).

### Competence check

Recompute `duration` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `07-fixed-income-rates-and-credit`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `07-fixed-income-rates-and-credit`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `07-fixed-income-rates-and-credit`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `07-fixed-income-rates-and-credit`).

## Duration, convexity, and parallel-shift assumptions

For cash flows (C_i) at times (t_i), a continuously compounded yield (y)
gives price

$$
P(y)=\sum_i C_i e^{-yt_i}.
$$

Differentiating term by term yields (P'(y)=-P(y)D_M), where

$$
D_M=\frac{\sum_i t_iC_ie^{-yt_i}}{P(y)}
$$

is Macaulay duration under this convention.  Modified duration is
(D_{\mathrm{mod}}=D_M) for continuous compounding; under periodic compounding
the conversion factor is (1+y/m).  Mixing these conventions produces a
systematic DV01 error even when the cash-flow schedule is correct.

The second derivative gives convexity

$$
\mathcal C=\frac{1}{P(y)}\sum_i t_i^2C_ie^{-yt_i}.
$$

For a small parallel yield change (Delta y), the second-order approximation is

$$
\frac{\Delta P}{P}\approx-D_M\Delta y+\frac12\mathcal C(\Delta y)^2.
$$

The linear duration approximation is directionally correct for small shocks,
but convexity is positive for ordinary nonnegative cash flows and reduces the
absolute loss under a large upward shock relative to the linear estimate.

Key-rate duration is required when the curve moves non-parallel.  It perturbs a
localized node, re-interpolates discount factors, and measures the price change
per unit yield change.  A portfolio matched on aggregate duration can still have
large curve risk when its key-rate profile differs from the liability profile.

An audit must state compounding, day-count convention, settlement date, accrued
interest treatment, and whether the quoted yield is clean or dirty.  DV01 is a
currency sensitivity, not a percentage sensitivity; report its sign, notional,
and shock size.  Reprice with a finite bump and compare the result with the
analytic derivative; disagreement beyond the truncation error signals a curve
or unit-conversion defect.
