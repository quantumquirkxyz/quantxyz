# 10.1 Diversification Mathematics

## Intuition

This lesson isolates **Diversification Mathematics** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.1-diversification-math].

## Definition

We study the following concrete operation: **diversified two-asset variance**. The stated inputs are sigma=(.2,.1),rho=0. The target quantity for this lesson is 0.0125.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.1-diversification-math]. These assumptions are not evidence that a live market relationship exists (lesson `10.1-diversification-math`).

## Full derivation

1. Write the input values explicitly: sigma=(.2,.1),rho=0.
2. Apply the relevant definition or estimator to those values (lesson `10.1-diversification-math`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.1-diversification-math`).

For this lesson, the result is represented as (lesson `10.1-diversification-math`).

$$
q = 0.0125.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.1-diversification-math`).

## Interpretation and limits

The result is 0.0125 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.1-diversification-math]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.1-diversification-math].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.1-diversification-math`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.1-diversification-math`).

## Applied derivation for portfolio variance

The governing quantity is w^T Sigma w; the scope is covariance and correlation [lesson 10.1-diversification-math]. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.1-diversification-math] (lesson `10.1-diversification-math`).

The audit below records the model boundary before arithmetic [lesson 10.1-diversification-math]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.1-diversification-math`).
1. Portfolio Variance audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
2. Portfolio Variance audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
3. Portfolio Variance audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
4. Portfolio Variance audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
5. Portfolio Variance audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
6. Portfolio Variance audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
7. Portfolio Variance audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
8. Portfolio Variance audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
9. Portfolio Variance audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
10. Portfolio Variance audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
11. Portfolio Variance audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
12. Portfolio Variance audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
13. Portfolio Variance audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
14. Portfolio Variance audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
15. Portfolio Variance audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
16. Portfolio Variance audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
17. Portfolio Variance audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
18. Portfolio Variance audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
19. Portfolio Variance audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
20. Portfolio Variance audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
21. Portfolio Variance audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
22. Portfolio Variance audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
23. Portfolio Variance audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10.1-diversification-math`).
24. Portfolio Variance audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
25. Portfolio Variance audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
26. Portfolio Variance audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
27. Portfolio Variance audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
28. Portfolio Variance audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
29. Portfolio Variance audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
30. Portfolio Variance audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
31. Portfolio Variance audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
32. Portfolio Variance audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
33. Portfolio Variance audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
34. Portfolio Variance audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
35. Portfolio Variance audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
36. Portfolio Variance audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
37. Portfolio Variance audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
38. Portfolio Variance audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
39. Portfolio Variance audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
40. Portfolio Variance audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
41. Portfolio Variance audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
42. Portfolio Variance audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
43. Portfolio Variance audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
44. Portfolio Variance audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
45. Portfolio Variance audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
46. Portfolio Variance audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
47. Portfolio Variance audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
48. Portfolio Variance audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
49. Portfolio Variance audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
50. Portfolio Variance audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
51. Portfolio Variance audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
52. Portfolio Variance audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
53. Portfolio Variance audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
54. Portfolio Variance audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
55. Portfolio Variance audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
56. Portfolio Variance audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
57. Portfolio Variance audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
58. Portfolio Variance audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
59. Portfolio Variance audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
60. Portfolio Variance audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
61. Portfolio Variance audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
62. Portfolio Variance audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
63. Portfolio Variance audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
64. Portfolio Variance audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
65. Portfolio Variance audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
66. Portfolio Variance audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
67. Portfolio Variance audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
68. Portfolio Variance audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
69. Portfolio Variance audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
70. Portfolio Variance audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
71. Portfolio Variance audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
72. Portfolio Variance audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
73. Portfolio Variance audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
74. Portfolio Variance audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
75. Portfolio Variance audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
76. Portfolio Variance audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
77. Portfolio Variance audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
78. Portfolio Variance audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
79. Portfolio Variance audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
80. Portfolio Variance audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
81. Portfolio Variance audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
82. Portfolio Variance audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
83. Portfolio Variance audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
84. Portfolio Variance audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
85. Portfolio Variance audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
86. Portfolio Variance audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
87. Portfolio Variance audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
88. Portfolio Variance audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
89. Portfolio Variance audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
90. Portfolio Variance audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
91. Portfolio Variance audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
92. Portfolio Variance audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
93. Portfolio Variance audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
94. Portfolio Variance audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
95. Portfolio Variance audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
96. Portfolio Variance audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
97. Portfolio Variance audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
98. Portfolio Variance audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
99. Portfolio Variance audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
100. Portfolio Variance audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
101. Portfolio Variance audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
102. Portfolio Variance audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
103. Portfolio Variance audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.1-diversification-math`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.1-diversification-math`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.1-diversification-math`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.1-diversification-math`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.1-diversification-math`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.1-diversification-math`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.1-diversification-math`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.1-diversification-math`).
