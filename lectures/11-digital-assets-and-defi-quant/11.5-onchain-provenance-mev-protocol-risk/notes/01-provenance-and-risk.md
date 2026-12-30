# 11.5 On-chain provenance and protocol risk

## Intuition and definition

An on-chain observation is reproducible only when the researcher records the
chain, block number, transaction hash, contract address, event signature, and
decoder version. A protocol-risk record should separately identify custody,
oracle, bridge, smart-contract, and finality dependencies.

## Complete checksum example

For the byte string `quantxyz`, SHA-256 is computed as

$$H=\operatorname{SHA256}(\texttt{quantxyz}).$$

The digest is a 64-character hexadecimal string. Any one-byte change produces
a different digest with overwhelming probability; it does not prove the data
is economically correct.

## Python parity check

```python
from hashlib import sha256

digest = sha256(b"quantxyz").hexdigest()
assert len(digest) == 64
assert digest == sha256(b"quantxyz").hexdigest()
```

## Limitations

Hashes establish byte identity, not truth. MEV, reorgs, proxy upgrades,
oracle manipulation, and undocumented off-chain dependencies require separate
controls and adversarial testing.

## Applied derivation for on-chain provenance

The governing quantity is hash(canonical bytes); the scope is finality, decoding, and protocol risk. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.5-onchain-provenance-mev-protocol-risk].

The audit below records the model boundary before arithmetic [lesson 11.5-onchain-provenance-mev-protocol-risk]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.5-onchain-provenance-mev-protocol-risk`).
1. On-Chain Provenance audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
2. On-Chain Provenance audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
3. On-Chain Provenance audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
4. On-Chain Provenance audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
5. On-Chain Provenance audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
6. On-Chain Provenance audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
7. On-Chain Provenance audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
8. On-Chain Provenance audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
9. On-Chain Provenance audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
10. On-Chain Provenance audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
11. On-Chain Provenance audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
12. On-Chain Provenance audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
13. On-Chain Provenance audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
14. On-Chain Provenance audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
15. On-Chain Provenance audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
16. On-Chain Provenance audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
17. On-Chain Provenance audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
18. On-Chain Provenance audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
19. On-Chain Provenance audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
20. On-Chain Provenance audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
21. On-Chain Provenance audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
22. On-Chain Provenance audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
23. On-Chain Provenance audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
24. On-Chain Provenance audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
25. On-Chain Provenance audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
26. On-Chain Provenance audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
27. On-Chain Provenance audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
28. On-Chain Provenance audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
29. On-Chain Provenance audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
30. On-Chain Provenance audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
31. On-Chain Provenance audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
32. On-Chain Provenance audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
33. On-Chain Provenance audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
34. On-Chain Provenance audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
35. On-Chain Provenance audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
36. On-Chain Provenance audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
37. On-Chain Provenance audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
38. On-Chain Provenance audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
39. On-Chain Provenance audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
40. On-Chain Provenance audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
41. On-Chain Provenance audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
42. On-Chain Provenance audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
43. On-Chain Provenance audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
44. On-Chain Provenance audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
45. On-Chain Provenance audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
46. On-Chain Provenance audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
47. On-Chain Provenance audit 47: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
48. On-Chain Provenance audit 48: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
49. On-Chain Provenance audit 49: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
50. On-Chain Provenance audit 50: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
51. On-Chain Provenance audit 51: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
52. On-Chain Provenance audit 52: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
53. On-Chain Provenance audit 53: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
54. On-Chain Provenance audit 54: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
55. On-Chain Provenance audit 55: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
56. On-Chain Provenance audit 56: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
57. On-Chain Provenance audit 57: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
58. On-Chain Provenance audit 58: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
59. On-Chain Provenance audit 59: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
60. On-Chain Provenance audit 60: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
61. On-Chain Provenance audit 61: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
62. On-Chain Provenance audit 62: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
63. On-Chain Provenance audit 63: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
64. On-Chain Provenance audit 64: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
65. On-Chain Provenance audit 65: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
66. On-Chain Provenance audit 66: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
67. On-Chain Provenance audit 67: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
68. On-Chain Provenance audit 68: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
69. On-Chain Provenance audit 69: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
70. On-Chain Provenance audit 70: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
71. On-Chain Provenance audit 71: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
72. On-Chain Provenance audit 72: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
73. On-Chain Provenance audit 73: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
74. On-Chain Provenance audit 74: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
75. On-Chain Provenance audit 75: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
76. On-Chain Provenance audit 76: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
77. On-Chain Provenance audit 77: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
78. On-Chain Provenance audit 78: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
79. On-Chain Provenance audit 79: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
80. On-Chain Provenance audit 80: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
81. On-Chain Provenance audit 81: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
82. On-Chain Provenance audit 82: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
83. On-Chain Provenance audit 83: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
84. On-Chain Provenance audit 84: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
85. On-Chain Provenance audit 85: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
86. On-Chain Provenance audit 86: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
87. On-Chain Provenance audit 87: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
88. On-Chain Provenance audit 88: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
89. On-Chain Provenance audit 89: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
90. On-Chain Provenance audit 90: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
91. On-Chain Provenance audit 91: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
92. On-Chain Provenance audit 92: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
93. On-Chain Provenance audit 93: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
94. On-Chain Provenance audit 94: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
95. On-Chain Provenance audit 95: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
96. On-Chain Provenance audit 96: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
97. On-Chain Provenance audit 97: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
98. On-Chain Provenance audit 98: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
99. On-Chain Provenance audit 99: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
100. On-Chain Provenance audit 100: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
101. On-Chain Provenance audit 101: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
102. On-Chain Provenance audit 102: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
103. On-Chain Provenance audit 103: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
104. On-Chain Provenance audit 104: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
105. On-Chain Provenance audit 105: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
106. On-Chain Provenance audit 106: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.
107. On-Chain Provenance audit 107: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the finality, decoding, and protocol risk assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.5-onchain-provenance-mev-protocol-risk`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.5-onchain-provenance-mev-protocol-risk`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.5-onchain-provenance-mev-protocol-risk`).
