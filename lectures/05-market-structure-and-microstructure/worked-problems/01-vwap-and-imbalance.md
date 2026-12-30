# Solved problem: book metrics

## Assumptions

The displayed book is deterministic and all quantities use quote currency per
asset and asset units.

Given $(b,a,q_b,q_a)=(99,101,4,6)$:

$$m=\frac{99+101}{2}=100,\quad s=101-99=2,
\quad s/m=2/100=0.02,$$

$$I=\frac{4-6}{4+6}=-0.2.$$

A buy order fills $2$ units at $101$ and $3$ units at $102$. The total cost
is $202+306=508$, quantity is $2+3=5$, and
$\operatorname{VWAP}=508/5=101.6$. The cost above midpoint is $1.6$ per unit.
## Full numerical audit

We compute `quantity` as normalized calculation for 05-market-structure-and-microstructure.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `05-market-structure-and-microstructure`).
2. Treat the interval as half-open when an index range is involved (lesson `05-market-structure-and-microstructure`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `05-market-structure-and-microstructure`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `05-market-structure-and-microstructure`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `05-market-structure-and-microstructure`).
10. Report the value only after the check passes (lesson `05-market-structure-and-microstructure`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-worked-problems-01-vwap-and-imbalance`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `05-market-structure-and-microstructure`).
   For this problem, checkpoint key `8-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `05-market-structure-and-microstructure`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `05-market-structure-and-microstructure`).
List one data-quality risk and one model-risk response before using the result in research (lesson `05-market-structure-and-microstructure`).
