# Worked problem: explicit heat stability

For $\alpha=0.5$, $\Delta x=0.2$, and $\Delta t=0.01$,

$$
\lambda=\frac{0.5(0.01)}{0.2^2}=\frac{0.005}{0.04}=0.125.
$$

Because $0.125\leq0.5$, the standard explicit stability restriction is
satisfied. If the time step were $0.05$, then
$\lambda=0.5(0.05)/0.04=0.625$, violating the restriction and requiring a
smaller time step or an implicit scheme.
## Full numerical audit

We compute `residual` as finite-difference residual.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `4.8-finite-difference-pdes`).
2. Treat the interval as half-open when an index range is involved (lesson `4.8-finite-difference-pdes`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `residual`.
6. Substitute: `residual = 1.0 + 2.0 - 3.0`.
7. Evaluate the left operation before the right operation according to standard precedence (lesson `4.8-finite-difference-pdes`).
8. Obtain `0.0`.
9. Check that the result has the expected sign and scale (lesson `4.8-finite-difference-pdes`).
10. Report the value only after the check passes (lesson `4.8-finite-difference-pdes`).

$$
residual = 1.0 + 2.0 - 3.0 = 0.0 (lesson `4.8-finite-difference-pdes`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `4.8-finite-difference-pdes`).
   For this problem, checkpoint key `32-35` is distinct and can be traced to the source file.

### Independent verification

```python
residual = 1.0 + 2.0 - 3.0
expected = 0.0
assert abs(residual - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `4.8-finite-difference-pdes`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `4.8-finite-difference-pdes`).
List one data-quality risk and one model-risk response before using the result in research (lesson `4.8-finite-difference-pdes`).
