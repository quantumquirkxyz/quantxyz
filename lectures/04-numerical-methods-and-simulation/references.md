# Numerical Methods and Simulation References

- Higham, D. J. (2001). An algorithmic introduction to numerical simulation of stochastic differential equations. *SIAM Review*, 43(3), 525–546. [DOI](https://doi.org/10.1137/S0036144500378302)
- Kloeden, P. E., & Platen, E. (1992). *Numerical Solution of Stochastic Differential Equations*. Springer. [Publisher](https://link.springer.com/book/10.1007/978-3-662-12616-5)
- Glasserman, P. (2004). *Monte Carlo Methods in Financial Engineering*. Springer. [Publisher](https://link.springer.com/book/10.1007/978-0-387-21617-1)
- Press, W. H., et al. (2007). *Numerical Recipes* (3rd ed.). Cambridge University Press. [Publisher](https://numerical.recipes/)
- NumPy documentation. [Random sampling and numerical routines](https://numpy.org/doc/stable/)
- SciPy documentation. [Numerical integration and optimization](https://docs.scipy.org/doc/scipy/)

Examples are self-contained and use no downloaded data.

## How to use the library

Higham's paper and Kloeden--Platen should be read before implementing an SDE
scheme: they distinguish strong and weak convergence and make clear which
quantity the discretization is expected to approximate. Glasserman is the
reference for Monte Carlo estimators, variance reduction, confidence intervals,
and the distinction between sampling error and model error. Press et al. is a
useful implementation companion, but numerical recipes are algorithms rather
than a substitute for a stability argument.

For each numerical experiment, record the following in the notebook or report:

1. the exact or high-precision reference value;
2. the discretization, tolerance, and stopping rule;
3. the random seed and number of replications;
4. the observed error and an uncertainty interval; and
5. a limiting or pathological case, such as a stiff equation or nearly
   singular matrix.

The correct conclusion is conditional. A decreasing Monte Carlo error curve
supports the estimator's finite-sample behavior under the fixture; it does not
validate a financial model, a market-data feed, or a production calibration.
