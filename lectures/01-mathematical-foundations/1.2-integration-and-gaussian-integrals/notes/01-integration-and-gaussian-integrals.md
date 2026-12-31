# Integration and Gaussian Integrals

## Objective
This chapter develops integration and gaussian integrals from definitions to a quantitative-finance use. Every symbol is declared before it is manipulated, and every numerical claim is reproducible.

## Why a quant needs this
Derivatives describe local sensitivity, integrals aggregate exposure, and linear algebra controls numerical stability. These are model primitives, not decoration: a pricing, risk, or optimization routine is only as reliable as the assumptions below.

## Notation and assumptions
| Symbol | Meaning | Units or convention |
|---|---|---|
| $x$ | scalar state or input | declared model units |
| $t$ | time | years unless stated otherwise |
| $\varepsilon$ | positive tolerance | same units as target |
| $\delta$ | input tolerance | same units as input |
| $\theta$ | interpolation weight | dimensionless, in $[0,1]$ |
| $A$ | matrix operator | row and column dimensions explicit |
| $\|\cdot\|$ | norm | induced units |

All calculations use finite inputs and the stated domain. A symbolic identity is conditional on differentiability, integrability, or invertibility when those properties are used.

## Core derivation
The first object is $I(a)=\int_{-\infty}^{\infty}e^{-ax^2}\,dx$, interpreted as a definition or governing equation rather than a numerical result.

$$
I(a)=\int_{-\infty}^{\infty}e^{-ax^2}\,dx
$$
The next step applies the relevant definition and keeps intermediate terms visible.

$$
I(a)=\sqrt{\frac{\pi}{a}}
$$
For a second-order or geometric interpretation, the curvature or projection relation is

$$
\mathbb{E}[X^2]=\sigma^2
$$
The equations are checked in the companion notebook using exact values before floating-point values are introduced.

## Step-by-step calculation
1. State the input, its domain, and the desired output.
2. Substitute the declared input into the first equation without rounding.
3. Expand products, sums, or matrix entries one operation at a time.
4. Apply the theorem only after its hypotheses have been checked.
5. Simplify the symbolic expression and retain the exact form.
6. Convert to decimals only for display or numerical comparison.
7. Compare the result with a hand-computable boundary case.
8. Record the tolerance and reject non-finite values.

## Worked quantitative interpretation
A small perturbation is represented by $h$. The first-order approximation is

$$
\Delta f=f'(x)h+o(h),
$$
and the second-order approximation is

$$
\Delta f=f'(x)h+\frac12f''(x)h^2+o(h^2).
$$
In finance this can approximate price, duration, portfolio, or factor changes. It is local; it is not a forecast guarantee.

## Numerical verification
The notebook evaluates the expression through an independent implementation. The assertion compares an analytical value with a numerical value using `math.isclose` only after the tolerance is specified.

$$
\operatorname{error}=|y_{\mathrm{analytic}}-y_{\mathrm{numeric}}|,
$$

$$
\operatorname{relative\ error}=\frac{|y_a-y_n|}{\max(1,|y_a|)}.
$$
A failed assertion is evidence of an implementation or convention mismatch, not a reason to loosen the tolerance.

## Boundary cases and failure modes
The zero-input case is tested separately because division and logarithms may be undefined.
The large-input case is tested for overflow and loss of significance.
A singular matrix is rejected before an inverse or solve is attempted.
A non-integrable tail is not silently truncated without recording the truncation.
A derivative at a kink is treated as one-sided or generalized only when stated.
A local Taylor approximation is not extrapolated outside its radius or error bound.
A norm comparison uses the same vector dimension and coordinate ordering.
Time annualization uses the declared sampling frequency.
Synthetic calculations do not establish a live trading edge.

## Figure reading guide
The companion figure labels axes, units, and the quantity being varied. Read the horizontal axis first, then the vertical quantity, then compare the curve or surface with the analytical limiting case. The visual is a diagnostic, not empirical evidence.

## Competence exercises
1. Re-derive the first displayed equation without looking at the answer.
2. Change one parameter and predict the sign of the change before computing.
3. Produce a boundary case where the approximation becomes exact.
4. State one assumption whose failure would invalidate the interpretation.
5. Reproduce the result in the companion notebook from a clean kernel.

## Audit trail
The experiment records the source revision, configuration, seed, units, precision, and output path.
The code path is linked to a tested package function rather than copied notebook logic.
The figure is generated deterministically and can be regenerated without network data.
Intermediate quantities remain visible so a reviewer can locate an algebraic error.
The final conclusion distinguishes theorem, assumption, approximation, and heuristic.
Audit item 1: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 2: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 3: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 4: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 5: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 6: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 7: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 8: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 9: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 10: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 11: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 12: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 13: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 14: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 15: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 16: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 17: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 18: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 19: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 20: verify the declared integration and gaussian integrals convention against the notebook output.
Audit item 21: verify the declared integration and gaussian integrals convention against the notebook output.
