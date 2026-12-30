# Exponential Hawkes clustering

## Objective
Connect the implementation to a financial model and expose its assumptions.

## Derivation
The central relation is $\lambda_t=\mu+\sum_{\tau_i<t}\alpha e^{-\beta(t-\tau_i)}$. It is a transform, transition law, or risk functional whose numerical approximation must preserve units and limiting cases.

## Worked synthetic example
Use a fixed seed, finite grid, and explicit parameter table. Compare the numerical result with a limiting case whenever one is available.

## Limitations
This educational example uses synthetic data. It does not establish a live trading edge; calibration, costs, capacity, and model risk remain open questions.

## Competence check
Change one parameter and explain which term in the equation changes first.
