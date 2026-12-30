# Brownian bridge barrier correction

## Objective
Connect the implementation to a financial model and expose its assumptions.

## Derivation
The central relation is $P(\min X_t\le b\mid X_0,X_T)=\exp(-2(x_0-b)(x_T-b)/(\sigma^2T))$. It is a transform, transition law, or risk functional whose numerical approximation must preserve units and limiting cases.

## Worked synthetic example
Use a fixed seed, finite grid, and explicit parameter table. Compare the numerical result with a limiting case whenever one is available.

## Limitations
This educational example uses synthetic data. It does not establish a live trading edge; calibration, costs, capacity, and model risk remain open questions.

## Competence check
Change one parameter and explain which term in the equation changes first.
