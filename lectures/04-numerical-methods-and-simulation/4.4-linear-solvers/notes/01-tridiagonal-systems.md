# 4.4 Tridiagonal linear systems

## 1. Intuition and purpose

Finite-difference grids often connect each node only to its immediate neighbors.
The resulting matrix is tridiagonal, so the Thomas algorithm solves it in linear
time rather than treating every matrix entry as nonzero.

## 2. Prerequisites and diagram

```mermaid
flowchart TD
    A[Finite-difference stencil] --> B[Tridiagonal matrix]
    B --> C[Forward elimination]
    C --> D[Back substitution]
```

## 3. Definitions and assumptions

The system has lower diagonal $a_i$, main diagonal $b_i$, upper diagonal $c_i$,
and right-hand side $d_i$. Assume every pivot used by elimination is nonzero.

## 4. Elimination derivation

For row $i$, eliminate $a_i$ with multiplier

$$
m_i=\frac{a_i}{b_{i-1}}.
$$

Then update

$$
b_i\leftarrow b_i-m_ic_{i-1},\qquad d_i\leftarrow d_i-m_id_{i-1}.
$$

Back substitution is

$$
x_n=\frac{d_n}{b_n},\qquad x_i=\frac{d_i-c_ix_{i+1}}{b_i}.
$$

## 5. Worked numbers

Solve $2x_1-x_2=1$ and $-x_1+2x_2=1$. The multiplier is $m_2=-1/2$.
The updated second diagonal is $2-(-1/2)(-1)=1.5$ and RHS is
$1-(-1/2)(1)=1.5$. Hence $x_2=1.5/1.5=1$ and
$x_1=(1+1)/2=1$.

## 6. Pitfalls

Small pivots amplify error. Pivot checks and residual checks are required; a
linear-time algorithm is not automatically numerically stable.

## 7. Code bridge

Use the tridiagonal solve as a building block for implicit finite-difference
PDE steps and test the residual $\|Ax-d\|$.

## Beginner bridge for 4.4 Tridiagonal linear systems

The lesson on 4 4 tridiagonal linear systems asks which observable or state variable is being measured.
For 4 4 tridiagonal linear systems, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 4 4 tridiagonal linear systems should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 4 4 tridiagonal linear systems] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 4 4 tridiagonal linear systems, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 4 4 tridiagonal linear systems connected to the research question.

### Numerical bridge

For 4 4 tridiagonal linear systems, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for 4 4 tridiagonal linear systems is one unit, while the relative change is $1/10=0.1000$.
For 4 4 tridiagonal linear systems, this distinction matters whenever scale or units affect interpretation.

For 4 4 tridiagonal linear systems, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For 4 4 tridiagonal linear systems, the limiting case is obtained by setting the perturbation to zero.
The expected output for 4 4 tridiagonal linear systems is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 4 4 tridiagonal linear systems, record the sampling frequency and timezone before calculating.
For 4 4 tridiagonal linear systems, record whether observations are synthetic, historical, or live.
For 4 4 tridiagonal linear systems, state whether parameters are known, estimated, or calibrated.
For 4 4 tridiagonal linear systems, state which data were available at the decision timestamp.
For 4 4 tridiagonal linear systems, declare the currency, unit scale, and annualization convention.
For 4 4 tridiagonal linear systems, distinguish a conditional model statement from an empirical claim.
For 4 4 tridiagonal linear systems, write the boundary case that should be true at zero exposure.
For 4 4 tridiagonal linear systems, write the perturbation whose direction has a known interpretation.
For 4 4 tridiagonal linear systems, store the configuration and random seed when randomness is used.
For 4 4 tridiagonal linear systems, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 4 4 tridiagonal linear systems | Failure signal | 4 4 tridiagonal linear systems |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 4 4 tridiagonal linear systems |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 4 4 tridiagonal linear systems |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 4 4 tridiagonal linear systems |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 4 4 tridiagonal linear systems |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 4 4 tridiagonal linear systems |

### Implementation bridge

For 4 4 tridiagonal linear systems, connect the equation to the matching function under `src/quantxyz/`.
For 4 4 tridiagonal linear systems, test one analytical value and one invalid input. For 4 4 tridiagonal linear systems, compare
the library output with an independently written reference, not a copied expression.
For 4 4 tridiagonal linear systems, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 4 4 tridiagonal linear systems, a plausible result can still fail because the sample was revised after
the decision time. For 4 4 tridiagonal linear systems, dependence can invalidate an independent-error
formula. For 4 4 tridiagonal linear systems, omitted fees or constraints can reverse an economic conclusion.
For 4 4 tridiagonal linear systems, a calibrated parameter can fit the sample while failing out of sample.
For 4 4 tridiagonal linear systems, synthetic data can verify a code path but cannot prove a market edge.
For 4 4 tridiagonal linear systems, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 4 4 tridiagonal linear systems, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 4 4 tridiagonal linear systems, recompute the example after increasing the reference input by 10%.
For 4 4 tridiagonal linear systems, explain whether the absolute and relative conclusions agree. For
4 4 tridiagonal linear systems, add a test for the zero-input boundary and one test for a non-finite value.
For 4 4 tridiagonal linear systems, finish with one sentence describing what this note does not prove.

## Additional worked checks for 4.4 Tridiagonal linear systems

For 4 4 tridiagonal linear systems, calculate the output with the reference input and write the unit beside the result.
For 4 4 tridiagonal linear systems, repeat the calculation after increasing the first input by one percent.
For 4 4 tridiagonal linear systems, compare the absolute response with the response measured in relative units.
For 4 4 tridiagonal linear systems, identify the parameter that controls scale and the parameter that controls direction.
For 4 4 tridiagonal linear systems, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 4 4 tridiagonal linear systems, verify that the data timestamp precedes the decision timestamp.
For 4 4 tridiagonal linear systems, test a zero-exposure case and record the expected limiting value.
For 4 4 tridiagonal linear systems, test a negative or invalid input and require an explicit failure.
For 4 4 tridiagonal linear systems, inspect whether rounding changes the sign of the final quantity.
For 4 4 tridiagonal linear systems, preserve the unrounded intermediate value in the notebook output.
For 4 4 tridiagonal linear systems, compare the implementation with a second independently written calculation.
For 4 4 tridiagonal linear systems, report the tolerance before comparing floating-point values.
For 4 4 tridiagonal linear systems, record the random seed only when a random draw is actually used.
For 4 4 tridiagonal linear systems, document the sample frequency and timezone in the experiment metadata.
For 4 4 tridiagonal linear systems, distinguish a model assumption from a fact observed in data.
For 4 4 tridiagonal linear systems, explain which failure mode would make the formula economically misleading.
For 4 4 tridiagonal linear systems, add a sensitivity row for a small positive perturbation.
For 4 4 tridiagonal linear systems, add a sensitivity row for a small negative perturbation.
For 4 4 tridiagonal linear systems, verify that units remain consistent after annualization or rescaling.
For 4 4 tridiagonal linear systems, state whether dependence between observations changes the uncertainty calculation.
For 4 4 tridiagonal linear systems, identify a possible look-ahead path and the timestamp check that blocks it.
For 4 4 tridiagonal linear systems, identify a possible survivorship path and the universe check that blocks it.
For 4 4 tridiagonal linear systems, state what synthetic data can test and what it cannot establish.
For 4 4 tridiagonal linear systems, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 4 4 tridiagonal linear systems, write one unit test for a known analytical value.
For 4 4 tridiagonal linear systems, write one invariant test for a boundary or conservation relationship.
For 4 4 tridiagonal linear systems, write one negative test for malformed input.
For 4 4 tridiagonal linear systems, store the configuration hash beside the output artifact.
For 4 4 tridiagonal linear systems, reproduce the calculation from a clean checkout before interpreting it.
For 4 4 tridiagonal linear systems, finish by stating the evidence threshold required for a stronger claim.
