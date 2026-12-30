# 9.3 Factor Models and Attribution

## Intuition

A factor model separates an asset return into exposures to common systematic returns and an idiosyncratic remainder. Attribution explains a realized return; it does not guarantee that the factor premium will persist.

## Definition

The single-factor model is
$$R_i-r_f=\alpha_i+\beta_i(R_m-r_f)+\varepsilon_i.$$
Under CAPM, the conditional expected excess return is $\beta_i\mathbb E[R_m-r_f]$, so
$$\mathbb E[R_i]=r_f+\beta_i\pi_m.$$

## Full derivation

Let $r_f=0.02$, $\beta=1.2$, and $\pi_m=0.05$. First compute the factor contribution:
$$
\beta\pi_m=1.2\times0.05=0.06.
$$
Then add the risk-free return:
$$
\mathbb E[R]=0.02+0.06=0.08.
$$
Thus the model-implied annual expected return is $8\%$, conditional on the stated inputs.

For realized attribution, suppose the observed market excess return is $0.04$ and the asset return is $0.075$. The model contribution is $0.02+1.2(0.04)=0.068$, and the residual is $0.075-0.068=0.007$. The residual is an alpha estimate only after specifying the information set and error model.

## Multi-factor extension

For factors $f_t$,
$$r_{i,t}-r_{f,t}=\alpha_i+\boldsymbol{\beta}_i^\top\mathbf f_t+\varepsilon_{i,t}.$$
With $\beta=(0.8,-0.3)$ and $f=(0.05,0.02)$, the factor contribution is $0.8(0.05)-0.3(0.02)=0.034$. Attribution must keep signs and units explicit.

## Python parity check

~~~python
rf, beta, premium = 0.02, 1.2, 0.05
expected = rf + beta * premium
assert expected == 0.08
~~~

## Limits

Factor definitions, portfolio formation, rebalancing, costs, and publication timing determine whether an apparent premium is measurable. A regression alpha is not automatically an executable strategy.

## Competence check

Recompute the residual attribution when the asset return is $0.05$, then explain why a factor return known only at month end cannot be used as a point-in-time daily feature.

## Beginner bridge for 9.3 Factor Models and Attribution

The lesson on 9 3 factor models and attribution asks which observable or state variable is being measured.
For 9 3 factor models and attribution, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 3 factor models and attribution should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 3 factor models and attribution] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 3 factor models and attribution, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 3 factor models and attribution connected to the research question.

### Numerical bridge

For 9 3 factor models and attribution, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 9 3 factor models and attribution is one unit, while the relative change is $1/5=0.2000$.
For 9 3 factor models and attribution, this distinction matters whenever scale or units affect interpretation.

For 9 3 factor models and attribution, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For 9 3 factor models and attribution, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 3 factor models and attribution is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 3 factor models and attribution, record the sampling frequency and timezone before calculating.
For 9 3 factor models and attribution, record whether observations are synthetic, historical, or live.
For 9 3 factor models and attribution, state whether parameters are known, estimated, or calibrated.
For 9 3 factor models and attribution, state which data were available at the decision timestamp.
For 9 3 factor models and attribution, declare the currency, unit scale, and annualization convention.
For 9 3 factor models and attribution, distinguish a conditional model statement from an empirical claim.
For 9 3 factor models and attribution, write the boundary case that should be true at zero exposure.
For 9 3 factor models and attribution, write the perturbation whose direction has a known interpretation.
For 9 3 factor models and attribution, store the configuration and random seed when randomness is used.
For 9 3 factor models and attribution, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 3 factor models and attribution | Failure signal | 9 3 factor models and attribution |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 3 factor models and attribution |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 3 factor models and attribution |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 3 factor models and attribution |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 3 factor models and attribution |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 3 factor models and attribution |

### Implementation bridge

For 9 3 factor models and attribution, connect the equation to the matching function under `src/quantxyz/`.
For 9 3 factor models and attribution, test one analytical value and one invalid input. For 9 3 factor models and attribution, compare
the library output with an independently written reference, not a copied expression.
For 9 3 factor models and attribution, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 3 factor models and attribution, a plausible result can still fail because the sample was revised after
the decision time. For 9 3 factor models and attribution, dependence can invalidate an independent-error
formula. For 9 3 factor models and attribution, omitted fees or constraints can reverse an economic conclusion.
For 9 3 factor models and attribution, a calibrated parameter can fit the sample while failing out of sample.
For 9 3 factor models and attribution, synthetic data can verify a code path but cannot prove a market edge.
For 9 3 factor models and attribution, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 3 factor models and attribution, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 3 factor models and attribution, recompute the example after increasing the reference input by 10%.
For 9 3 factor models and attribution, explain whether the absolute and relative conclusions agree. For
9 3 factor models and attribution, add a test for the zero-input boundary and one test for a non-finite value.
For 9 3 factor models and attribution, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.3 Factor Models and Attribution

For 9 3 factor models and attribution, calculate the output with the reference input and write the unit beside the result.
For 9 3 factor models and attribution, repeat the calculation after increasing the first input by one percent.
For 9 3 factor models and attribution, compare the absolute response with the response measured in relative units.
For 9 3 factor models and attribution, identify the parameter that controls scale and the parameter that controls direction.
For 9 3 factor models and attribution, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 3 factor models and attribution, verify that the data timestamp precedes the decision timestamp.
For 9 3 factor models and attribution, test a zero-exposure case and record the expected limiting value.
For 9 3 factor models and attribution, test a negative or invalid input and require an explicit failure.
For 9 3 factor models and attribution, inspect whether rounding changes the sign of the final quantity.
For 9 3 factor models and attribution, preserve the unrounded intermediate value in the notebook output.
For 9 3 factor models and attribution, compare the implementation with a second independently written calculation.
For 9 3 factor models and attribution, report the tolerance before comparing floating-point values.
For 9 3 factor models and attribution, record the random seed only when a random draw is actually used.
For 9 3 factor models and attribution, document the sample frequency and timezone in the experiment metadata.
For 9 3 factor models and attribution, distinguish a model assumption from a fact observed in data.
For 9 3 factor models and attribution, explain which failure mode would make the formula economically misleading.
For 9 3 factor models and attribution, add a sensitivity row for a small positive perturbation.
For 9 3 factor models and attribution, add a sensitivity row for a small negative perturbation.
For 9 3 factor models and attribution, verify that units remain consistent after annualization or rescaling.
For 9 3 factor models and attribution, state whether dependence between observations changes the uncertainty calculation.
For 9 3 factor models and attribution, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 3 factor models and attribution, identify a possible survivorship path and the universe check that blocks it.
For 9 3 factor models and attribution, state what synthetic data can test and what it cannot establish.
For 9 3 factor models and attribution, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 3 factor models and attribution, write one unit test for a known analytical value.
For 9 3 factor models and attribution, write one invariant test for a boundary or conservation relationship.
For 9 3 factor models and attribution, write one negative test for malformed input.
For 9 3 factor models and attribution, store the configuration hash beside the output artifact.
For 9 3 factor models and attribution, reproduce the calculation from a clean checkout before interpreting it.
For 9 3 factor models and attribution, finish by stating the evidence threshold required for a stronger claim.
