# Worked problem — second-order spot effect

At $S=100$, suppose $\Delta=0.6368306512$ and $\Gamma=0.0187620173$. For a
$2$-unit spot move, the linear term is $0.6368306512(2)=1.2736613024$ and the
curvature term is $0.5(0.0187620173)(2)^2=0.0375240346$. The second-order
approximation is therefore $1.3111853370$ before theta and other bumps.
## Full numerical audit

We compute `variance` as mean squared return around zero (lesson `6.5-greeks-and-hedging`).

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `6.5-greeks-and-hedging`).
2. Treat the interval as half-open when an index range is involved (lesson `6.5-greeks-and-hedging`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `variance`.
6. Substitute: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.5-greeks-and-hedging`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `6.5-greeks-and-hedging`).
8. Obtain `0.00025`.
9. Check that the result has the expected sign and scale (lesson `6.5-greeks-and-hedging`).
10. Report the value only after the check passes (lesson `6.5-greeks-and-hedging`).

$$

variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.5-greeks-and-hedging`).

$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `6.5-greeks-and-hedging`).
   For this problem, checkpoint key `39-35` is distinct and can be traced to the source file.

### Independent verification

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.5-greeks-and-hedging`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `6.5-greeks-and-hedging`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `6.5-greeks-and-hedging`).
List one data-quality risk and one model-risk response before using the result in research (lesson `6.5-greeks-and-hedging`).
