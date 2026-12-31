# 3.7 Girsanov and a change of measure

## 1. Intuition and purpose

Girsanov's theorem changes the probability measure so that a drift can be
removed or replaced while the diffusion remains Brownian under the new measure.
In pricing, this separates a physical drift assumption from a risk-neutral
pricing measure. It does not create a free profit or eliminate model risk.

## 2. Prerequisites and diagram

Assume Brownian motion, stochastic exponentials, and an integrability condition.

```mermaid
flowchart LR
    A[Physical measure P] --> B[Density process]
    B --> C[Equivalent measure Q]
    C --> D[Adjusted Brownian motion]
```

## 3. Formula and assumptions

For constant market price of risk $\lambda$ over horizon $T$, define

$$

Z_T=\exp\left(-\lambda W_T-\frac12\lambda^2T\right).

$$

When the stochastic exponential is a true martingale and $\mathbb E_P[Z_T]=1$,
set $dQ=Z_TdP$. Then $W_t^Q=W_t+\lambda t$ is Brownian under $Q$.

## 4. Drift transformation

Suppose under $P$,

$$

dS_t=\mu S_t\,dt+\sigma S_t\,dW_t.

$$

Since $dW_t=dW_t^Q-\lambda dt$,

$$

dS_t=(\mu-\sigma\lambda)S_t\,dt+\sigma S_t\,dW_t^Q.

$$

Choosing $\lambda=(\mu-r)/\sigma$ changes the drift to $r$.

## 5. Worked numbers

Take $\mu=0.08$, $r=0.03$, and $\sigma=0.20$. Then

$$

\lambda=\frac{0.08-0.03}{0.20}=\frac{0.05}{0.20}=0.25.

$$

The transformed drift is $0.08-0.20(0.25)=0.08-0.05=0.03=r$.

## 6. Pitfalls

The density must be normalized and integrable. A change of measure changes
probabilities, not realized paths; it also does not justify using a risk-neutral
model for forecasting physical returns.

## 7. Code bridge

Implement density diagnostics only with finite samples and report sampling error.

## Beginner bridge for 3.7 Girsanov and a change of measure

The lesson on 3 7 girsanov and a change of measure asks which observable or state variable is being measured.
For 3 7 girsanov and a change of measure, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 3 7 girsanov and a change of measure should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 3 7 girsanov and a change of measure] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 3 7 girsanov and a change of measure, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 3 7 girsanov and a change of measure connected to the research question.

### Numerical bridge

For 3 7 girsanov and a change of measure, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 3 7 girsanov and a change of measure is one unit, while the relative change is $1/4=0.2500$.
For 3 7 girsanov and a change of measure, this distinction matters whenever scale or units affect interpretation.

For 3 7 girsanov and a change of measure, the hand calculation is

$$

\Delta x=(5)-4=1.

$$

For 3 7 girsanov and a change of measure, the limiting case is obtained by setting the perturbation to zero.
The expected output for 3 7 girsanov and a change of measure is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 3 7 girsanov and a change of measure, record the sampling frequency and timezone before calculating.
For 3 7 girsanov and a change of measure, record whether observations are synthetic, historical, or live.
For 3 7 girsanov and a change of measure, state whether parameters are known, estimated, or calibrated.
For 3 7 girsanov and a change of measure, state which data were available at the decision timestamp.
For 3 7 girsanov and a change of measure, declare the currency, unit scale, and annualization convention.
For 3 7 girsanov and a change of measure, distinguish a conditional model statement from an empirical claim.
For 3 7 girsanov and a change of measure, write the boundary case that should be true at zero exposure.
For 3 7 girsanov and a change of measure, write the perturbation whose direction has a known interpretation.
For 3 7 girsanov and a change of measure, store the configuration and random seed when randomness is used.
For 3 7 girsanov and a change of measure, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 3 7 girsanov and a change of measure | Failure signal | 3 7 girsanov and a change of measure |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 3 7 girsanov and a change of measure |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 3 7 girsanov and a change of measure |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 3 7 girsanov and a change of measure |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 3 7 girsanov and a change of measure |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 3 7 girsanov and a change of measure |

### Implementation bridge

For 3 7 girsanov and a change of measure, connect the equation to the matching function under `src/quantxyz/`.
For 3 7 girsanov and a change of measure, test one analytical value and one invalid input. For 3 7 girsanov and a change of measure, compare
the library output with an independently written reference, not a copied expression.
For 3 7 girsanov and a change of measure, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 3 7 girsanov and a change of measure, a plausible result can still fail because the sample was revised after
the decision time. For 3 7 girsanov and a change of measure, dependence can invalidate an independent-error
formula. For 3 7 girsanov and a change of measure, omitted fees or constraints can reverse an economic conclusion.
For 3 7 girsanov and a change of measure, a calibrated parameter can fit the sample while failing out of sample.
For 3 7 girsanov and a change of measure, synthetic data can verify a code path but cannot prove a market edge.
For 3 7 girsanov and a change of measure, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 3 7 girsanov and a change of measure, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 3 7 girsanov and a change of measure, recompute the example after increasing the reference input by 10%.
For 3 7 girsanov and a change of measure, explain whether the absolute and relative conclusions agree. For
3 7 girsanov and a change of measure, add a test for the zero-input boundary and one test for a non-finite value.
For 3 7 girsanov and a change of measure, finish with one sentence describing what this note does not prove.

## Additional worked checks for 3.7 Girsanov and a change of measure

For 3 7 girsanov and a change of measure, calculate the output with the reference input and write the unit beside the result.
For 3 7 girsanov and a change of measure, repeat the calculation after increasing the first input by one percent.
For 3 7 girsanov and a change of measure, compare the absolute response with the response measured in relative units.
For 3 7 girsanov and a change of measure, identify the parameter that controls scale and the parameter that controls direction.
For 3 7 girsanov and a change of measure, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 3 7 girsanov and a change of measure, verify that the data timestamp precedes the decision timestamp.
For 3 7 girsanov and a change of measure, test a zero-exposure case and record the expected limiting value.
For 3 7 girsanov and a change of measure, test a negative or invalid input and require an explicit failure.
For 3 7 girsanov and a change of measure, inspect whether rounding changes the sign of the final quantity.
For 3 7 girsanov and a change of measure, preserve the unrounded intermediate value in the notebook output.
For 3 7 girsanov and a change of measure, compare the implementation with a second independently written calculation.
For 3 7 girsanov and a change of measure, report the tolerance before comparing floating-point values.
For 3 7 girsanov and a change of measure, record the random seed only when a random draw is actually used.
For 3 7 girsanov and a change of measure, document the sample frequency and timezone in the experiment metadata.
For 3 7 girsanov and a change of measure, distinguish a model assumption from a fact observed in data.
For 3 7 girsanov and a change of measure, explain which failure mode would make the formula economically misleading.
For 3 7 girsanov and a change of measure, add a sensitivity row for a small positive perturbation.
For 3 7 girsanov and a change of measure, add a sensitivity row for a small negative perturbation.
For 3 7 girsanov and a change of measure, verify that units remain consistent after annualization or rescaling.
For 3 7 girsanov and a change of measure, state whether dependence between observations changes the uncertainty calculation.
For 3 7 girsanov and a change of measure, identify a possible look-ahead path and the timestamp check that blocks it.
For 3 7 girsanov and a change of measure, identify a possible survivorship path and the universe check that blocks it.
For 3 7 girsanov and a change of measure, state what synthetic data can test and what it cannot establish.
For 3 7 girsanov and a change of measure, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 3 7 girsanov and a change of measure, write one unit test for a known analytical value.
For 3 7 girsanov and a change of measure, write one invariant test for a boundary or conservation relationship.
For 3 7 girsanov and a change of measure, write one negative test for malformed input.
For 3 7 girsanov and a change of measure, store the configuration hash beside the output artifact.
For 3 7 girsanov and a change of measure, reproduce the calculation from a clean checkout before interpreting it.
For 3 7 girsanov and a change of measure, finish by stating the evidence threshold required for a stronger claim.
