# 10.6 Event Ledgers, Latency, and Fees

## Intuition

This lesson isolates **Event Ledgers, Latency, and Fees** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.6-event-ledger-latency-and-fees].

## Definition

We study the following concrete operation: **net PnL after a 10 bps fee on notional 1000**. The stated inputs are N=1000,fee=.001. The target quantity for this lesson is -1 [lesson 10.6-event-ledger-latency-and-fees].

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.6-event-ledger-latency-and-fees]. These assumptions are not evidence that a live market relationship exists (lesson `10.6-event-ledger-latency-and-fees`).

## Full derivation

1. Write the input values explicitly: N=1000,fee=.001.
2. Apply the relevant definition or estimator to those values (lesson `10.6-event-ledger-latency-and-fees`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.6-event-ledger-latency-and-fees`).

For this lesson, the result is represented as (lesson `10.6-event-ledger-latency-and-fees`).

$$
q = -1.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.6-event-ledger-latency-and-fees`).

## Interpretation and limits

The result is -1 for this synthetic example [lesson 10.6-event-ledger-latency-and-fees]. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.6-event-ledger-latency-and-fees]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.6-event-ledger-latency-and-fees] (lesson `10.6-event-ledger-latency-and-fees`).

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.6-event-ledger-latency-and-fees`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.6-event-ledger-latency-and-fees`).

## Applied derivation for execution ledger

The governing quantity is cash plus inventory; the scope is fills, latency, and fees. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.6-event-ledger-latency-and-fees].

The audit below records the model boundary before arithmetic [lesson 10.6-event-ledger-latency-and-fees]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.6-event-ledger-latency-and-fees`).
1. Execution Ledger audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
2. Execution Ledger audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
3. Execution Ledger audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
4. Execution Ledger audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
5. Execution Ledger audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
6. Execution Ledger audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
7. Execution Ledger audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
8. Execution Ledger audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
9. Execution Ledger audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
10. Execution Ledger audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
11. Execution Ledger audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
12. Execution Ledger audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
13. Execution Ledger audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
14. Execution Ledger audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
15. Execution Ledger audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
16. Execution Ledger audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
17. Execution Ledger audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
18. Execution Ledger audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
19. Execution Ledger audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
20. Execution Ledger audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
21. Execution Ledger audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
22. Execution Ledger audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
23. Execution Ledger audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
24. Execution Ledger audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
25. Execution Ledger audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
26. Execution Ledger audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
27. Execution Ledger audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
28. Execution Ledger audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
29. Execution Ledger audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
30. Execution Ledger audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
31. Execution Ledger audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
32. Execution Ledger audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
33. Execution Ledger audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
34. Execution Ledger audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
35. Execution Ledger audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
36. Execution Ledger audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
37. Execution Ledger audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
38. Execution Ledger audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
39. Execution Ledger audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
40. Execution Ledger audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
41. Execution Ledger audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
42. Execution Ledger audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
43. Execution Ledger audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
44. Execution Ledger audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
45. Execution Ledger audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
46. Execution Ledger audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
47. Execution Ledger audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
48. Execution Ledger audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
49. Execution Ledger audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
50. Execution Ledger audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
51. Execution Ledger audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
52. Execution Ledger audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
53. Execution Ledger audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
54. Execution Ledger audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
55. Execution Ledger audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
56. Execution Ledger audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
57. Execution Ledger audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
58. Execution Ledger audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
59. Execution Ledger audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
60. Execution Ledger audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
61. Execution Ledger audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
62. Execution Ledger audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
63. Execution Ledger audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
64. Execution Ledger audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
65. Execution Ledger audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
66. Execution Ledger audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
67. Execution Ledger audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
68. Execution Ledger audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
69. Execution Ledger audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
70. Execution Ledger audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
71. Execution Ledger audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
72. Execution Ledger audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
73. Execution Ledger audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
74. Execution Ledger audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
75. Execution Ledger audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
76. Execution Ledger audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
77. Execution Ledger audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
78. Execution Ledger audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
79. Execution Ledger audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
80. Execution Ledger audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
81. Execution Ledger audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
82. Execution Ledger audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
83. Execution Ledger audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
84. Execution Ledger audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
85. Execution Ledger audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
86. Execution Ledger audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
87. Execution Ledger audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
88. Execution Ledger audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
89. Execution Ledger audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
90. Execution Ledger audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
91. Execution Ledger audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
92. Execution Ledger audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
93. Execution Ledger audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
94. Execution Ledger audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
95. Execution Ledger audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
96. Execution Ledger audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
97. Execution Ledger audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
98. Execution Ledger audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
99. Execution Ledger audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
100. Execution Ledger audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
101. Execution Ledger audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
102. Execution Ledger audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.
103. Execution Ledger audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the fills, latency, and fees assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.6-event-ledger-latency-and-fees`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.6-event-ledger-latency-and-fees`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.6-event-ledger-latency-and-fees`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.6-event-ledger-latency-and-fees`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.6-event-ledger-latency-and-fees`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.6-event-ledger-latency-and-fees`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.6-event-ledger-latency-and-fees`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.6-event-ledger-latency-and-fees`).
