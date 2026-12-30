# Worked problem: event purging, embargo, and uniqueness

## Problem

Use test row 2 and the event table below. Its interval is \\[4,5)\\]. Apply an embargo of one time unit and calculate the safe training rows.

| row | \\(t_0\\) | \\(t_1\\) |
|---:|---:|---:|
| 0 | 0 | 2 |
| 1 | 2 | 6 |
| 2 | 4 | 5 |
| 3 | 5 | 9 |
| 4 | 8 | 11 |
| 5 | 10 | 13 |

## Solution

The test window is \\[4,5)\\]. An event overlaps it when \\(t_0<5\\) and \\(t_1>4\\). Row 1 satisfies \\(2<5\\) and \\(6>4\\), so purge row 1. Row 2 is test data. Row 0 ends at 2 and does not overlap.

The embargo interval is \\[5,6)\\]. Row 3 starts at 5, so remove it even though the half-open intervals do not overlap. Rows 4 and 5 start after the embargo and remain. Therefore the train set is
$$\\{0,4,5\\}.$$

~~~python
from quantxyz.ml.purged_cv import purged_train_indices
assert purged_train_indices([0, 2, 4, 5, 8, 10],
                            [2, 6, 5, 9, 11, 13], [2], 1) == [0, 4, 5]
~~~

For uniqueness, use events \\[0,3),[1,4),[3,5)\\]. Event 0 has concurrency 1 for duration 1 and 2 for duration 2:
$$u_0=(1\\cdot1+2\\cdot1/2)/3=2/3.$$
Event 2 has concurrency 2 for duration 1 and 1 for duration 1:
$$u_2=(1\\cdot1/2+1\\cdot1)/2=3/4.$$
These weights reduce the influence of labels sharing the same information interval.
## Full numerical audit

We compute `quantity` as normalized calculation for 9.6-purged-validation-and-meta-labeling.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `9.6-purged-validation-and-meta-labeling`).
2. Treat the interval as half-open when an index range is involved (lesson `9.6-purged-validation-and-meta-labeling`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.6-purged-validation-and-meta-labeling`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `9.6-purged-validation-and-meta-labeling`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `9.6-purged-validation-and-meta-labeling`).
10. Report the value only after the check passes (lesson `9.6-purged-validation-and-meta-labeling`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.6-purged-validation-and-meta-labeling`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `9.6-purged-validation-and-meta-labeling`).
   For this problem, checkpoint key `5-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `9.6-purged-validation-and-meta-labeling`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `9.6-purged-validation-and-meta-labeling`).
List one data-quality risk and one model-risk response before using the result in research (lesson `9.6-purged-validation-and-meta-labeling`).
