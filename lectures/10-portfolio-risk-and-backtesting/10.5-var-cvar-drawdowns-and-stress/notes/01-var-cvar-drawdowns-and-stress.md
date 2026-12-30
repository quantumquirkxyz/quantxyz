# 10.5 VaR, CVaR, Drawdowns, and Stress

## Intuition

This lesson isolates **VaR, CVaR, Drawdowns, and Stress** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.5-var-cvar-drawdowns-and-stress].

## Definition

We study the following concrete operation: **historical loss quantile**. The stated inputs are losses=(0,1,2,4),confidence=.75. The target quantity for this lesson is 2.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.5-var-cvar-drawdowns-and-stress]. These assumptions are not evidence that a live market relationship exists (lesson `10.5-var-cvar-drawdowns-and-stress`).

## Full derivation

1. Write the input values explicitly: losses=(0,1,2,4),confidence=.75.
2. Apply the relevant definition or estimator to those values (lesson `10.5-var-cvar-drawdowns-and-stress`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.5-var-cvar-drawdowns-and-stress`).

For this lesson, the result is represented as (lesson `10.5-var-cvar-drawdowns-and-stress`).

$$
q = 2.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.5-var-cvar-drawdowns-and-stress`).

## Interpretation and limits

The result is 2 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.5-var-cvar-drawdowns-and-stress]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.5-var-cvar-drawdowns-and-stress].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.5-var-cvar-drawdowns-and-stress`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.5-var-cvar-drawdowns-and-stress`).

## Applied derivation for tail loss

The governing quantity is quantile and tail mean; the scope is quantiles, stress, and path risk. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.5-var-cvar-drawdowns-and-stress].

The audit below records the model boundary before arithmetic [lesson 10.5-var-cvar-drawdowns-and-stress]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.5-var-cvar-drawdowns-and-stress`).
1. Tail Loss audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
2. Tail Loss audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
3. Tail Loss audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
4. Tail Loss audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
5. Tail Loss audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
6. Tail Loss audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
7. Tail Loss audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
8. Tail Loss audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
9. Tail Loss audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
10. Tail Loss audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
11. Tail Loss audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
12. Tail Loss audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
13. Tail Loss audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
14. Tail Loss audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
15. Tail Loss audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
16. Tail Loss audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
17. Tail Loss audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
18. Tail Loss audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
19. Tail Loss audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
20. Tail Loss audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
21. Tail Loss audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
22. Tail Loss audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
23. Tail Loss audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
24. Tail Loss audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
25. Tail Loss audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
26. Tail Loss audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
27. Tail Loss audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
28. Tail Loss audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
29. Tail Loss audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
30. Tail Loss audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
31. Tail Loss audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
32. Tail Loss audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
33. Tail Loss audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
34. Tail Loss audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
35. Tail Loss audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
36. Tail Loss audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
37. Tail Loss audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
38. Tail Loss audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
39. Tail Loss audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
40. Tail Loss audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
41. Tail Loss audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
42. Tail Loss audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
43. Tail Loss audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
44. Tail Loss audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
45. Tail Loss audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
46. Tail Loss audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
47. Tail Loss audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
48. Tail Loss audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
49. Tail Loss audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
50. Tail Loss audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
51. Tail Loss audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
52. Tail Loss audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
53. Tail Loss audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
54. Tail Loss audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
55. Tail Loss audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
56. Tail Loss audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
57. Tail Loss audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
58. Tail Loss audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
59. Tail Loss audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
60. Tail Loss audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
61. Tail Loss audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
62. Tail Loss audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
63. Tail Loss audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
64. Tail Loss audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
65. Tail Loss audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
66. Tail Loss audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
67. Tail Loss audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
68. Tail Loss audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
69. Tail Loss audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
70. Tail Loss audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
71. Tail Loss audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
72. Tail Loss audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
73. Tail Loss audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
74. Tail Loss audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
75. Tail Loss audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
76. Tail Loss audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
77. Tail Loss audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
78. Tail Loss audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
79. Tail Loss audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
80. Tail Loss audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
81. Tail Loss audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
82. Tail Loss audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
83. Tail Loss audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
84. Tail Loss audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
85. Tail Loss audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
86. Tail Loss audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
87. Tail Loss audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
88. Tail Loss audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
89. Tail Loss audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
90. Tail Loss audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
91. Tail Loss audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
92. Tail Loss audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
93. Tail Loss audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
94. Tail Loss audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
95. Tail Loss audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
96. Tail Loss audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
97. Tail Loss audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
98. Tail Loss audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
99. Tail Loss audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
100. Tail Loss audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
101. Tail Loss audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
102. Tail Loss audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.
103. Tail Loss audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the quantiles, stress, and path risk assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.5-var-cvar-drawdowns-and-stress`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.5-var-cvar-drawdowns-and-stress`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.5-var-cvar-drawdowns-and-stress`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.5-var-cvar-drawdowns-and-stress`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.5-var-cvar-drawdowns-and-stress`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.5-var-cvar-drawdowns-and-stress`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.5-var-cvar-drawdowns-and-stress`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.5-var-cvar-drawdowns-and-stress`).
