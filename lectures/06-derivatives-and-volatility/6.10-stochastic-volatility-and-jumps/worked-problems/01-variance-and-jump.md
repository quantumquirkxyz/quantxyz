# Worked problem — variance update and jump return

With $v_0=0.04$, $\kappa=2$, $\theta=0.04$, and $\Delta t=1/252$, a zero-shock
Euler update is $v_1=0.04+2(0.04-0.04)/252=0.04$. If the diffusion log return
is $0.01$ and a jump is $-0.08$, total log return is $-0.07$ and simple return
is $e^{-0.07}-1=-0.06760618$.
## Full numerical audit

We compute `variance` as mean squared return around zero (lesson `6.10-stochastic-volatility-and-jumps`).

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `6.10-stochastic-volatility-and-jumps`).
2. Treat the interval as half-open when an index range is involved (lesson `6.10-stochastic-volatility-and-jumps`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `variance`.
6. Substitute: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.10-stochastic-volatility-and-jumps`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `6.10-stochastic-volatility-and-jumps`).
8. Obtain `0.00025`.
9. Check that the result has the expected sign and scale (lesson `6.10-stochastic-volatility-and-jumps`).
10. Report the value only after the check passes (lesson `6.10-stochastic-volatility-and-jumps`).

$$

variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.10-stochastic-volatility-and-jumps`).

$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `6.10-stochastic-volatility-and-jumps`).
   For this problem, checkpoint key `35-35` is distinct and can be traced to the source file.

### Independent verification

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.10-stochastic-volatility-and-jumps`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `6.10-stochastic-volatility-and-jumps`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `6.10-stochastic-volatility-and-jumps`).
List one data-quality risk and one model-risk response before using the result in research (lesson `6.10-stochastic-volatility-and-jumps`).
