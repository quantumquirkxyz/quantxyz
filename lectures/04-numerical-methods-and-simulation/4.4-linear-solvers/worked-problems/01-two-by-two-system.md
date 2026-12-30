# Worked problem: a small linear system

Solve

$$
2x-y=1,\qquad -x+2y=1.
$$

Multiply the first equation by $1/2$ and add it to the second:

$$
(-x+2y)+(x-0.5y)=1+0.5,
$$

so $1.5y=1.5$ and $y=1$. Substitute into the first equation:
$2x-1=1$, hence $2x=2$ and $x=1$. Direct substitution verifies both residuals
are zero.
## Full numerical audit

We compute `quantity` as normalized calculation for 4.4-linear-solvers.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `4.4-linear-solvers`).
2. Treat the interval as half-open when an index range is involved (lesson `4.4-linear-solvers`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `4.4-linear-solvers`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `4.4-linear-solvers`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `4.4-linear-solvers`).
10. Report the value only after the check passes (lesson `4.4-linear-solvers`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `4.4-linear-solvers`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `4.4-linear-solvers`).
   For this problem, checkpoint key `30-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `4.4-linear-solvers`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `4.4-linear-solvers`).
List one data-quality risk and one model-risk response before using the result in research (lesson `4.4-linear-solvers`).
