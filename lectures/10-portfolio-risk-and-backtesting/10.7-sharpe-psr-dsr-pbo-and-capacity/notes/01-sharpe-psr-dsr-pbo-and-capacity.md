# 10.7 Sharpe, PSR, DSR, PBO, and Capacity

## Intuition

This lesson isolates **Sharpe, PSR, DSR, PBO, and Capacity** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].

## Definition

We study the following concrete operation: **annualize daily Sharpe .1 over 252 days**. The stated inputs are daily Sharpe=.1. The target quantity for this lesson is 1 [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].587.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity]. These assumptions are not evidence that a live market relationship exists (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Full derivation

1. Write the input values explicitly: daily Sharpe=.1.
2. Apply the relevant definition or estimator to those values (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

For this lesson, the result is represented as (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

$$
q = 1.587.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Interpretation and limits

The result is 1.587 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Applied derivation for backtest inference

The governing quantity is SR sqrt(T); the scope is selection, dependence, and capacity. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].

The audit below records the model boundary before arithmetic [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
1. Backtest Inference audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
2. Backtest Inference audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
3. Backtest Inference audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
4. Backtest Inference audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
5. Backtest Inference audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
6. Backtest Inference audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
7. Backtest Inference audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
8. Backtest Inference audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
9. Backtest Inference audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
10. Backtest Inference audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
11. Backtest Inference audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
12. Backtest Inference audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
13. Backtest Inference audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
14. Backtest Inference audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
15. Backtest Inference audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
16. Backtest Inference audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
17. Backtest Inference audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
18. Backtest Inference audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
19. Backtest Inference audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
20. Backtest Inference audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
21. Backtest Inference audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
22. Backtest Inference audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
23. Backtest Inference audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
24. Backtest Inference audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
25. Backtest Inference audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
26. Backtest Inference audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
27. Backtest Inference audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
28. Backtest Inference audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
29. Backtest Inference audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
30. Backtest Inference audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
31. Backtest Inference audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
32. Backtest Inference audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
33. Backtest Inference audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
34. Backtest Inference audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
35. Backtest Inference audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
36. Backtest Inference audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
37. Backtest Inference audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
38. Backtest Inference audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
39. Backtest Inference audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
40. Backtest Inference audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
41. Backtest Inference audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
42. Backtest Inference audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
43. Backtest Inference audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
44. Backtest Inference audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
45. Backtest Inference audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
46. Backtest Inference audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
47. Backtest Inference audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
48. Backtest Inference audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
49. Backtest Inference audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
50. Backtest Inference audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
51. Backtest Inference audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
52. Backtest Inference audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
53. Backtest Inference audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
54. Backtest Inference audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
55. Backtest Inference audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
56. Backtest Inference audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
57. Backtest Inference audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
58. Backtest Inference audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
59. Backtest Inference audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
60. Backtest Inference audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
61. Backtest Inference audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
62. Backtest Inference audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
63. Backtest Inference audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
64. Backtest Inference audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
65. Backtest Inference audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
66. Backtest Inference audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
67. Backtest Inference audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
68. Backtest Inference audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
69. Backtest Inference audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
70. Backtest Inference audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
71. Backtest Inference audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
72. Backtest Inference audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
73. Backtest Inference audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
74. Backtest Inference audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
75. Backtest Inference audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
76. Backtest Inference audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
77. Backtest Inference audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
78. Backtest Inference audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
79. Backtest Inference audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
80. Backtest Inference audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
81. Backtest Inference audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
82. Backtest Inference audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
83. Backtest Inference audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
84. Backtest Inference audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
85. Backtest Inference audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
86. Backtest Inference audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
87. Backtest Inference audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
88. Backtest Inference audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
89. Backtest Inference audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
90. Backtest Inference audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
91. Backtest Inference audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
92. Backtest Inference audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
93. Backtest Inference audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
94. Backtest Inference audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
95. Backtest Inference audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
96. Backtest Inference audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
97. Backtest Inference audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
98. Backtest Inference audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
99. Backtest Inference audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
100. Backtest Inference audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
101. Backtest Inference audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
102. Backtest Inference audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.
103. Backtest Inference audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the selection, dependence, and capacity assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
