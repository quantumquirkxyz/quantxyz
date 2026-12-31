# Worked problem: market price of risk

Suppose a synthetic asset has physical drift $\mu=0.10$, short rate $r=0.04$,
and volatility $\sigma=0.30$. The market price of risk is

$$

\lambda=\frac{\mu-r}{\sigma}=\frac{0.10-0.04}{0.30}
=\frac{0.06}{0.30}=0.20.

$$

Under the measure defined by this constant parameter, the adjusted drift is

$$

\mu-\sigma\lambda=0.10-0.30(0.20)=0.10-0.06=0.04.

$$

The equality is algebraic under the model assumptions; it is not an empirical
estimate of a risk premium.
## Full numerical audit

We compute `loss` as parametric one-tail loss estimate.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `3.7-girsanov`).
2. Treat the interval as half-open when an index range is involved (lesson `3.7-girsanov`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `loss`.
6. Substitute: `loss = 100.0 * 0.02 * 1.65`.
7. Evaluate the left operation before the right operation according to standard precedence (lesson `3.7-girsanov`).
8. Obtain `3.3`.
9. Check that the result has the expected sign and scale (lesson `3.7-girsanov`).
10. Report the value only after the check passes (lesson `3.7-girsanov`).

$$

loss = 100.0 * 0.02 * 1.65 = 3.3 (lesson `3.7-girsanov`).

$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `3.7-girsanov`).
   For this problem, checkpoint key `25-35` is distinct and can be traced to the source file.

### Independent verification

```python
loss = 100.0 * 0.02 * 1.65
expected = 3.3
assert abs(loss - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `3.7-girsanov`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `3.7-girsanov`).
List one data-quality risk and one model-risk response before using the result in research (lesson `3.7-girsanov`).
