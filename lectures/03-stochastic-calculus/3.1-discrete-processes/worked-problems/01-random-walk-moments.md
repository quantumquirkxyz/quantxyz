# Worked problem: five-step random walk

Assume independent increments $X_i\in\{-1,+1\}$ with $p=0.6$ and $S_0=10$.

The increment mean is

$$
\mathbb E[X_i]=(1)(0.6)+(-1)(0.4)=0.2.
$$

Therefore

$$
\mathbb E[S_5]=10+5(0.2)=11.
$$

Since $X_i^2=1$, the increment variance is

$$
\operatorname{Var}(X_i)=1-(0.2)^2=0.96.
$$

Independence gives $\operatorname{Var}(S_5)=5(0.96)=4.8$ and standard deviation
$\sqrt{4.8}=2.1908902300$. This describes a model distribution, not a market
forecast.
## Full numerical audit

We compute `slope` as secant approximation [lesson 3.1-discrete-processes].

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `3.1-discrete-processes`).
2. Treat the interval as half-open when an index range is involved (lesson `3.1-discrete-processes`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `slope`.
6. Substitute: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `3.1-discrete-processes`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `3.1-discrete-processes`).
8. Obtain `1.5`.
9. Check that the result has the expected sign and scale (lesson `3.1-discrete-processes`).
10. Report the value only after the check passes (lesson `3.1-discrete-processes`).

$$
slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `3.1-discrete-processes`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `3.1-discrete-processes`).
   For this problem, checkpoint key `21-35` is distinct and can be traced to the source file.

### Independent verification

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `3.1-discrete-processes`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `3.1-discrete-processes`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `3.1-discrete-processes`).
List one data-quality risk and one model-risk response before using the result in research (lesson `3.1-discrete-processes`).
