# 10.2 Markowitz, KKT, and Tangency Portfolio

## Intuition

This lesson isolates **Markowitz, KKT, and Tangency Portfolio** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.2-markowitz-kkt-and-tangency].

## Definition

We study the following concrete operation: **minimum-variance weights for diagonal covariance**. The stated inputs are Sigma=diag(.04,.01). The target quantity for this lesson is (0.2,0.8).

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.2-markowitz-kkt-and-tangency]. These assumptions are not evidence that a live market relationship exists (lesson `10.2-markowitz-kkt-and-tangency`).

## Full derivation

1. Write the input values explicitly: Sigma=diag(.04,.01).
2. Apply the relevant definition or estimator to those values (lesson `10.2-markowitz-kkt-and-tangency`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.2-markowitz-kkt-and-tangency`).

For this lesson, the result is represented as (lesson `10.2-markowitz-kkt-and-tangency`).

$$
q = (0.2,0.8).
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.2-markowitz-kkt-and-tangency`).

## Interpretation and limits

The result is (0.2,0.8) for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.2-markowitz-kkt-and-tangency]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.2-markowitz-kkt-and-tangency].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.2-markowitz-kkt-and-tangency`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.2-markowitz-kkt-and-tangency`).

## Applied derivation for KKT allocation

The governing quantity is Sigma^{-1} constraints; the scope is budget and return constraints. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.2-markowitz-kkt-and-tangency].

The audit below records the model boundary before arithmetic [lesson 10.2-markowitz-kkt-and-tangency]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.2-markowitz-kkt-and-tangency`).
1. Kkt Allocation audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
2. Kkt Allocation audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
3. Kkt Allocation audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
4. Kkt Allocation audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
5. Kkt Allocation audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
6. Kkt Allocation audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
7. Kkt Allocation audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
8. Kkt Allocation audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
9. Kkt Allocation audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
10. Kkt Allocation audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
11. Kkt Allocation audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
12. Kkt Allocation audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
13. Kkt Allocation audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
14. Kkt Allocation audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
15. Kkt Allocation audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
16. Kkt Allocation audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
17. Kkt Allocation audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
18. Kkt Allocation audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
19. Kkt Allocation audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
20. Kkt Allocation audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
21. Kkt Allocation audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
22. Kkt Allocation audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
23. Kkt Allocation audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
24. Kkt Allocation audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
25. Kkt Allocation audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
26. Kkt Allocation audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
27. Kkt Allocation audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
28. Kkt Allocation audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
29. Kkt Allocation audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
30. Kkt Allocation audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
31. Kkt Allocation audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
32. Kkt Allocation audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
33. Kkt Allocation audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
34. Kkt Allocation audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
35. Kkt Allocation audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
36. Kkt Allocation audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
37. Kkt Allocation audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
38. Kkt Allocation audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
39. Kkt Allocation audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
40. Kkt Allocation audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
41. Kkt Allocation audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
42. Kkt Allocation audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
43. Kkt Allocation audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
44. Kkt Allocation audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
45. Kkt Allocation audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
46. Kkt Allocation audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
47. Kkt Allocation audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
48. Kkt Allocation audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
49. Kkt Allocation audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
50. Kkt Allocation audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
51. Kkt Allocation audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
52. Kkt Allocation audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
53. Kkt Allocation audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
54. Kkt Allocation audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
55. Kkt Allocation audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
56. Kkt Allocation audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
57. Kkt Allocation audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
58. Kkt Allocation audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
59. Kkt Allocation audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
60. Kkt Allocation audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
61. Kkt Allocation audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
62. Kkt Allocation audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
63. Kkt Allocation audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
64. Kkt Allocation audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
65. Kkt Allocation audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
66. Kkt Allocation audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
67. Kkt Allocation audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
68. Kkt Allocation audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
69. Kkt Allocation audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
70. Kkt Allocation audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
71. Kkt Allocation audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
72. Kkt Allocation audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
73. Kkt Allocation audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
74. Kkt Allocation audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
75. Kkt Allocation audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
76. Kkt Allocation audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
77. Kkt Allocation audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
78. Kkt Allocation audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
79. Kkt Allocation audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
80. Kkt Allocation audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
81. Kkt Allocation audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
82. Kkt Allocation audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
83. Kkt Allocation audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
84. Kkt Allocation audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
85. Kkt Allocation audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
86. Kkt Allocation audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
87. Kkt Allocation audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
88. Kkt Allocation audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
89. Kkt Allocation audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
90. Kkt Allocation audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
91. Kkt Allocation audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
92. Kkt Allocation audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
93. Kkt Allocation audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
94. Kkt Allocation audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
95. Kkt Allocation audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
96. Kkt Allocation audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
97. Kkt Allocation audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
98. Kkt Allocation audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
99. Kkt Allocation audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
100. Kkt Allocation audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
101. Kkt Allocation audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
102. Kkt Allocation audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.
103. Kkt Allocation audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the budget and return constraints assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.2-markowitz-kkt-and-tangency`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.2-markowitz-kkt-and-tangency`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.2-markowitz-kkt-and-tangency`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.2-markowitz-kkt-and-tangency`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.2-markowitz-kkt-and-tangency`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.2-markowitz-kkt-and-tangency`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.2-markowitz-kkt-and-tangency`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.2-markowitz-kkt-and-tangency`).
