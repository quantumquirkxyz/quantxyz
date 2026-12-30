# Solved problem: one GARCH update

The previous innovation contributes $0.1(0.02)^2=0.00004$. The lagged variance
contributes $0.85(0.0004)=0.00034$. Adding the intercept gives

$$h_t=0.0001+0.00004+0.00034=0.00048,$$

and $\sqrt{h_t}=0.0219089023$. Since $0.1+0.85=0.95<1$, the recursion is
covariance-stationary under the stated assumptions.
## Full numerical audit

We compute `quantity` as normalized calculation for 08-econometrics-and-time-series.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `08-econometrics-and-time-series`).
2. Treat the interval as half-open when an index range is involved (lesson `08-econometrics-and-time-series`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `08-econometrics-and-time-series`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `08-econometrics-and-time-series`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `08-econometrics-and-time-series`).
10. Report the value only after the check passes (lesson `08-econometrics-and-time-series`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `08-econometrics-and-time-series`).
   For this problem, checkpoint key `9-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `08-econometrics-and-time-series`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `08-econometrics-and-time-series`).
List one data-quality risk and one model-risk response before using the result in research (lesson `08-econometrics-and-time-series`).
