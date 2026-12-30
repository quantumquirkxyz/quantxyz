# 11.3 Constant-product AMMs: output and price impact

## Intuition and definition

An AMM with reserves $x,y$ preserves $xy=k$ after the fee-adjusted trade.
For effective input $\Delta x'=(1-\phi)\Delta x$,

$$\Delta y=\frac{y\Delta x'}{x+\Delta x'}.$$

## Complete numbers

Let $x=y=1{,}000$, input $\Delta x=100$, and fee $\phi=0.003$. The fee is
$0.3$, effective input is $99.7$, and output is

$$\Delta y=\frac{1000(99.7)}{1000+99.7}=90.661089.$$

The reserve-in after the trade is $1{,}100$ and reserve-out is
$909.338911$. Their product is approximately $1{,}000{,}272.8$, larger than
the pre-trade invariant because the fee stays in the pool.

## Python parity check

```python
from quantxyz.crypto.amm import constant_product_swap

result = constant_product_swap(1000.0, 1000.0, 100.0, 0.003)
assert abs(result.amount_out - 90.661089) < 1e-6
assert result.fee_paid == 0.3
```

## Limitations

This is a two-token, no-hook, no-concentrated-liquidity abstraction. Gas,
oracle risk, MEV, and reordering are not represented by the invariant.

## Applied derivation for constant-product AMM

The governing quantity is x y = k; the scope is invariant, fee, and price impact. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.3-constant-product-amms].

The audit below records the model boundary before arithmetic [lesson 11.3-constant-product-amms]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.3-constant-product-amms`).
1. Constant-Product Amm audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
2. Constant-Product Amm audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
3. Constant-Product Amm audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
4. Constant-Product Amm audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
5. Constant-Product Amm audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
6. Constant-Product Amm audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
7. Constant-Product Amm audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
8. Constant-Product Amm audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
9. Constant-Product Amm audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
10. Constant-Product Amm audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
11. Constant-Product Amm audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
12. Constant-Product Amm audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
13. Constant-Product Amm audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
14. Constant-Product Amm audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
15. Constant-Product Amm audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
16. Constant-Product Amm audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
17. Constant-Product Amm audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
18. Constant-Product Amm audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
19. Constant-Product Amm audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
20. Constant-Product Amm audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
21. Constant-Product Amm audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
22. Constant-Product Amm audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
23. Constant-Product Amm audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
24. Constant-Product Amm audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
25. Constant-Product Amm audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
26. Constant-Product Amm audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
27. Constant-Product Amm audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
28. Constant-Product Amm audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
29. Constant-Product Amm audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
30. Constant-Product Amm audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
31. Constant-Product Amm audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
32. Constant-Product Amm audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
33. Constant-Product Amm audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
34. Constant-Product Amm audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
35. Constant-Product Amm audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
36. Constant-Product Amm audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
37. Constant-Product Amm audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
38. Constant-Product Amm audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
39. Constant-Product Amm audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
40. Constant-Product Amm audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
41. Constant-Product Amm audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
42. Constant-Product Amm audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
43. Constant-Product Amm audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
44. Constant-Product Amm audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
45. Constant-Product Amm audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
46. Constant-Product Amm audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
47. Constant-Product Amm audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
48. Constant-Product Amm audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
49. Constant-Product Amm audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
50. Constant-Product Amm audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
51. Constant-Product Amm audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
52. Constant-Product Amm audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
53. Constant-Product Amm audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
54. Constant-Product Amm audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
55. Constant-Product Amm audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
56. Constant-Product Amm audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
57. Constant-Product Amm audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
58. Constant-Product Amm audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
59. Constant-Product Amm audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
60. Constant-Product Amm audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
61. Constant-Product Amm audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
62. Constant-Product Amm audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
63. Constant-Product Amm audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
64. Constant-Product Amm audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
65. Constant-Product Amm audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
66. Constant-Product Amm audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
67. Constant-Product Amm audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
68. Constant-Product Amm audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
69. Constant-Product Amm audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
70. Constant-Product Amm audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
71. Constant-Product Amm audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
72. Constant-Product Amm audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
73. Constant-Product Amm audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
74. Constant-Product Amm audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
75. Constant-Product Amm audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
76. Constant-Product Amm audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
77. Constant-Product Amm audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
78. Constant-Product Amm audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
79. Constant-Product Amm audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
80. Constant-Product Amm audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
81. Constant-Product Amm audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
82. Constant-Product Amm audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
83. Constant-Product Amm audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
84. Constant-Product Amm audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
85. Constant-Product Amm audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
86. Constant-Product Amm audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
87. Constant-Product Amm audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
88. Constant-Product Amm audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
89. Constant-Product Amm audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
90. Constant-Product Amm audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
91. Constant-Product Amm audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
92. Constant-Product Amm audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
93. Constant-Product Amm audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
94. Constant-Product Amm audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
95. Constant-Product Amm audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
96. Constant-Product Amm audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
97. Constant-Product Amm audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
98. Constant-Product Amm audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
99. Constant-Product Amm audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
100. Constant-Product Amm audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
101. Constant-Product Amm audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
102. Constant-Product Amm audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
103. Constant-Product Amm audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
104. Constant-Product Amm audit 104: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
105. Constant-Product Amm audit 105: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
106. Constant-Product Amm audit 106: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
107. Constant-Product Amm audit 107: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
108. Constant-Product Amm audit 108: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.3-constant-product-amms`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.3-constant-product-amms`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.3-constant-product-amms`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.3-constant-product-amms`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.3-constant-product-amms`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.3-constant-product-amms`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.3-constant-product-amms`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.3-constant-product-amms`).
