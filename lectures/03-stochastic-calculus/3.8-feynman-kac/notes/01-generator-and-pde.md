# 3.8 Generators, Fokker–Planck, and Feynman–Kac

## 1. Intuition and purpose

An SDE describes random paths. A generator describes the instantaneous change
of expected test functions, while a forward equation evolves densities and a
backward equation evolves values. Feynman–Kac connects discounted expectations
to PDE solutions used in pricing.

## 2. Prerequisites and diagram

Assume Itô's lemma and conditional expectations.

```mermaid
flowchart TD
    A[SDE coefficients] --> B[Generator]
    B --> C[Forward density equation]
    B --> D[Backward value equation]
    D --> E[Discounted expectation]
```

## 3. Generator

For $dX_t=a(X_t,t)\,dt+b(X_t,t)\,dW_t$ and smooth $f$,

$$

\mathcal Lf=a f_x+\frac12b^2f_{xx}.

$$

The forward density $p$ satisfies

$$

\partial_t p=-\partial_x(ap)+\frac12\partial_{xx}(b^2p).

$$

The backward value $u$ satisfies $u_t+\mathcal Lu=0$ in the simplest
undiscounted terminal-value problem.

## 4. Feynman–Kac form

For short rate $r$ and terminal payoff $g$, define

$$

u(t,x)=\mathbb E_{t,x}\left[e^{-\int_t^T r_s\,ds}g(X_T)\right].

$$

Under regularity and boundary conditions, $u$ solves

$$

u_t+\mathcal Lu-r u=0,\qquad u(T,x)=g(x).

$$

## 5. Worked numbers

For deterministic drift $a=0.1$, zero diffusion, and $f(x)=x^2$, the generator
is $\mathcal Lf=0.1(2x)=0.2x$. At $x=3$, the instantaneous expected change is
$0.2(3)=0.6$ per unit time.

## 6. Pitfalls

Forward and backward equations use different derivatives and boundary
conditions. A PDE identity requires regularity and a well-posed domain; a formal
substitution alone is not a proof.

## 7. Code bridge

The finite-difference pricing module is a numerical backward-PDE example. Its
grid must be checked for stability and convergence against a reference.

## Beginner bridge for 3.8 Generators, Fokker–Planck, and Feynman–Kac

The lesson on 3 8 generators fokker planck and feynman kac asks which observable or state variable is being measured.
For 3 8 generators fokker planck and feynman kac, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 3 8 generators fokker planck and feynman kac should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 3 8 generators fokker planck and feynman kac] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 3 8 generators fokker planck and feynman kac, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 3 8 generators fokker planck and feynman kac connected to the research question.

### Numerical bridge

For 3 8 generators fokker planck and feynman kac, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 3 8 generators fokker planck and feynman kac is one unit, while the relative change is $1/9=0.1111$.
For 3 8 generators fokker planck and feynman kac, this distinction matters whenever scale or units affect interpretation.

For 3 8 generators fokker planck and feynman kac, the hand calculation is

$$

\Delta x=(10)-9=1.

$$

For 3 8 generators fokker planck and feynman kac, the limiting case is obtained by setting the perturbation to zero.
The expected output for 3 8 generators fokker planck and feynman kac is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 3 8 generators fokker planck and feynman kac, record the sampling frequency and timezone before calculating.
For 3 8 generators fokker planck and feynman kac, record whether observations are synthetic, historical, or live.
For 3 8 generators fokker planck and feynman kac, state whether parameters are known, estimated, or calibrated.
For 3 8 generators fokker planck and feynman kac, state which data were available at the decision timestamp.
For 3 8 generators fokker planck and feynman kac, declare the currency, unit scale, and annualization convention.
For 3 8 generators fokker planck and feynman kac, distinguish a conditional model statement from an empirical claim.
For 3 8 generators fokker planck and feynman kac, write the boundary case that should be true at zero exposure.
For 3 8 generators fokker planck and feynman kac, write the perturbation whose direction has a known interpretation.
For 3 8 generators fokker planck and feynman kac, store the configuration and random seed when randomness is used.
For 3 8 generators fokker planck and feynman kac, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 3 8 generators fokker planck and feynman kac | Failure signal | 3 8 generators fokker planck and feynman kac |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 3 8 generators fokker planck and feynman kac |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 3 8 generators fokker planck and feynman kac |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 3 8 generators fokker planck and feynman kac |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 3 8 generators fokker planck and feynman kac |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 3 8 generators fokker planck and feynman kac |

### Implementation bridge

For 3 8 generators fokker planck and feynman kac, connect the equation to the matching function under `src/quantxyz/`.
For 3 8 generators fokker planck and feynman kac, test one analytical value and one invalid input. For 3 8 generators fokker planck and feynman kac, compare
the library output with an independently written reference, not a copied expression.
For 3 8 generators fokker planck and feynman kac, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 3 8 generators fokker planck and feynman kac, a plausible result can still fail because the sample was revised after
the decision time. For 3 8 generators fokker planck and feynman kac, dependence can invalidate an independent-error
formula. For 3 8 generators fokker planck and feynman kac, omitted fees or constraints can reverse an economic conclusion.
For 3 8 generators fokker planck and feynman kac, a calibrated parameter can fit the sample while failing out of sample.
For 3 8 generators fokker planck and feynman kac, synthetic data can verify a code path but cannot prove a market edge.
For 3 8 generators fokker planck and feynman kac, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 3 8 generators fokker planck and feynman kac, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 3 8 generators fokker planck and feynman kac, recompute the example after increasing the reference input by 10%.
For 3 8 generators fokker planck and feynman kac, explain whether the absolute and relative conclusions agree. For
3 8 generators fokker planck and feynman kac, add a test for the zero-input boundary and one test for a non-finite value.
For 3 8 generators fokker planck and feynman kac, finish with one sentence describing what this note does not prove.

## Additional worked checks for 3.8 Generators, Fokker–Planck, and Feynman–Kac

For 3 8 generators fokker planck and feynman kac, calculate the output with the reference input and write the unit beside the result.
For 3 8 generators fokker planck and feynman kac, repeat the calculation after increasing the first input by one percent.
For 3 8 generators fokker planck and feynman kac, compare the absolute response with the response measured in relative units.
For 3 8 generators fokker planck and feynman kac, identify the parameter that controls scale and the parameter that controls direction.
For 3 8 generators fokker planck and feynman kac, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 3 8 generators fokker planck and feynman kac, verify that the data timestamp precedes the decision timestamp.
For 3 8 generators fokker planck and feynman kac, test a zero-exposure case and record the expected limiting value.
For 3 8 generators fokker planck and feynman kac, test a negative or invalid input and require an explicit failure.
For 3 8 generators fokker planck and feynman kac, inspect whether rounding changes the sign of the final quantity.
For 3 8 generators fokker planck and feynman kac, preserve the unrounded intermediate value in the notebook output.
For 3 8 generators fokker planck and feynman kac, compare the implementation with a second independently written calculation.
For 3 8 generators fokker planck and feynman kac, report the tolerance before comparing floating-point values.
For 3 8 generators fokker planck and feynman kac, record the random seed only when a random draw is actually used.
For 3 8 generators fokker planck and feynman kac, document the sample frequency and timezone in the experiment metadata.
For 3 8 generators fokker planck and feynman kac, distinguish a model assumption from a fact observed in data.
For 3 8 generators fokker planck and feynman kac, explain which failure mode would make the formula economically misleading.
For 3 8 generators fokker planck and feynman kac, add a sensitivity row for a small positive perturbation.
For 3 8 generators fokker planck and feynman kac, add a sensitivity row for a small negative perturbation.
For 3 8 generators fokker planck and feynman kac, verify that units remain consistent after annualization or rescaling.
For 3 8 generators fokker planck and feynman kac, state whether dependence between observations changes the uncertainty calculation.
For 3 8 generators fokker planck and feynman kac, identify a possible look-ahead path and the timestamp check that blocks it.
For 3 8 generators fokker planck and feynman kac, identify a possible survivorship path and the universe check that blocks it.
For 3 8 generators fokker planck and feynman kac, state what synthetic data can test and what it cannot establish.
For 3 8 generators fokker planck and feynman kac, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 3 8 generators fokker planck and feynman kac, write one unit test for a known analytical value.
For 3 8 generators fokker planck and feynman kac, write one invariant test for a boundary or conservation relationship.
For 3 8 generators fokker planck and feynman kac, write one negative test for malformed input.
For 3 8 generators fokker planck and feynman kac, store the configuration hash beside the output artifact.
For 3 8 generators fokker planck and feynman kac, reproduce the calculation from a clean checkout before interpreting it.
For 3 8 generators fokker planck and feynman kac, finish by stating the evidence threshold required for a stronger claim.
