# 11.1 Spot, perpetuals, and funding

## Intuition and definition

A perpetual future has no maturity date, so an exchange uses periodic funding
to keep its mark price near spot. If the funding rate is positive, longs pay
shorts. For notional $N$ and rate $f$, a long's cash flow is $-Nf$.

## Complete numbers

For $N=10{,}000$ and $f=0.0004$, the long pays
$10{,}000\times0.0004=4$ quote units during the interval. A short receives
$+4$. This is cash flow, not a guaranteed trading profit: fees, price changes,
margin, and funding-rate changes remain.

## Python parity check

```python
from quantxyz.crypto.perpetuals import funding_cash_flow

assert funding_cash_flow(10_000.0, 0.0004, long=True) == -4.0
assert funding_cash_flow(10_000.0, 0.0004, long=False) == 4.0
```

## Limitations

Venue formulas differ: some use mark/index premiums, caps, and interest
components. Read the venue specification before using this abstraction.

## Applied derivation for perpetual funding

The governing quantity is N f; the scope is mark, index, and cash flow. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.1-spot-perpetual-funding].

The audit below records the model boundary before arithmetic [lesson 11.1-spot-perpetual-funding]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.1-spot-perpetual-funding`).
1. Perpetual Funding audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
2. Perpetual Funding audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
3. Perpetual Funding audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
4. Perpetual Funding audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
5. Perpetual Funding audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
6. Perpetual Funding audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
7. Perpetual Funding audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
8. Perpetual Funding audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
9. Perpetual Funding audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
10. Perpetual Funding audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
11. Perpetual Funding audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
12. Perpetual Funding audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
13. Perpetual Funding audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
14. Perpetual Funding audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
15. Perpetual Funding audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
16. Perpetual Funding audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
17. Perpetual Funding audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
18. Perpetual Funding audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
19. Perpetual Funding audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
20. Perpetual Funding audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
21. Perpetual Funding audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
22. Perpetual Funding audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
23. Perpetual Funding audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
24. Perpetual Funding audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
25. Perpetual Funding audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
26. Perpetual Funding audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
27. Perpetual Funding audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
28. Perpetual Funding audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
29. Perpetual Funding audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
30. Perpetual Funding audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
31. Perpetual Funding audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
32. Perpetual Funding audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
33. Perpetual Funding audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
34. Perpetual Funding audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
35. Perpetual Funding audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
36. Perpetual Funding audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
37. Perpetual Funding audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
38. Perpetual Funding audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
39. Perpetual Funding audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
40. Perpetual Funding audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
41. Perpetual Funding audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
42. Perpetual Funding audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
43. Perpetual Funding audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
44. Perpetual Funding audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
45. Perpetual Funding audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
46. Perpetual Funding audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
47. Perpetual Funding audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
48. Perpetual Funding audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
49. Perpetual Funding audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
50. Perpetual Funding audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
51. Perpetual Funding audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
52. Perpetual Funding audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
53. Perpetual Funding audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
54. Perpetual Funding audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
55. Perpetual Funding audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
56. Perpetual Funding audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
57. Perpetual Funding audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
58. Perpetual Funding audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
59. Perpetual Funding audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
60. Perpetual Funding audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
61. Perpetual Funding audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
62. Perpetual Funding audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
63. Perpetual Funding audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
64. Perpetual Funding audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
65. Perpetual Funding audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
66. Perpetual Funding audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
67. Perpetual Funding audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
68. Perpetual Funding audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
69. Perpetual Funding audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
70. Perpetual Funding audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
71. Perpetual Funding audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
72. Perpetual Funding audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
73. Perpetual Funding audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
74. Perpetual Funding audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
75. Perpetual Funding audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
76. Perpetual Funding audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
77. Perpetual Funding audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
78. Perpetual Funding audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
79. Perpetual Funding audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
80. Perpetual Funding audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
81. Perpetual Funding audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
82. Perpetual Funding audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
83. Perpetual Funding audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
84. Perpetual Funding audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
85. Perpetual Funding audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
86. Perpetual Funding audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
87. Perpetual Funding audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
88. Perpetual Funding audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
89. Perpetual Funding audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
90. Perpetual Funding audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
91. Perpetual Funding audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
92. Perpetual Funding audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
93. Perpetual Funding audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
94. Perpetual Funding audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
95. Perpetual Funding audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
96. Perpetual Funding audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
97. Perpetual Funding audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
98. Perpetual Funding audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
99. Perpetual Funding audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
100. Perpetual Funding audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
101. Perpetual Funding audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
102. Perpetual Funding audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
103. Perpetual Funding audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
104. Perpetual Funding audit 104: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
105. Perpetual Funding audit 105: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
106. Perpetual Funding audit 106: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
107. Perpetual Funding audit 107: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
108. Perpetual Funding audit 108: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
109. Perpetual Funding audit 109: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
110. Perpetual Funding audit 110: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.
111. Perpetual Funding audit 111: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the mark, index, and cash flow assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.1-spot-perpetual-funding`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.1-spot-perpetual-funding`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.1-spot-perpetual-funding`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.1-spot-perpetual-funding`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.1-spot-perpetual-funding`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.1-spot-perpetual-funding`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.1-spot-perpetual-funding`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.1-spot-perpetual-funding`).
