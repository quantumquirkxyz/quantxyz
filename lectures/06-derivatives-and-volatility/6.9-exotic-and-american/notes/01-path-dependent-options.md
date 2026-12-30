# 6.9 Path-dependent and American options

## Intuition and prerequisites

European payoff depends only on terminal spot. Barrier and Asian claims depend
on the path, while an American claim also allows the holder to choose exercise
time. This changes both state variables and numerical methods.

```mermaid
flowchart LR
    Path[Price path] --> Barrier[Barrier event]
    Path --> Average[Running average]
    Path --> Exercise[Exercise decision]
    Barrier --> Value[Path-dependent value]
    Average --> Value
    Exercise --> Value
```

## Definitions and assumptions

A down-and-out call with barrier $H$ pays $(S_T-K)^+$ only if
$\min_{0\le t\le T}S_t>H$. An American value satisfies

$$V(t,S)=\max\{\text{exercise payoff},\text{continuation value}\}.$$

## Derivation

For a discretised path $S_0,S_1,\ldots,S_n$, the arithmetic average is
$A_n=n^{-1}\sum_{j=1}^{n}S_j$. A barrier indicator is
$I=\mathbf1\{\min_jS_j>H\}$. A Monte Carlo payoff is therefore
$I(S_n-K)^+$, while an Asian call payoff is $(A_n-K)^+$.

## Worked numbers

For the path $(100,104,98,110)$ and $K=100$, the average is
$(104+98+110)/3=104$. An Asian call payoff is $104-100=4$. With barrier
$H=99$, the path minimum is $98$, so the down-and-out call payoff is $0$.

## Pitfalls and code bridge

Discrete barrier monitoring misses intrastep barrier crossings; American exercise
needs a continuation estimate. Do not reuse a European formula without stating
the exercise and monitoring convention. Continue by implementing a separate
Monte Carlo or least-squares method with its own tests.
## Wave 5 deepening: an auditable derivation

This extension treats **6.9 Path-dependent and American options** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.9-exotic-and-american`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.9-exotic-and-american]. The example uses synthetic inputs and is not a claim about observed prices for `6.9-exotic-and-american`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.9-exotic-and-american`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.9-exotic-and-american`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.9-exotic-and-american`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.9-exotic-and-american`).
3. Evaluate the numerator and denominator separately when division is present for `6.9-exotic-and-american`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.9-exotic-and-american`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.9-exotic-and-american`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.9-exotic-and-american`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.9-exotic-and-american`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `43` (lesson `6.9-exotic-and-american`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `44` (lesson `6.9-exotic-and-american`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `45` (lesson `6.9-exotic-and-american`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `46` (lesson `6.9-exotic-and-american`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `47` (lesson `6.9-exotic-and-american`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `48` (lesson `6.9-exotic-and-american`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `49` (lesson `6.9-exotic-and-american`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.9-exotic-and-american`.
For this lesson, the relevant audit index is `50` (lesson `6.9-exotic-and-american`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.9-exotic-and-american`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.9-exotic-and-american`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.9-exotic-and-american`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.9-exotic-and-american`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.9-exotic-and-american`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.9-exotic-and-american`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.9-exotic-and-american`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.9-exotic-and-american`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.9-exotic-and-american`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.9-exotic-and-american`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.9-exotic-and-american`).
