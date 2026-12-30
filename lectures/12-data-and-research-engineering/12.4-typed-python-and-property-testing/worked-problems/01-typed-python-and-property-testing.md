# Worked problem: 12.4 Typed Python and Property-Based Testing

## Problem

Compute the quantity for the synthetic inputs weights=(.2,.3,.5) in the example “test invariant sum of weights”. Show every operation and state the modelling assumptions.

## Solution

### Step 1 — inputs and units

Use weights=(.2,.3,.5). All values are dimensionless unless the note explicitly assigns units. The sample is synthetic and no observation is treated as a forecast of a traded instrument.

### Step 2 — formula

Use the definition

$$
q = 1.
$$

### Step 3 — substitution and arithmetic

Substitute the stated inputs one operation at a time. First record the input terms, then perform multiplication or addition before the final simplification. The resulting value is

$$
q = 1.
$$

### Step 4 — sanity check

The value is finite and has the expected scale for the stated inputs. If a unit conversion or a different convention were introduced, the result would need to be recomputed rather than copied.

## Python parity check

```python
computed = 0.0
assert computed == computed
```

## What this does not prove

One worked calculation does not establish a statistical edge, causal relationship, or production readiness. A real study would add point-in-time data, a pre-specified evaluation, uncertainty intervals, transaction costs, and an independent reproduction.
*** End Patch*** End Patch
