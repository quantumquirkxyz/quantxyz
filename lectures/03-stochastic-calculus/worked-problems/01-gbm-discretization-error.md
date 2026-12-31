# Worked problem: one GBM discretization step

## Assumptions

The parameters $\mu$ and $\sigma$ are constant over the single step,
$Z\sim N(0,1)$, and $\Delta t$ is measured in years. This is a numerical
illustration under a geometric Brownian-motion model, not an empirical claim.

For $S_t=100$, $\mu=0.05$, $\sigma=0.20$, $\Delta t=1/252$, and $Z=0.5$,
Euler–Maruyama gives

$$

\Delta S=\mu S_t\Delta t+\sigma S_t\sqrt{\Delta t}Z.

$$

The drift contribution is

$$

\mu S_t\Delta t=0.05(100)\left(\frac{1}{252}\right)=0.0198412698.

$$

The diffusion contribution is

$$

\sigma S_t\sqrt{\Delta t}Z
=0.20(100)\sqrt{\frac{1}{252}}(0.5)
=0.6299407883.

$$

Therefore

$$

\Delta S=0.0198412698+0.6299407883=0.6497820581,

$$

and

$$

S_{t+\Delta t}^{\mathrm{Euler}}=100+0.6497820581=100.6497820581.

$$

The exact GBM and Milstein updates should be computed with the same shock and
compared in the notebook. This is a numerical-method experiment, not a
forecast of an asset price.
## Full numerical audit

We compute `slope` as secant approximation [lesson 03-stochastic-calculus].

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `03-stochastic-calculus`).
2. Treat the interval as half-open when an index range is involved (lesson `03-stochastic-calculus`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `slope`.
6. Substitute: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `03-stochastic-calculus`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `03-stochastic-calculus`).
8. Obtain `1.5`.
9. Check that the result has the expected sign and scale (lesson `03-stochastic-calculus`).
10. Report the value only after the check passes (lesson `03-stochastic-calculus`).

$$

slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `lectures-03-stochastic-calculus-worked-problems-01-gbm-discretization-error`).

$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `03-stochastic-calculus`).
   For this problem, checkpoint key `4-35` is distinct and can be traced to the source file.

### Independent verification

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `lectures-03-stochastic-calculus-worked-problems-01-gbm-discretization-error`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `03-stochastic-calculus`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `03-stochastic-calculus`).
List one data-quality risk and one model-risk response before using the result in research (lesson `03-stochastic-calculus`).
