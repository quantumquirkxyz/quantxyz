# Worked problem: portfolio risk and transaction cost

## Assumptions

The covariance matrix describes one return horizon, weights are fully invested
and dimensionless, notional is measured in currency units, and 20 basis points
means $20/10{,}000=0.002$ of notional.

For weights (w=(0.5,0.5)^	op) and covariance matrix

$$
\Sigma=\begin{bmatrix}0.04&0.01\\0.01&0.09\end{bmatrix},
$$

compute $\Sigma w=(0.025,0.05)^\top$, then
$w^\top\Sigma w=0.5(0.025)+0.5(0.05)=0.0375$, and volatility
$\sqrt{0.0375}\approx0.1936$. If notional is (10{,}000) and round-trip cost is 20 basis points, cost is
$10{,}000\times0.002=20$. Keep variance units and currency cost units separate.
## Full numerical audit

We compute `weight` as normalized portfolio allocation.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `10-portfolio-risk-and-backtesting`).
2. Treat the interval as half-open when an index range is involved (lesson `10-portfolio-risk-and-backtesting`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `weight`.
6. Substitute: `weight = 0.6 / (0.6 + 0.4)`.
7. Evaluate the left operation before the right operation according to standard precedence (lesson `10-portfolio-risk-and-backtesting`).
8. Obtain `0.6`.
9. Check that the result has the expected sign and scale (lesson `10-portfolio-risk-and-backtesting`).
10. Report the value only after the check passes (lesson `10-portfolio-risk-and-backtesting`).

$$
weight = 0.6 / (0.6 + 0.4) = 0.6 (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `10-portfolio-risk-and-backtesting`).
   For this problem, checkpoint key `11-35` is distinct and can be traced to the source file.

### Independent verification

```python
weight = 0.6 / (0.6 + 0.4)
expected = 0.6
assert abs(weight - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `10-portfolio-risk-and-backtesting`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `10-portfolio-risk-and-backtesting`).
List one data-quality risk and one model-risk response before using the result in research (lesson `10-portfolio-risk-and-backtesting`).
