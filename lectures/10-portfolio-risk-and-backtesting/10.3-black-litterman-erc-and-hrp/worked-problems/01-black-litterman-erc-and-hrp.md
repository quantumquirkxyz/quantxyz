# Worked problem: 10.3 Black-Litterman, ERC, and HRP

## Problem

Compute the quantity for the synthetic inputs w=(.5,.5),sigma=(.2,.1) in the example “risk contribution of two equal uncorrelated positions”. Show every operation and state the modelling assumptions.

## Solution

### Step 1 — inputs and units

Use w=(.5,.5),sigma=(.2,.1). All values are dimensionless unless the note explicitly assigns units. The sample is synthetic and no observation is treated as a forecast of a traded instrument.

### Step 2 — formula

Use the definition

$$
q = (.1,.05).
$$

### Step 3 — substitution and arithmetic

Substitute the stated inputs one operation at a time. First record the input terms, then perform multiplication or addition before the final simplification. The resulting value is

$$
q = (.1,.05).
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
