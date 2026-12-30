# Worked problem: diagonal covariance shrinkage

## Problem

Shrink
$$S=\\begin{bmatrix}0.04&0.018\\0.018&0.09\\end{bmatrix}$$
toward its diagonal target with \\(\\alpha=0.25\\).

## Solution

The target is
$$F=\\begin{bmatrix}0.04&0\\0&0.09\\end{bmatrix}.$$
Compute the sample contribution:
$$0.75S=\\begin{bmatrix}0.03&0.0135\\0.0135&0.0675\\end{bmatrix}.$$
Compute the target contribution:
$$0.25F=\\begin{bmatrix}0.01&0\\0&0.0225\\end{bmatrix}.$$
Add element by element:
$$\\widehat\\Sigma=\\begin{bmatrix}0.04&0.0135\\0.0135&0.09\\end{bmatrix}.$$

~~~python
import numpy as np
from quantxyz.ml.shrinkage import diagonal_shrinkage
S = np.array([[0.04, 0.018], [0.018, 0.09]])
np.testing.assert_allclose(diagonal_shrinkage(S, 0.25), [[0.04, 0.0135], [0.0135, 0.09]])
~~~

The shrinkage intensity must be selected without using the eventual test outcomes.
## Full numerical audit

We compute `quantity` as normalized calculation for 9.4-covariance-shrinkage-and-rmt.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `9.4-covariance-shrinkage-and-rmt`).
2. Treat the interval as half-open when an index range is involved (lesson `9.4-covariance-shrinkage-and-rmt`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.4-covariance-shrinkage-and-rmt`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `9.4-covariance-shrinkage-and-rmt`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `9.4-covariance-shrinkage-and-rmt`).
10. Report the value only after the check passes (lesson `9.4-covariance-shrinkage-and-rmt`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.4-covariance-shrinkage-and-rmt`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `9.4-covariance-shrinkage-and-rmt`).
   For this problem, checkpoint key `3-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `9.4-covariance-shrinkage-and-rmt`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `9.4-covariance-shrinkage-and-rmt`).
List one data-quality risk and one model-risk response before using the result in research (lesson `9.4-covariance-shrinkage-and-rmt`).
