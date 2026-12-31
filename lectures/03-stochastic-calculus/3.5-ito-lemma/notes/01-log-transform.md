# 3.5 Itô's lemma: the logarithm of GBM

## 1. Intuition and purpose

Itô's lemma is the stochastic analogue of the chain rule. Unlike ordinary
calculus, Brownian increments satisfy $(dW_t)^2=dt$, so a second derivative
survives. This correction is central to log returns and derivative pricing.

## 2. Prerequisites and diagram

Assume a one-dimensional SDE and twice differentiable $f$.

```mermaid
flowchart TD
    A[SDE for S] --> B[First derivative term]
    A --> C[Second derivative and quadratic variation]
    B --> D[Itô differential for f(S)]
    C --> D
```

## 3. Formula and assumptions

If $dX_t=a(X_t,t)\,dt+b(X_t,t)\,dW_t$, then

$$

df(X_t,t)=\left(f_t+af_x+\frac12b^2f_{xx}\right)\,dt+b f_x\,dW_t.

$$

Coefficients are assumed regular enough for the stated solution and integrable
enough for the stochastic terms to exist.

## 4. Derivation for $f(s)=\ln s$

For GBM, $a=\mu S_t$ and $b=\sigma S_t$. Since
$f_s=1/S_t$ and $f_{ss}=-1/S_t^2$,

$$

\begin{aligned}
d\ln(S_t)
&=\frac{1}{S_t}(\mu S_t\,dt+\sigma S_t\,dW_t)
+\frac12\left(-\frac{1}{S_t^2}\right)\sigma^2S_t^2\,dt\\
&=\left(\mu-\frac12\sigma^2\right)\,dt+\sigma\,dW_t.
\end{aligned}

$$

## 5. Worked numbers

For $\mu=0.08$, $\sigma=0.30$, and $dt=0.25$, the deterministic log-return
component is

$$

(0.08-0.5(0.30)^2)(0.25)=(0.08-0.045)(0.25)=0.00875.

$$

If $dW=0.4$, the random component is $0.30(0.4)=0.12$, so the total log change
is $0.12875$.

## 6. Pitfalls

The arithmetic return drift $\mu$ is not the log-return drift. Dropping the
$-\sigma^2/2$ term produces a systematic error.

## 7. Code bridge

The exact GBM simulator in `quantxyz.stochastic` uses this correction explicitly.

## Beginner bridge for 3.5 Itô's lemma: the logarithm of GBM

The lesson on 3 5 it s lemma the logarithm of gbm asks which observable or state variable is being measured.
For 3 5 it s lemma the logarithm of gbm, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 3 5 it s lemma the logarithm of gbm should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 3 5 it s lemma the logarithm of gbm] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 3 5 it s lemma the logarithm of gbm, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 3 5 it s lemma the logarithm of gbm connected to the research question.

### Numerical bridge

For 3 5 it s lemma the logarithm of gbm, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 3 5 it s lemma the logarithm of gbm is one unit, while the relative change is $1/9=0.1111$.
For 3 5 it s lemma the logarithm of gbm, this distinction matters whenever scale or units affect interpretation.

For 3 5 it s lemma the logarithm of gbm, the hand calculation is

$$

\Delta x=(10)-9=1.

$$

For 3 5 it s lemma the logarithm of gbm, the limiting case is obtained by setting the perturbation to zero.
The expected output for 3 5 it s lemma the logarithm of gbm is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 3 5 it s lemma the logarithm of gbm, record the sampling frequency and timezone before calculating.
For 3 5 it s lemma the logarithm of gbm, record whether observations are synthetic, historical, or live.
For 3 5 it s lemma the logarithm of gbm, state whether parameters are known, estimated, or calibrated.
For 3 5 it s lemma the logarithm of gbm, state which data were available at the decision timestamp.
For 3 5 it s lemma the logarithm of gbm, declare the currency, unit scale, and annualization convention.
For 3 5 it s lemma the logarithm of gbm, distinguish a conditional model statement from an empirical claim.
For 3 5 it s lemma the logarithm of gbm, write the boundary case that should be true at zero exposure.
For 3 5 it s lemma the logarithm of gbm, write the perturbation whose direction has a known interpretation.
For 3 5 it s lemma the logarithm of gbm, store the configuration and random seed when randomness is used.
For 3 5 it s lemma the logarithm of gbm, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 3 5 it s lemma the logarithm of gbm | Failure signal | 3 5 it s lemma the logarithm of gbm |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 3 5 it s lemma the logarithm of gbm |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 3 5 it s lemma the logarithm of gbm |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 3 5 it s lemma the logarithm of gbm |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 3 5 it s lemma the logarithm of gbm |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 3 5 it s lemma the logarithm of gbm |

### Implementation bridge

For 3 5 it s lemma the logarithm of gbm, connect the equation to the matching function under `src/quantxyz/`.
For 3 5 it s lemma the logarithm of gbm, test one analytical value and one invalid input. For 3 5 it s lemma the logarithm of gbm, compare
the library output with an independently written reference, not a copied expression.
For 3 5 it s lemma the logarithm of gbm, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 3 5 it s lemma the logarithm of gbm, a plausible result can still fail because the sample was revised after
the decision time. For 3 5 it s lemma the logarithm of gbm, dependence can invalidate an independent-error
formula. For 3 5 it s lemma the logarithm of gbm, omitted fees or constraints can reverse an economic conclusion.
For 3 5 it s lemma the logarithm of gbm, a calibrated parameter can fit the sample while failing out of sample.
For 3 5 it s lemma the logarithm of gbm, synthetic data can verify a code path but cannot prove a market edge.
For 3 5 it s lemma the logarithm of gbm, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 3 5 it s lemma the logarithm of gbm, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 3 5 it s lemma the logarithm of gbm, recompute the example after increasing the reference input by 10%.
For 3 5 it s lemma the logarithm of gbm, explain whether the absolute and relative conclusions agree. For
3 5 it s lemma the logarithm of gbm, add a test for the zero-input boundary and one test for a non-finite value.
For 3 5 it s lemma the logarithm of gbm, finish with one sentence describing what this note does not prove.

## Additional worked checks for 3.5 Itô's lemma: the logarithm of GBM

For 3 5 it s lemma the logarithm of gbm, calculate the output with the reference input and write the unit beside the result.
For 3 5 it s lemma the logarithm of gbm, repeat the calculation after increasing the first input by one percent.
For 3 5 it s lemma the logarithm of gbm, compare the absolute response with the response measured in relative units.
For 3 5 it s lemma the logarithm of gbm, identify the parameter that controls scale and the parameter that controls direction.
For 3 5 it s lemma the logarithm of gbm, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 3 5 it s lemma the logarithm of gbm, verify that the data timestamp precedes the decision timestamp.
For 3 5 it s lemma the logarithm of gbm, test a zero-exposure case and record the expected limiting value.
For 3 5 it s lemma the logarithm of gbm, test a negative or invalid input and require an explicit failure.
For 3 5 it s lemma the logarithm of gbm, inspect whether rounding changes the sign of the final quantity.
For 3 5 it s lemma the logarithm of gbm, preserve the unrounded intermediate value in the notebook output.
For 3 5 it s lemma the logarithm of gbm, compare the implementation with a second independently written calculation.
For 3 5 it s lemma the logarithm of gbm, report the tolerance before comparing floating-point values.
For 3 5 it s lemma the logarithm of gbm, record the random seed only when a random draw is actually used.
For 3 5 it s lemma the logarithm of gbm, document the sample frequency and timezone in the experiment metadata.
For 3 5 it s lemma the logarithm of gbm, distinguish a model assumption from a fact observed in data.
For 3 5 it s lemma the logarithm of gbm, explain which failure mode would make the formula economically misleading.
For 3 5 it s lemma the logarithm of gbm, add a sensitivity row for a small positive perturbation.
For 3 5 it s lemma the logarithm of gbm, add a sensitivity row for a small negative perturbation.
For 3 5 it s lemma the logarithm of gbm, verify that units remain consistent after annualization or rescaling.
For 3 5 it s lemma the logarithm of gbm, state whether dependence between observations changes the uncertainty calculation.
For 3 5 it s lemma the logarithm of gbm, identify a possible look-ahead path and the timestamp check that blocks it.
For 3 5 it s lemma the logarithm of gbm, identify a possible survivorship path and the universe check that blocks it.
For 3 5 it s lemma the logarithm of gbm, state what synthetic data can test and what it cannot establish.
For 3 5 it s lemma the logarithm of gbm, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 3 5 it s lemma the logarithm of gbm, write one unit test for a known analytical value.
For 3 5 it s lemma the logarithm of gbm, write one invariant test for a boundary or conservation relationship.
For 3 5 it s lemma the logarithm of gbm, write one negative test for malformed input.
For 3 5 it s lemma the logarithm of gbm, store the configuration hash beside the output artifact.
For 3 5 it s lemma the logarithm of gbm, reproduce the calculation from a clean checkout before interpreting it.
For 3 5 it s lemma the logarithm of gbm, finish by stating the evidence threshold required for a stronger claim.
