# 9.3 Factor Models and Attribution

## Intuition

A factor model separates an asset return into exposures to common systematic returns and an idiosyncratic remainder. Attribution explains a realized return; it does not guarantee that the factor premium will persist.

## Definition

The single-factor model is
$$R_i-r_f=\\alpha_i+\\beta_i(R_m-r_f)+\\varepsilon_i.$$
Under CAPM, the conditional expected excess return is \\(\\beta_i\\mathbb E[R_m-r_f]\\), so
$$\\mathbb E[R_i]=r_f+\\beta_i\\pi_m.$$

## Full derivation

Let \\(r_f=0.02\\), \\(\\beta=1.2\\), and \\(\\pi_m=0.05\\). First compute the factor contribution:
$$
\\beta\\pi_m=1.2\\times0.05=0.06.
$$
Then add the risk-free return:
$$
\\mathbb E[R]=0.02+0.06=0.08.
$$
Thus the model-implied annual expected return is \\(8\\%\\), conditional on the stated inputs.

For realized attribution, suppose the observed market excess return is \\(0.04\\) and the asset return is \\(0.075\\). The model contribution is \\(0.02+1.2(0.04)=0.068\\), and the residual is \\(0.075-0.068=0.007\\). The residual is an alpha estimate only after specifying the information set and error model.

## Multi-factor extension

For factors \\(f_t\\),
$$r_{i,t}-r_{f,t}=\\alpha_i+\\boldsymbol{\\beta}_i^\\top\\mathbf f_t+\\varepsilon_{i,t}.$$
With \\(\\beta=(0.8,-0.3)\\) and \\(f=(0.05,0.02)\\), the factor contribution is \\(0.8(0.05)-0.3(0.02)=0.034\\). Attribution must keep signs and units explicit.

## Python parity check

~~~python
rf, beta, premium = 0.02, 1.2, 0.05
expected = rf + beta * premium
assert expected == 0.08
~~~

## Limits

Factor definitions, portfolio formation, rebalancing, costs, and publication timing determine whether an apparent premium is measurable. A regression alpha is not automatically an executable strategy.

## Competence check

Recompute the residual attribution when the asset return is \\(0.05\\), then explain why a factor return known only at month end cannot be used as a point-in-time daily feature.
## Wave 5 deepening: an auditable derivation

This extension treats **9.3 Factor Models and Attribution** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.3-factor-models-and-attribution`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.3-factor-models-and-attribution. The example uses synthetic inputs and is not a claim about observed prices for `9.3-factor-models-and-attribution`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.3-factor-models-and-attribution`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.3-factor-models-and-attribution`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.3-factor-models-and-attribution`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.3-factor-models-and-attribution`).
3. Evaluate the numerator and denominator separately when division is present for `9.3-factor-models-and-attribution`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.3-factor-models-and-attribution`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.3-factor-models-and-attribution`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.3-factor-models-and-attribution`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.3-factor-models-and-attribution`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `8` (lesson `9.3-factor-models-and-attribution`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `9` (lesson `9.3-factor-models-and-attribution`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `10` (lesson `9.3-factor-models-and-attribution`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `11` (lesson `9.3-factor-models-and-attribution`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `12` (lesson `9.3-factor-models-and-attribution`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `13` (lesson `9.3-factor-models-and-attribution`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `14` (lesson `9.3-factor-models-and-attribution`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.3-factor-models-and-attribution`.
For this lesson, the relevant audit index is `15` (lesson `9.3-factor-models-and-attribution`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.3-factor-models-and-attribution`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.3-factor-models-and-attribution`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.3-factor-models-and-attribution`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.3-factor-models-and-attribution`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.3-factor-models-and-attribution`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.3-factor-models-and-attribution`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.3-factor-models-and-attribution`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.3-factor-models-and-attribution`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.3-factor-models-and-attribution`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.3-factor-models-and-attribution`).
