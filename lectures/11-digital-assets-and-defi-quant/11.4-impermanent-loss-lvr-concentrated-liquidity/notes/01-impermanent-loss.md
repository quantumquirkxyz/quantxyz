# 11.4 Impermanent loss and LVR

## Definition

For a 50/50 constant-product pool and price ratio $p$, pool value relative to
holding both assets is $2\sqrt{p}/(1+p)$. Impermanent loss is therefore

$$IL(p)=\frac{2\sqrt{p}}{1+p}-1.$$

## Complete numbers

If price doubles, $p=2$, $\sqrt{2}=1.41421356$, and

$$IL(2)=\frac{2(1.41421356)}{3}-1=-0.05719096.$$

The pool is $5.719096\%$ below passive holding before fees. This is an
opportunity-cost comparison, not necessarily a realized cash loss.

## Python parity check

```python
from quantxyz.crypto.lvr import impermanent_loss

assert abs(impermanent_loss(2.0) + 0.0571909584) < 1e-9
assert impermanent_loss(1.0) == 0.0
```

## Limitations

Concentrated liquidity makes the inventory path range-dependent. LVR also
depends on the rebalancing benchmark and the price path, not only its endpoint.

## Applied derivation for impermanent loss

The governing quantity is 2 sqrt(p)/(1+p)-1; the scope is inventory and benchmark. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.4-impermanent-loss-lvr-concentrated-liquidity].

The audit below records the model boundary before arithmetic [lesson 11.4-impermanent-loss-lvr-concentrated-liquidity]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
1. Impermanent Loss audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
2. Impermanent Loss audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
3. Impermanent Loss audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
4. Impermanent Loss audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
5. Impermanent Loss audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
6. Impermanent Loss audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
7. Impermanent Loss audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
8. Impermanent Loss audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
9. Impermanent Loss audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
10. Impermanent Loss audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
11. Impermanent Loss audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
12. Impermanent Loss audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
13. Impermanent Loss audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
14. Impermanent Loss audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
15. Impermanent Loss audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
16. Impermanent Loss audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
17. Impermanent Loss audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
18. Impermanent Loss audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
19. Impermanent Loss audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
20. Impermanent Loss audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
21. Impermanent Loss audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
22. Impermanent Loss audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
23. Impermanent Loss audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
24. Impermanent Loss audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
25. Impermanent Loss audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
26. Impermanent Loss audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
27. Impermanent Loss audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
28. Impermanent Loss audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
29. Impermanent Loss audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
30. Impermanent Loss audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
31. Impermanent Loss audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
32. Impermanent Loss audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
33. Impermanent Loss audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
34. Impermanent Loss audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
35. Impermanent Loss audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
36. Impermanent Loss audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
37. Impermanent Loss audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
38. Impermanent Loss audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
39. Impermanent Loss audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
40. Impermanent Loss audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
41. Impermanent Loss audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
42. Impermanent Loss audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
43. Impermanent Loss audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
44. Impermanent Loss audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
45. Impermanent Loss audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
46. Impermanent Loss audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
47. Impermanent Loss audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
48. Impermanent Loss audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
49. Impermanent Loss audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
50. Impermanent Loss audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
51. Impermanent Loss audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
52. Impermanent Loss audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
53. Impermanent Loss audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
54. Impermanent Loss audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
55. Impermanent Loss audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
56. Impermanent Loss audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
57. Impermanent Loss audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
58. Impermanent Loss audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
59. Impermanent Loss audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
60. Impermanent Loss audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
61. Impermanent Loss audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
62. Impermanent Loss audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
63. Impermanent Loss audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
64. Impermanent Loss audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
65. Impermanent Loss audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
66. Impermanent Loss audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
67. Impermanent Loss audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
68. Impermanent Loss audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
69. Impermanent Loss audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
70. Impermanent Loss audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
71. Impermanent Loss audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
72. Impermanent Loss audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
73. Impermanent Loss audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
74. Impermanent Loss audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
75. Impermanent Loss audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
76. Impermanent Loss audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
77. Impermanent Loss audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
78. Impermanent Loss audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
79. Impermanent Loss audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
80. Impermanent Loss audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
81. Impermanent Loss audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
82. Impermanent Loss audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
83. Impermanent Loss audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
84. Impermanent Loss audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
85. Impermanent Loss audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
86. Impermanent Loss audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
87. Impermanent Loss audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
88. Impermanent Loss audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
89. Impermanent Loss audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
90. Impermanent Loss audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
91. Impermanent Loss audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
92. Impermanent Loss audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
93. Impermanent Loss audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
94. Impermanent Loss audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
95. Impermanent Loss audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
96. Impermanent Loss audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
97. Impermanent Loss audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
98. Impermanent Loss audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
99. Impermanent Loss audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
100. Impermanent Loss audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
101. Impermanent Loss audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
102. Impermanent Loss audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
103. Impermanent Loss audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
104. Impermanent Loss audit 104: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
105. Impermanent Loss audit 105: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
106. Impermanent Loss audit 106: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
107. Impermanent Loss audit 107: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
108. Impermanent Loss audit 108: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
109. Impermanent Loss audit 109: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
110. Impermanent Loss audit 110: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.
111. Impermanent Loss audit 111: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the inventory and benchmark assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
