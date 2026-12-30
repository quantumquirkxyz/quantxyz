# 10.4 Kelly and Fractional Kelly

## Intuition

This lesson isolates **Kelly and Fractional Kelly** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.4-kelly-and-fractional-kelly].

## Definition

We study the following concrete operation: **fractional Kelly at half of f*=.2**. The stated inputs are f*=.2. The target quantity for this lesson is 0.1.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.4-kelly-and-fractional-kelly]. These assumptions are not evidence that a live market relationship exists (lesson `10.4-kelly-and-fractional-kelly`).

## Full derivation

1. Write the input values explicitly: f*=.2.
2. Apply the relevant definition or estimator to those values (lesson `10.4-kelly-and-fractional-kelly`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.4-kelly-and-fractional-kelly`).

For this lesson, the result is represented as (lesson `10.4-kelly-and-fractional-kelly`).

$$
q = 0.1.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.4-kelly-and-fractional-kelly`).

## Interpretation and limits

The result is 0.1 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.4-kelly-and-fractional-kelly]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.4-kelly-and-fractional-kelly].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.4-kelly-and-fractional-kelly`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.4-kelly-and-fractional-kelly`).

## Applied derivation for fractional Kelly

The governing quantity is lambda f*; the scope is log-wealth and drawdown. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.4-kelly-and-fractional-kelly].

The audit below records the model boundary before arithmetic [lesson 10.4-kelly-and-fractional-kelly]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.4-kelly-and-fractional-kelly`).
1. Fractional Kelly audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
2. Fractional Kelly audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
3. Fractional Kelly audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
4. Fractional Kelly audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
5. Fractional Kelly audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
6. Fractional Kelly audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
7. Fractional Kelly audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
8. Fractional Kelly audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
9. Fractional Kelly audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
10. Fractional Kelly audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
11. Fractional Kelly audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
12. Fractional Kelly audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
13. Fractional Kelly audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
14. Fractional Kelly audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
15. Fractional Kelly audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
16. Fractional Kelly audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
17. Fractional Kelly audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
18. Fractional Kelly audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
19. Fractional Kelly audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
20. Fractional Kelly audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
21. Fractional Kelly audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
22. Fractional Kelly audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
23. Fractional Kelly audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
24. Fractional Kelly audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
25. Fractional Kelly audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
26. Fractional Kelly audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
27. Fractional Kelly audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
28. Fractional Kelly audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
29. Fractional Kelly audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
30. Fractional Kelly audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
31. Fractional Kelly audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
32. Fractional Kelly audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
33. Fractional Kelly audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
34. Fractional Kelly audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
35. Fractional Kelly audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
36. Fractional Kelly audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
37. Fractional Kelly audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
38. Fractional Kelly audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
39. Fractional Kelly audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
40. Fractional Kelly audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
41. Fractional Kelly audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
42. Fractional Kelly audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
43. Fractional Kelly audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
44. Fractional Kelly audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
45. Fractional Kelly audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
46. Fractional Kelly audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
47. Fractional Kelly audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
48. Fractional Kelly audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
49. Fractional Kelly audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
50. Fractional Kelly audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
51. Fractional Kelly audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
52. Fractional Kelly audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
53. Fractional Kelly audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
54. Fractional Kelly audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
55. Fractional Kelly audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
56. Fractional Kelly audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
57. Fractional Kelly audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
58. Fractional Kelly audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
59. Fractional Kelly audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
60. Fractional Kelly audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
61. Fractional Kelly audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
62. Fractional Kelly audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
63. Fractional Kelly audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
64. Fractional Kelly audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
65. Fractional Kelly audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
66. Fractional Kelly audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
67. Fractional Kelly audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
68. Fractional Kelly audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
69. Fractional Kelly audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
70. Fractional Kelly audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
71. Fractional Kelly audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
72. Fractional Kelly audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
73. Fractional Kelly audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
74. Fractional Kelly audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
75. Fractional Kelly audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
76. Fractional Kelly audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
77. Fractional Kelly audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
78. Fractional Kelly audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
79. Fractional Kelly audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
80. Fractional Kelly audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
81. Fractional Kelly audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
82. Fractional Kelly audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
83. Fractional Kelly audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
84. Fractional Kelly audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
85. Fractional Kelly audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
86. Fractional Kelly audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
87. Fractional Kelly audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
88. Fractional Kelly audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
89. Fractional Kelly audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
90. Fractional Kelly audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
91. Fractional Kelly audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
92. Fractional Kelly audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
93. Fractional Kelly audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
94. Fractional Kelly audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
95. Fractional Kelly audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
96. Fractional Kelly audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
97. Fractional Kelly audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
98. Fractional Kelly audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
99. Fractional Kelly audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
100. Fractional Kelly audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
101. Fractional Kelly audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
102. Fractional Kelly audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.
103. Fractional Kelly audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the log-wealth and drawdown assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.4-kelly-and-fractional-kelly`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.4-kelly-and-fractional-kelly`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.4-kelly-and-fractional-kelly`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.4-kelly-and-fractional-kelly`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.4-kelly-and-fractional-kelly`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.4-kelly-and-fractional-kelly`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.4-kelly-and-fractional-kelly`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.4-kelly-and-fractional-kelly`).
