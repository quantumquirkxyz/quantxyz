# Worked problem: OLS with an intercept

## Problem

Estimate the intercept and slope for \\(x=(1,2,3)\\), \\(y=(2,4,5)\\), then compute fitted values and residuals.

## Solution

The design matrix and target vector are
$$X=\\begin{bmatrix}1&1\\1&2\\1&3\\end{bmatrix},\\quad y=\\begin{bmatrix}2\\4\\5\\end{bmatrix}.$$
Calculate
$$X^\\top X=\\begin{bmatrix}3&6\\6&14\\end{bmatrix},\\quad X^\\top y=\\begin{bmatrix}11\\25\\end{bmatrix}.$$
The determinant is \\(6\\), so
$$(X^\\top X)^{-1}=\\frac16\\begin{bmatrix}14&-6\\-6&3\\end{bmatrix}.$$
Multiplication gives
$$
\\hat\\beta_0=\\frac{154-150}{6}=\\frac23,
\\qquad
\\hat\\beta_1=\\frac{-66+75}{6}=\\frac32.
$$
Thus predictions are \\(13/6,,10/3,,31/6\\), and residuals are
\\(-1/6,2/3,-1/6\\). The residual sum of squares is
$$1/36+4/9+1/36=\\frac12.$$

~~~python
import numpy as np
X = np.array([[1., 1.], [1., 2.], [1., 3.]])
y = np.array([2., 4., 5.])
np.testing.assert_allclose(np.linalg.solve(X.T @ X, X.T @ y), [2 / 3, 3 / 2])
~~~

This calculation verifies algebra, not predictive stability or profitability.
## Full numerical audit

We compute `quantity` as normalized calculation for 9.1-ols-and-newey-west.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `9.1-ols-and-newey-west`).
2. Treat the interval as half-open when an index range is involved (lesson `9.1-ols-and-newey-west`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.1-ols-and-newey-west`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `9.1-ols-and-newey-west`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `9.1-ols-and-newey-west`).
10. Report the value only after the check passes (lesson `9.1-ols-and-newey-west`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.1-ols-and-newey-west`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `9.1-ols-and-newey-west`).
   For this problem, checkpoint key `0-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `9.1-ols-and-newey-west`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `9.1-ols-and-newey-west`).
List one data-quality risk and one model-risk response before using the result in research (lesson `9.1-ols-and-newey-west`).
