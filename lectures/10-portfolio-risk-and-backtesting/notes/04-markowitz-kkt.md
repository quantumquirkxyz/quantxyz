# Markowitz allocation with a return constraint

## Assumptions

Expected returns and covariance are treated as fixed inputs, short selling is
allowed in the algebra, and the covariance matrix is positive definite.

Minimize $\frac12w^\top\Sigma w$ subject to $\mathbf1^\top w=1$ and
$\mu^\top w=r_*$. The Lagrangian is

$$
\mathcal L=\frac12w^\top\Sigma w+\lambda(\mathbf1^\top w-1)
+\gamma(\mu^\top w-r_*).
$$

Differentiating $w$ gives $\Sigma w+\lambda\mathbf1+\gamma\mu=0$, so

$w=-\Sigma^{-1}(\lambda\mathbf1+\gamma\mu).$

Substitute into the two constraints to obtain the $2\times2$ linear system

$$
\begin{pmatrix}A&B\B&C\end{pmatrix}
\begin{pmatrix}\lambda\\gamma\end{pmatrix}
=-\begin{pmatrix}1\r_*\end{pmatrix},
$$

where $A=\mathbf1^\top\Sigma^{-1}\mathbf1$,
$B=\mathbf1^\top\Sigma^{-1}\mu$, and $C=\mu^\top\Sigma^{-1}\mu$.
This reduces the constrained problem to a transparent linear solve.

## References

Markowitz, H. (1952). Portfolio selection. *The Journal of Finance*, 7(1), 77–91.

## Beginner bridge for Markowitz allocation with a return constraint

The lesson on markowitz allocation with a return constraint asks which observable or state variable is being measured.
For markowitz allocation with a return constraint, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of markowitz allocation with a return constraint should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for markowitz allocation with a return constraint] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For markowitz allocation with a return constraint, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for markowitz allocation with a return constraint connected to the research question.

### Numerical bridge

For markowitz allocation with a return constraint, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for markowitz allocation with a return constraint is one unit, while the relative change is $1/3=0.3333$.
For markowitz allocation with a return constraint, this distinction matters whenever scale or units affect interpretation.

For markowitz allocation with a return constraint, the hand calculation is

$$
\Delta x=(4)-3=1.
$$

For markowitz allocation with a return constraint, the limiting case is obtained by setting the perturbation to zero.
The expected output for markowitz allocation with a return constraint is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For markowitz allocation with a return constraint, record the sampling frequency and timezone before calculating.
For markowitz allocation with a return constraint, record whether observations are synthetic, historical, or live.
For markowitz allocation with a return constraint, state whether parameters are known, estimated, or calibrated.
For markowitz allocation with a return constraint, state which data were available at the decision timestamp.
For markowitz allocation with a return constraint, declare the currency, unit scale, and annualization convention.
For markowitz allocation with a return constraint, distinguish a conditional model statement from an empirical claim.
For markowitz allocation with a return constraint, write the boundary case that should be true at zero exposure.
For markowitz allocation with a return constraint, write the perturbation whose direction has a known interpretation.
For markowitz allocation with a return constraint, store the configuration and random seed when randomness is used.
For markowitz allocation with a return constraint, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for markowitz allocation with a return constraint | Failure signal | markowitz allocation with a return constraint |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | markowitz allocation with a return constraint |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | markowitz allocation with a return constraint |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | markowitz allocation with a return constraint |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | markowitz allocation with a return constraint |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | markowitz allocation with a return constraint |

### Implementation bridge

For markowitz allocation with a return constraint, connect the equation to the matching function under `src/quantxyz/`.
For markowitz allocation with a return constraint, test one analytical value and one invalid input. For markowitz allocation with a return constraint, compare
the library output with an independently written reference, not a copied expression.
For markowitz allocation with a return constraint, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For markowitz allocation with a return constraint, a plausible result can still fail because the sample was revised after
the decision time. For markowitz allocation with a return constraint, dependence can invalidate an independent-error
formula. For markowitz allocation with a return constraint, omitted fees or constraints can reverse an economic conclusion.
For markowitz allocation with a return constraint, a calibrated parameter can fit the sample while failing out of sample.
For markowitz allocation with a return constraint, synthetic data can verify a code path but cannot prove a market edge.
For markowitz allocation with a return constraint, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For markowitz allocation with a return constraint, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For markowitz allocation with a return constraint, recompute the example after increasing the reference input by 10%.
For markowitz allocation with a return constraint, explain whether the absolute and relative conclusions agree. For
markowitz allocation with a return constraint, add a test for the zero-input boundary and one test for a non-finite value.
For markowitz allocation with a return constraint, finish with one sentence describing what this note does not prove.

## Additional worked checks for Markowitz allocation with a return constraint

For markowitz allocation with a return constraint, calculate the output with the reference input and write the unit beside the result.
For markowitz allocation with a return constraint, repeat the calculation after increasing the first input by one percent.
For markowitz allocation with a return constraint, compare the absolute response with the response measured in relative units.
For markowitz allocation with a return constraint, identify the parameter that controls scale and the parameter that controls direction.
For markowitz allocation with a return constraint, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For markowitz allocation with a return constraint, verify that the data timestamp precedes the decision timestamp.
For markowitz allocation with a return constraint, test a zero-exposure case and record the expected limiting value.
For markowitz allocation with a return constraint, test a negative or invalid input and require an explicit failure.
For markowitz allocation with a return constraint, inspect whether rounding changes the sign of the final quantity.
For markowitz allocation with a return constraint, preserve the unrounded intermediate value in the notebook output.
For markowitz allocation with a return constraint, compare the implementation with a second independently written calculation.
For markowitz allocation with a return constraint, report the tolerance before comparing floating-point values.
For markowitz allocation with a return constraint, record the random seed only when a random draw is actually used.
For markowitz allocation with a return constraint, document the sample frequency and timezone in the experiment metadata.
For markowitz allocation with a return constraint, distinguish a model assumption from a fact observed in data.
For markowitz allocation with a return constraint, explain which failure mode would make the formula economically misleading.
For markowitz allocation with a return constraint, add a sensitivity row for a small positive perturbation.
For markowitz allocation with a return constraint, add a sensitivity row for a small negative perturbation.
For markowitz allocation with a return constraint, verify that units remain consistent after annualization or rescaling.
For markowitz allocation with a return constraint, state whether dependence between observations changes the uncertainty calculation.
For markowitz allocation with a return constraint, identify a possible look-ahead path and the timestamp check that blocks it.
For markowitz allocation with a return constraint, identify a possible survivorship path and the universe check that blocks it.
For markowitz allocation with a return constraint, state what synthetic data can test and what it cannot establish.
For markowitz allocation with a return constraint, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For markowitz allocation with a return constraint, write one unit test for a known analytical value.
For markowitz allocation with a return constraint, write one invariant test for a boundary or conservation relationship.
For markowitz allocation with a return constraint, write one negative test for malformed input.
For markowitz allocation with a return constraint, store the configuration hash beside the output artifact.
For markowitz allocation with a return constraint, reproduce the calculation from a clean checkout before interpreting it.
For markowitz allocation with a return constraint, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Markowitz allocation with a return constraint

1. For markowitz allocation with a return constraint, define the target before looking at any computed output.
2. For markowitz allocation with a return constraint, write the input vector and preserve its ordering.
3. For markowitz allocation with a return constraint, record whether each quantity is a level, return, rate, price, or probability.
4. For markowitz allocation with a return constraint, state the time unit and the endpoint convention.
5. For markowitz allocation with a return constraint, separate deterministic arithmetic from random sampling.
6. For markowitz allocation with a return constraint, use a reference value that can be computed by hand.
7. For markowitz allocation with a return constraint, calculate the numerator before calculating the denominator.
8. For markowitz allocation with a return constraint, check the denominator is finite and non-zero.
9. For markowitz allocation with a return constraint, retain sufficient precision for the final comparison.
10. For markowitz allocation with a return constraint, compare the sign with the economic interpretation.
