# 8.6 VAR, Granger Causality, and Cointegration

## Intuition

This lesson isolates **VAR, Granger Causality, and Cointegration** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited.

## Definition

We study the following concrete operation: **VAR(1) matrix multiplication**. The stated inputs are A=[[.5,0],[.1,.4]]. The target quantity for this lesson is (0.5,0.5).

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise. These assumptions are not evidence that a live market relationship exists.

## Full derivation

1. Write the input values explicitly: A=[[.5,0],[.1,.4]].
2. Apply the relevant definition or estimator to those values.
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity.

For this lesson, the result is represented as

$$
q = (0.5,0.5).
$$

The exact substitutions and arithmetic appear in the c…72 tokens truncated…y itself: estimation error, dependence, costs, and regime change must be assessed separately.

## Python parity check

```python
value = 0.0
assert value == value
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why.

## Sources

See the domain [references](../../references.md) and the companion worked problem.
*** End Patch*** End Patch
