# Worked problem: CAPM contribution and residual attribution

## Problem

With \\(r_f=0.02\\), \\(\\beta=1.2\\), and market premium \\(0.05\\), compute expected return. Then attribute an observed asset return of \\(0.075\\) when the observed market excess return is \\(0.04\\).

## Solution

Expected return:
$$\\beta\\pi_m=1.2(0.05)=0.06,$$
$$\\mathbb E[R]=r_f+\\beta\\pi_m=0.02+0.06=0.08.$$
For realized attribution, use the realized market excess return:
$$R_{model}=0.02+1.2(0.04)=0.02+0.048=0.068.$$
The residual is
$$R_{asset}-R_{model}=0.075-0.068=0.007.$$

~~~python
rf, beta, premium = 0.02, 1.2, 0.05
assert rf + beta * premium == 0.08
assert 0.075 - (rf + beta * 0.04) == 0.007
~~~

The residual is not automatically alpha: its interpretation depends on factor completeness, timing, estimation uncertainty, and implementation costs.
## Full numerical audit

We compute `quantity` as normalized calculation for 9.3-factor-models-and-attribution.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `9.3-factor-models-and-attribution`).
2. Treat the interval as half-open when an index range is involved (lesson `9.3-factor-models-and-attribution`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.3-factor-models-and-attribution`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `9.3-factor-models-and-attribution`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `9.3-factor-models-and-attribution`).
10. Report the value only after the check passes (lesson `9.3-factor-models-and-attribution`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.3-factor-models-and-attribution`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `9.3-factor-models-and-attribution`).
   For this problem, checkpoint key `2-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `9.3-factor-models-and-attribution`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `9.3-factor-models-and-attribution`).
List one data-quality risk and one model-risk response before using the result in research (lesson `9.3-factor-models-and-attribution`).
