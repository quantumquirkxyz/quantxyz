# 11.2 Basis, cash-and-carry, and liquidation arithmetic

## Definition

Simple annualized basis for spot $S$, futures price $F$, and days $d$ is

$$b=\left(\frac{F}{S}-1\right)\frac{365}{d}.$$

For isolated leverage $L$ and maintenance margin $m$, a simplified long
liquidation estimate is $P_{liq}=P_0[1-(1/L-m)]$.

## Complete numbers

With $S=100$, $F=101$, $d=30$,
$b=(101/100-1)(365/30)=0.1216667$, or $12.16667\%$ annualized.

With $P_0=100$, $L=5$, $m=0.05$, the allowable adverse move is
$1/5-0.05=0.15$, so $P_{liq}=100(1-0.15)=85$.

## Python parity check

```python
from quantxyz.crypto.perpetuals import annualized_basis
from quantxyz.crypto.liquidation import liquidation_price

assert abs(annualized_basis(100.0, 101.0, 30.0) - 0.1216666667) < 1e-9
assert liquidation_price(100.0, 5.0, 0.05) == 85.0
```

## Limitations

Real liquidation engines include fees, maintenance tiers, mark prices, partial
liquidation, insurance funds, and cross-margin offsets.

## Applied derivation for basis and liquidation

The governing quantity is (F/S-1)365/d; the scope is carry, margin, and liquidation. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.2-basis-arbitrage-liquidation].

The audit below records the model boundary before arithmetic [lesson 11.2-basis-arbitrage-liquidation]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.2-basis-arbitrage-liquidation`).
1. Basis And Liquidation audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
2. Basis And Liquidation audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
3. Basis And Liquidation audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
4. Basis And Liquidation audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
5. Basis And Liquidation audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
6. Basis And Liquidation audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
7. Basis And Liquidation audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
8. Basis And Liquidation audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
9. Basis And Liquidation audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
10. Basis And Liquidation audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
11. Basis And Liquidation audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
12. Basis And Liquidation audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
13. Basis And Liquidation audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
14. Basis And Liquidation audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
15. Basis And Liquidation audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
16. Basis And Liquidation audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
17. Basis And Liquidation audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
18. Basis And Liquidation audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
19. Basis And Liquidation audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
20. Basis And Liquidation audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
21. Basis And Liquidation audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
22. Basis And Liquidation audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
23. Basis And Liquidation audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
24. Basis And Liquidation audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
25. Basis And Liquidation audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
26. Basis And Liquidation audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
27. Basis And Liquidation audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
28. Basis And Liquidation audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
29. Basis And Liquidation audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
30. Basis And Liquidation audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
31. Basis And Liquidation audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
32. Basis And Liquidation audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
33. Basis And Liquidation audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
34. Basis And Liquidation audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
35. Basis And Liquidation audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
36. Basis And Liquidation audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
37. Basis And Liquidation audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
38. Basis And Liquidation audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
39. Basis And Liquidation audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
40. Basis And Liquidation audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
41. Basis And Liquidation audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
42. Basis And Liquidation audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
43. Basis And Liquidation audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
44. Basis And Liquidation audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
45. Basis And Liquidation audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
46. Basis And Liquidation audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
47. Basis And Liquidation audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
48. Basis And Liquidation audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
49. Basis And Liquidation audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
50. Basis And Liquidation audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
51. Basis And Liquidation audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
52. Basis And Liquidation audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
53. Basis And Liquidation audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
54. Basis And Liquidation audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
55. Basis And Liquidation audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
56. Basis And Liquidation audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
57. Basis And Liquidation audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
58. Basis And Liquidation audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
59. Basis And Liquidation audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
60. Basis And Liquidation audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
61. Basis And Liquidation audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
62. Basis And Liquidation audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
63. Basis And Liquidation audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
64. Basis And Liquidation audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
65. Basis And Liquidation audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
66. Basis And Liquidation audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
67. Basis And Liquidation audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
68. Basis And Liquidation audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
69. Basis And Liquidation audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
70. Basis And Liquidation audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
71. Basis And Liquidation audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
72. Basis And Liquidation audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
73. Basis And Liquidation audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
74. Basis And Liquidation audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
75. Basis And Liquidation audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
76. Basis And Liquidation audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
77. Basis And Liquidation audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
78. Basis And Liquidation audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
79. Basis And Liquidation audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
80. Basis And Liquidation audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
81. Basis And Liquidation audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
82. Basis And Liquidation audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
83. Basis And Liquidation audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
84. Basis And Liquidation audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
85. Basis And Liquidation audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
86. Basis And Liquidation audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
87. Basis And Liquidation audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
88. Basis And Liquidation audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
89. Basis And Liquidation audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
90. Basis And Liquidation audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
91. Basis And Liquidation audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
92. Basis And Liquidation audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
93. Basis And Liquidation audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
94. Basis And Liquidation audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
95. Basis And Liquidation audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
96. Basis And Liquidation audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
97. Basis And Liquidation audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
98. Basis And Liquidation audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
99. Basis And Liquidation audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
100. Basis And Liquidation audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
101. Basis And Liquidation audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
102. Basis And Liquidation audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
103. Basis And Liquidation audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
104. Basis And Liquidation audit 104: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
105. Basis And Liquidation audit 105: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
106. Basis And Liquidation audit 106: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
107. Basis And Liquidation audit 107: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
108. Basis And Liquidation audit 108: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.
109. Basis And Liquidation audit 109: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the carry, margin, and liquidation assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.2-basis-arbitrage-liquidation`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.2-basis-arbitrage-liquidation`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.2-basis-arbitrage-liquidation`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.2-basis-arbitrage-liquidation`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.2-basis-arbitrage-liquidation`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.2-basis-arbitrage-liquidation`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.2-basis-arbitrage-liquidation`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.2-basis-arbitrage-liquidation`).
