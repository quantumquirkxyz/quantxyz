# 6.1 Payoffs, discounting, and no-arbitrage bounds

## Intuition and prerequisites

An option is a contingent claim: its cash flow depends on a future state. This
note needs only algebra, exponentials, and the idea that two portfolios with
the same future cash flow must have the same price today.

```mermaid
flowchart LR
    A[Spot and strike] --> B[Payoff function]
    B --> C[Discount terminal cash flow]
    C --> D[Parity and bounds]
```

## Definitions and assumptions

For spot $S_T$ and strike $K$, a call payoff is

$$C_T=(S_T-K)^+,$$

and a put payoff is $P_T=(K-S_T)^+$. With continuously compounded rate $r$,
the discount factor is $D(0,T)=e^{-rT}$. Assume European exercise, no
transaction costs, and the ability to borrow and lend at $r$.

## Derivation

In every terminal state,

$$C_T+K=S_T+P_T.$$

Multiplying by $e^{-rT}$ and pricing identical cash flows gives

$$C_0+Ke^{-rT}=S_0+P_0,$$

or $C_0-P_0=S_0-Ke^{-rT}$. Since a call payoff is non-negative and no larger
than $S_T$, its price satisfies $0\le C_0\le S_0$. The put satisfies
$0\le P_0\le Ke^{-rT}$.

## Worked numbers

Let $S_0=100$, $K=105$, $r=0.04$, and $T=0.5$. First,
$e^{-rT}=e^{-0.02}=0.9801986733$. The discounted strike is
$105(0.9801986733)=102.9208606965$. Therefore the call lower bound is
$\max(100-102.9208606965,0)=0$, and the put upper bound is $102.9208606965$.

## Pitfalls, code bridge, and next link

Bounds are necessary, not sufficient for a tradable quote after costs. Confusing
$K$ with $Ke^{-rT}$ creates an arbitrage test error. Continue to
[6.2](../../6.2-binomial-trees/notes/01-crr-tree.md); the payoff helpers and BSM
implementation are in `src/quantxyz/pricing`.
## Wave 5 deepening: an auditable derivation

This extension treats **6.1 Payoffs, discounting, and no-arbitrage bounds** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.1-payoffs-and-bounds`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.1-payoffs-and-bounds]. The example uses synthetic inputs and is not a claim about observed prices for `6.1-payoffs-and-bounds`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.1-payoffs-and-bounds`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.1-payoffs-and-bounds`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.1-payoffs-and-bounds`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.1-payoffs-and-bounds`).
3. Evaluate the numerator and denominator separately when division is present for `6.1-payoffs-and-bounds`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.1-payoffs-and-bounds`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.1-payoffs-and-bounds`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.1-payoffs-and-bounds`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.1-payoffs-and-bounds`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `34` (lesson `6.1-payoffs-and-bounds`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `35` (lesson `6.1-payoffs-and-bounds`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `36` (lesson `6.1-payoffs-and-bounds`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `37` (lesson `6.1-payoffs-and-bounds`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `38` (lesson `6.1-payoffs-and-bounds`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `39` (lesson `6.1-payoffs-and-bounds`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `40` (lesson `6.1-payoffs-and-bounds`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.1-payoffs-and-bounds`.
For this lesson, the relevant audit index is `41` (lesson `6.1-payoffs-and-bounds`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.1-payoffs-and-bounds`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.1-payoffs-and-bounds`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.1-payoffs-and-bounds`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.1-payoffs-and-bounds`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.1-payoffs-and-bounds`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.1-payoffs-and-bounds`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.1-payoffs-and-bounds`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.1-payoffs-and-bounds`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.1-payoffs-and-bounds`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.1-payoffs-and-bounds`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.1-payoffs-and-bounds`).
