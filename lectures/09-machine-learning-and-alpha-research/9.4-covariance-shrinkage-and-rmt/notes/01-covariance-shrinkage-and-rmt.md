# 9.4 Covariance Shrinkage and Random-Matrix Denoising

## Intuition

Sample covariance matrices are noisy when the number of assets is not small relative to the number of observations. Shrinkage trades some sample specificity for a more stable matrix.

## Definition

Given a sample covariance $S$ and target matrix $F$, linear shrinkage is
$$
\widehat\Sigma=(1-\alpha)S+\alpha F,
\qquad 0\le\alpha\le1.
$$
A common target is the diagonal of $S$, which removes estimated cross-covariances while preserving individual variances.

## Full derivation

For a one-dimensional variance, let $S=0.04$, target $F=0.02$, and $\alpha=0.25$:
$$
(1-\alpha)S=0.75(0.04)=0.03,
\qquad
\alpha F=0.25(0.02)=0.005.
$$
Adding the two contributions gives
$$
\widehat\Sigma=0.03+0.005=0.035.
$$

For a two-asset sample covariance
$$
S=\begin{bmatrix}0.04&0.018\0.018&0.09\end{bmatrix},
\quad
F=\begin{bmatrix}0.04&0\0&0.09\end{bmatrix},
$$
the same $\alpha=0.25$ yields diagonal entries unchanged and off-diagonal entry $0.75(0.018)+0.25(0)=0.0135$.

## Random-matrix diagnostic

If $p$ assets and $n$ observations produce ratio $q=p/n$, the Marchenko–Pastur noise support for standardized iid data is
$$
[\lambda_-,\lambda_+]=[(1-\sqrt q)^2,(1+\sqrt q)^2], \quad 0<q\le1.
$$
With $q=0.25$, the interval is $$0.25,2.25$$. Eigenvalues inside this band are not automatically signal; the diagnostic assumes an iid reference model.

## Python parity check

~~~python
import numpy as np
from quantxyz.ml.shrinkage import diagonal_shrinkage
cov = np.array([[0.04, 0.018], [0.018, 0.09]])
np.testing.assert_allclose(diagonal_shrinkage(cov, 0.25),
                           [[0.04, 0.0135], [0.0135, 0.09]])
~~~

## Competence check

Compute the eigenvalues of the shrunk two-asset matrix and verify that both are positive.

## Beginner bridge for 9.4 Covariance Shrinkage and Random-Matrix Denoising

The lesson on 9 4 covariance shrinkage and random matrix denoising asks which observable or state variable is being measured.
For 9 4 covariance shrinkage and random matrix denoising, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 4 covariance shrinkage and random matrix denoising should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 4 covariance shrinkage and random matrix denoising] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 4 covariance shrinkage and random matrix denoising, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 4 covariance shrinkage and random matrix denoising connected to the research question.

### Numerical bridge

For 9 4 covariance shrinkage and random matrix denoising, use a reference input of 6 units and a perturbed input of 7 units.
The absolute change for 9 4 covariance shrinkage and random matrix denoising is one unit, while the relative change is $1/6=0.1667$.
For 9 4 covariance shrinkage and random matrix denoising, this distinction matters whenever scale or units affect interpretation.

For 9 4 covariance shrinkage and random matrix denoising, the hand calculation is

$$
\Delta x=(7)-6=1.
$$

For 9 4 covariance shrinkage and random matrix denoising, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 4 covariance shrinkage and random matrix denoising is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 4 covariance shrinkage and random matrix denoising, record the sampling frequency and timezone before calculating.
For 9 4 covariance shrinkage and random matrix denoising, record whether observations are synthetic, historical, or live.
For 9 4 covariance shrinkage and random matrix denoising, state whether parameters are known, estimated, or calibrated.
For 9 4 covariance shrinkage and random matrix denoising, state which data were available at the decision timestamp.
For 9 4 covariance shrinkage and random matrix denoising, declare the currency, unit scale, and annualization convention.
For 9 4 covariance shrinkage and random matrix denoising, distinguish a conditional model statement from an empirical claim.
For 9 4 covariance shrinkage and random matrix denoising, write the boundary case that should be true at zero exposure.
For 9 4 covariance shrinkage and random matrix denoising, write the perturbation whose direction has a known interpretation.
For 9 4 covariance shrinkage and random matrix denoising, store the configuration and random seed when randomness is used.
For 9 4 covariance shrinkage and random matrix denoising, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 4 covariance shrinkage and random matrix denoising | Failure signal | 9 4 covariance shrinkage and random matrix denoising |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 4 covariance shrinkage and random matrix denoising |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 4 covariance shrinkage and random matrix denoising |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 4 covariance shrinkage and random matrix denoising |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 4 covariance shrinkage and random matrix denoising |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 4 covariance shrinkage and random matrix denoising |

### Implementation bridge

For 9 4 covariance shrinkage and random matrix denoising, connect the equation to the matching function under `src/quantxyz/`.
For 9 4 covariance shrinkage and random matrix denoising, test one analytical value and one invalid input. For 9 4 covariance shrinkage and random matrix denoising, compare
the library output with an independently written reference, not a copied expression.
For 9 4 covariance shrinkage and random matrix denoising, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 4 covariance shrinkage and random matrix denoising, a plausible result can still fail because the sample was revised after
the decision time. For 9 4 covariance shrinkage and random matrix denoising, dependence can invalidate an independent-error
formula. For 9 4 covariance shrinkage and random matrix denoising, omitted fees or constraints can reverse an economic conclusion.
For 9 4 covariance shrinkage and random matrix denoising, a calibrated parameter can fit the sample while failing out of sample.
For 9 4 covariance shrinkage and random matrix denoising, synthetic data can verify a code path but cannot prove a market edge.
For 9 4 covariance shrinkage and random matrix denoising, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 4 covariance shrinkage and random matrix denoising, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 4 covariance shrinkage and random matrix denoising, recompute the example after increasing the reference input by 10%.
For 9 4 covariance shrinkage and random matrix denoising, explain whether the absolute and relative conclusions agree. For
9 4 covariance shrinkage and random matrix denoising, add a test for the zero-input boundary and one test for a non-finite value.
For 9 4 covariance shrinkage and random matrix denoising, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.4 Covariance Shrinkage and Random-Matrix Denoising

For 9 4 covariance shrinkage and random matrix denoising, calculate the output with the reference input and write the unit beside the result.
For 9 4 covariance shrinkage and random matrix denoising, repeat the calculation after increasing the first input by one percent.
For 9 4 covariance shrinkage and random matrix denoising, compare the absolute response with the response measured in relative units.
For 9 4 covariance shrinkage and random matrix denoising, identify the parameter that controls scale and the parameter that controls direction.
For 9 4 covariance shrinkage and random matrix denoising, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 4 covariance shrinkage and random matrix denoising, verify that the data timestamp precedes the decision timestamp.
For 9 4 covariance shrinkage and random matrix denoising, test a zero-exposure case and record the expected limiting value.
For 9 4 covariance shrinkage and random matrix denoising, test a negative or invalid input and require an explicit failure.
For 9 4 covariance shrinkage and random matrix denoising, inspect whether rounding changes the sign of the final quantity.
For 9 4 covariance shrinkage and random matrix denoising, preserve the unrounded intermediate value in the notebook output.
For 9 4 covariance shrinkage and random matrix denoising, compare the implementation with a second independently written calculation.
For 9 4 covariance shrinkage and random matrix denoising, report the tolerance before comparing floating-point values.
For 9 4 covariance shrinkage and random matrix denoising, record the random seed only when a random draw is actually used.
For 9 4 covariance shrinkage and random matrix denoising, document the sample frequency and timezone in the experiment metadata.
For 9 4 covariance shrinkage and random matrix denoising, distinguish a model assumption from a fact observed in data.
For 9 4 covariance shrinkage and random matrix denoising, explain which failure mode would make the formula economically misleading.
For 9 4 covariance shrinkage and random matrix denoising, add a sensitivity row for a small positive perturbation.
For 9 4 covariance shrinkage and random matrix denoising, add a sensitivity row for a small negative perturbation.
For 9 4 covariance shrinkage and random matrix denoising, verify that units remain consistent after annualization or rescaling.
For 9 4 covariance shrinkage and random matrix denoising, state whether dependence between observations changes the uncertainty calculation.
For 9 4 covariance shrinkage and random matrix denoising, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 4 covariance shrinkage and random matrix denoising, identify a possible survivorship path and the universe check that blocks it.
For 9 4 covariance shrinkage and random matrix denoising, state what synthetic data can test and what it cannot establish.
For 9 4 covariance shrinkage and random matrix denoising, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 4 covariance shrinkage and random matrix denoising, write one unit test for a known analytical value.
For 9 4 covariance shrinkage and random matrix denoising, write one invariant test for a boundary or conservation relationship.
For 9 4 covariance shrinkage and random matrix denoising, write one negative test for malformed input.
For 9 4 covariance shrinkage and random matrix denoising, store the configuration hash beside the output artifact.
For 9 4 covariance shrinkage and random matrix denoising, reproduce the calculation from a clean checkout before interpreting it.
For 9 4 covariance shrinkage and random matrix denoising, finish by stating the evidence threshold required for a stronger claim.
