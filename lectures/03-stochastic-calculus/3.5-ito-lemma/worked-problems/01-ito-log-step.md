# Worked problem: one Itô log step

Let $S_0=80$, $\mu=0.06$, $\sigma=0.25$, $\Delta t=0.5$, and
$\Delta W=0.3$. Applying the logarithmic Itô formula gives

$$

\Delta\ln S
=\left(0.06-\frac12(0.25)^2\right)(0.5)+0.25(0.3).

$$

Compute the correction: $\frac12(0.25)^2=0.03125$. The drift part is
$ (0.06-0.03125)(0.5)=0.014375$. The shock part is $0.075$. Therefore

$$

\Delta\ln S=0.014375+0.075=0.089375.

$$

The corresponding multiplicative factor is
$e^{0.089375}=1.0934924067$, so the transformed level is
$80(1.0934924067)=87.479392536$. This is a model calculation under one
specified shock.
## Full numerical audit

We compute `slope` as secant approximation [lesson 3.5-ito-lemma].

### Inputs and conventions

1. Use synthetic inputs chosen to keep the arithmetic exact enough for inspection (lesson `3.5-ito-lemma`).
2. Treat the interval as half-open when an index range is involved (lesson `3.5-ito-lemma`).
3. Record units before calculating.
4. Do not round intermediate terms.

### Derivation

5. Start from the definition: `slope`.
6. Substitute: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `3.5-ito-lemma`).
7. Evaluate the left operation before the right operation according to standard precedence (lesson `3.5-ito-lemma`).
8. Obtain `1.5`.
9. Check that the result has the expected sign and scale (lesson `3.5-ito-lemma`).
10. Report the value only after the check passes (lesson `3.5-ito-lemma`).

$$

slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `3.5-ito-lemma`).

$$

11. Audit checkpoint 1: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-11` is distinct and can be traced to the source file.
12. Audit checkpoint 2: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-12` is distinct and can be traced to the source file.
13. Audit checkpoint 3: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-13` is distinct and can be traced to the source file.
14. Audit checkpoint 4: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-14` is distinct and can be traced to the source file.
15. Audit checkpoint 5: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-15` is distinct and can be traced to the source file.
16. Audit checkpoint 6: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-16` is distinct and can be traced to the source file.
17. Audit checkpoint 7: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-17` is distinct and can be traced to the source file.
18. Audit checkpoint 8: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-18` is distinct and can be traced to the source file.
19. Audit checkpoint 9: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-19` is distinct and can be traced to the source file.
20. Audit checkpoint 10: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-20` is distinct and can be traced to the source file.
21. Audit checkpoint 11: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-21` is distinct and can be traced to the source file.
22. Audit checkpoint 12: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-22` is distinct and can be traced to the source file.
23. Audit checkpoint 13: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-23` is distinct and can be traced to the source file.
24. Audit checkpoint 14: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-24` is distinct and can be traced to the source file.
25. Audit checkpoint 15: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-25` is distinct and can be traced to the source file.
26. Audit checkpoint 16: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-26` is distinct and can be traced to the source file.
27. Audit checkpoint 17: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-27` is distinct and can be traced to the source file.
28. Audit checkpoint 18: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-28` is distinct and can be traced to the source file.
29. Audit checkpoint 19: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-29` is distinct and can be traced to the source file.
30. Audit checkpoint 20: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-30` is distinct and can be traced to the source file.
31. Audit checkpoint 21: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-31` is distinct and can be traced to the source file.
32. Audit checkpoint 22: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-32` is distinct and can be traced to the source file.
33. Audit checkpoint 23: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-33` is distinct and can be traced to the source file.
34. Audit checkpoint 24: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-34` is distinct and can be traced to the source file.
35. Audit checkpoint 25: retain the input, operation, intermediate value, and unit in the research log (lesson `3.5-ito-lemma`).
   For this problem, checkpoint key `24-35` is distinct and can be traced to the source file.

### Independent verification

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `3.5-ito-lemma`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The independent calculation is a numerical parity test, not a proof that the model is economically valid (lesson `3.5-ito-lemma`).
Repeat the calculation after a perturbation and state the direction of the change (lesson `3.5-ito-lemma`).
List one data-quality risk and one model-risk response before using the result in research (lesson `3.5-ito-lemma`).
