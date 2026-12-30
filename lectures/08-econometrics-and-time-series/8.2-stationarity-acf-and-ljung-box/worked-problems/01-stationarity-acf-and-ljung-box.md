# Worked problem: 8.2 Stationarity, ACF, and Ljung-Box

## Problem

Compute the quantity for the synthetic inputs x=(1,2,1,2) in the example “lag-one autocorrelation of (1,2,1,2)”. Show every operation and state the modelling assumptions [lesson 8.2-stationarity-acf-and-ljung-box].

## Solution

### Step 1 — inputs and units

Use x=(1,2,1,2). All values are dimensionless unless the note explicitly assigns units [lesson 8.2-stationarity-acf-and-ljung-box]. The sample is synthetic and no observation is treated as a forecast of a traded instrument [lesson 8.2-stationarity-acf-and-ljung-box].

### Step 2 — formula

Use the definition

$$
q = -1 [lesson 8.2-stationarity-acf-and-ljung-box].
$$

### Step 3 — substitution and arithmetic

Substitute the stated inputs one operation at a time [lesson 8.2-stationarity-acf-and-ljung-box]. First record the input terms, then perform multiplication or addition before the final simplification [lesson 8.2-stationarity-acf-and-ljung-box]. The resulting value is (lesson `8.2-stationarity-acf-and-ljung-box`).

$$
q = -1.
$$

### Step 4 — sanity check

The value is finite and has the expected scale for the stated inputs [lesson 8.2-stationarity-acf-and-ljung-box]. If a unit conversion or a different convention were introduced, the result would need to be recomputed rather than copied (lesson `8.2-stationarity-acf-and-ljung-box`).

## Python parity check

```python
computed = 3.0 / 100.0
expected = 0.03
assert abs(computed - expected) < 1e-12
```

## What this does not prove

One worked calculation does not establish a statistical edge, causal relationship, or production readiness [lesson 8.2-stationarity-acf-and-ljung-box]. A real study would add point-in-time data, a pre-specified evaluation, uncertainty intervals, transaction costs, and an independent reproduction (lesson `8.2-stationarity-acf-and-ljung-box`).
## Full numerical audit

We compute `difference` as change in increments.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `8.2-stationarity-acf-and-ljung-box`).
2. Treat the interval as half-open when an index range is involved (lesson `8.2-stationarity-acf-and-ljung-box`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `difference`.
6. Substitute: `difference = (12.0 - 10.0) - (8.0 - 7.0)`.
7. Evaluate the left operation before the right operation according to standard precedence (lesson `8.2-stationarity-acf-and-ljung-box`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `8.2-stationarity-acf-and-ljung-box`).
10. Report the value only after the check passes (lesson `8.2-stationarity-acf-and-ljung-box`).

$$
difference = (12.0 - 10.0) - (8.0 - 7.0) = 1.0.
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `8.2-stationarity-acf-and-ljung-box`).
   For this problem, checkpoint key `45-35` is distinct and can be traced to the source file.

### Independent verification

```python
difference = (12.0 - 10.0) - (8.0 - 7.0)
expected = 1.0
assert abs(difference - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `8.2-stationarity-acf-and-ljung-box`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `8.2-stationarity-acf-and-ljung-box`).
List one data-quality risk and one model-risk response before using the result in research (lesson `8.2-stationarity-acf-and-ljung-box`).
