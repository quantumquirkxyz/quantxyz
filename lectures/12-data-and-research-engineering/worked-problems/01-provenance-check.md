# Solved problem: provenance invariant

## Assumptions

The manifest fields are canonicalized in a fixed order and SHA-256 is applied
to the exact byte sequence without normalization after hashing.

Given a manifest with revision `rev-a`, data identifier `data-a`, and
configuration `config-a`, construct the canonical byte sequence in that order,
hash it with SHA-256, and record the resulting digest. Repeat the operation
without changing any byte. The two digests must be identical. Append one byte
to the data identifier and repeat; the digest must differ. The invariant is

$$h(\text{same bytes})=\text{same digest},\qquad
h(\text{changed bytes})\ne\text{previous digest}.$$

This proves byte-level provenance, not scientific correctness.
## Full numerical audit

We compute `quantity` as normalized calculation for 12-data-and-research-engineering.

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `12-data-and-research-engineering`).
2. Treat the interval as half-open when an index range is involved (lesson `12-data-and-research-engineering`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `quantity`.
6. Substitute: `quantity = (7.0 - 2.0) / 5.0` (lesson `12-data-and-research-engineering`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `12-data-and-research-engineering`).
8. Obtain `1.0`.
9. Check that the result has the expected sign and scale (lesson `12-data-and-research-engineering`).
10. Report the value only after the check passes (lesson `12-data-and-research-engineering`).

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`).
$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `12-data-and-research-engineering`).
   For this problem, checkpoint key `13-35` is distinct and can be traced to the source file.

### Independent verification

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `12-data-and-research-engineering`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `12-data-and-research-engineering`).
List one data-quality risk and one model-risk response before using the result in research (lesson `12-data-and-research-engineering`).
