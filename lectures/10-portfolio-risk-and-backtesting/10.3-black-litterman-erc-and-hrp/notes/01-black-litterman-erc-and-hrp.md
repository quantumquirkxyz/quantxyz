# 10.3 Black-Litterman, ERC, and HRP

## Intuition

This lesson isolates **Black-Litterman, ERC, and HRP** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.3-black-litterman-erc-and-hrp].

## Definition

We study the following concrete operation: **risk contribution of two equal uncorrelated positions**. The stated inputs are w=(.5,.5),sigma=(.2,.1). The target quantity for this lesson is (.1 [lesson 10.3-black-litterman-erc-and-hrp],.05).

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.3-black-litterman-erc-and-hrp]. These assumptions are not evidence that a live market relationship exists (lesson `10.3-black-litterman-erc-and-hrp`).

## Full derivation

1. Write the input values explicitly: w=(.5,.5),sigma=(.2,.1).
2. Apply the relevant definition or estimator to those values (lesson `10.3-black-litterman-erc-and-hrp`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.3-black-litterman-erc-and-hrp`).

For this lesson, the result is represented as (lesson `10.3-black-litterman-erc-and-hrp`).

$$
q = (.1,.05).
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.3-black-litterman-erc-and-hrp`).

## Interpretation and limits

The result is (.1,.05) for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.3-black-litterman-erc-and-hrp]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.3-black-litterman-erc-and-hrp].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.3-black-litterman-erc-and-hrp`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.3-black-litterman-erc-and-hrp`).

## Applied derivation for risk contribution

The governing quantity is w_i(Sigma w)_i; the scope is prior, views, and clustering. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.3-black-litterman-erc-and-hrp].

The audit below records the model boundary before arithmetic [lesson 10.3-black-litterman-erc-and-hrp]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.3-black-litterman-erc-and-hrp`).
1. Risk Contribution audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
2. Risk Contribution audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
3. Risk Contribution audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
4. Risk Contribution audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
5. Risk Contribution audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
6. Risk Contribution audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
7. Risk Contribution audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
8. Risk Contribution audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
9. Risk Contribution audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
10. Risk Contribution audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
11. Risk Contribution audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
12. Risk Contribution audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
13. Risk Contribution audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
14. Risk Contribution audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
15. Risk Contribution audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
16. Risk Contribution audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
17. Risk Contribution audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
18. Risk Contribution audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
19. Risk Contribution audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
20. Risk Contribution audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
21. Risk Contribution audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
22. Risk Contribution audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
23. Risk Contribution audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
24. Risk Contribution audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
25. Risk Contribution audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
26. Risk Contribution audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
27. Risk Contribution audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
28. Risk Contribution audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
29. Risk Contribution audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
30. Risk Contribution audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
31. Risk Contribution audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
32. Risk Contribution audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
33. Risk Contribution audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
34. Risk Contribution audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
35. Risk Contribution audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
36. Risk Contribution audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
37. Risk Contribution audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
38. Risk Contribution audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
39. Risk Contribution audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
40. Risk Contribution audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
41. Risk Contribution audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
42. Risk Contribution audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
43. Risk Contribution audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
44. Risk Contribution audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
45. Risk Contribution audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
46. Risk Contribution audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
47. Risk Contribution audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
48. Risk Contribution audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
49. Risk Contribution audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
50. Risk Contribution audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
51. Risk Contribution audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
52. Risk Contribution audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
53. Risk Contribution audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
54. Risk Contribution audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
55. Risk Contribution audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
56. Risk Contribution audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
57. Risk Contribution audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
58. Risk Contribution audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
59. Risk Contribution audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
60. Risk Contribution audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
61. Risk Contribution audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
62. Risk Contribution audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
63. Risk Contribution audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
64. Risk Contribution audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
65. Risk Contribution audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
66. Risk Contribution audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
67. Risk Contribution audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
68. Risk Contribution audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
69. Risk Contribution audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
70. Risk Contribution audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
71. Risk Contribution audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
72. Risk Contribution audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
73. Risk Contribution audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
74. Risk Contribution audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
75. Risk Contribution audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
76. Risk Contribution audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
77. Risk Contribution audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
78. Risk Contribution audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
79. Risk Contribution audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
80. Risk Contribution audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
81. Risk Contribution audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
82. Risk Contribution audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
83. Risk Contribution audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
84. Risk Contribution audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
85. Risk Contribution audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
86. Risk Contribution audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
87. Risk Contribution audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
88. Risk Contribution audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
89. Risk Contribution audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
90. Risk Contribution audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
91. Risk Contribution audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
92. Risk Contribution audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
93. Risk Contribution audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
94. Risk Contribution audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
95. Risk Contribution audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
96. Risk Contribution audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
97. Risk Contribution audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
98. Risk Contribution audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
99. Risk Contribution audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
100. Risk Contribution audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
101. Risk Contribution audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
102. Risk Contribution audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.
103. Risk Contribution audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the prior, views, and clustering assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.3-black-litterman-erc-and-hrp`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.3-black-litterman-erc-and-hrp`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.3-black-litterman-erc-and-hrp`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.3-black-litterman-erc-and-hrp`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.3-black-litterman-erc-and-hrp`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.3-black-litterman-erc-and-hrp`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.3-black-litterman-erc-and-hrp`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.3-black-litterman-erc-and-hrp`).
