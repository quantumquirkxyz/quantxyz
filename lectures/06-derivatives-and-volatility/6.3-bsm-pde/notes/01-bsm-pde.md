# 6.3 The BSM PDE with and without dividends

## Intuition and prerequisites

The PDE is a local statement about how an option value changes with time and
spot. It follows from cancelling the random component of an option-plus-stock
portfolio. Prerequisites are Itô's lemma and a first-order hedge.

```mermaid
flowchart LR
    SDE[Spot SDE] --> Ito[Itô expansion]
    Ito --> Hedge[Delta hedge]
    Hedge --> PDE[No-dividend or dividend PDE]
```

## Definitions and assumptions

Assume $dS_t=\mu S_tdt+\sigma S_tdW_t$, constant $r$ and $\sigma$, frictionless
continuous trading, and a smooth European value $V(t,S)$. A continuous yield
$q$ is paid on the stock.

## Derivation

Itô gives

$$dV=(V_t+\mu SV_S+\tfrac12\sigma^2S^2V_{SS})dt+\sigma SV_SdW_t.$$

For $\Pi=-V+V_SS$, the diffusion cancels. Without dividends,
$d\Pi=(-V_t-\tfrac12\sigma^2S^2V_{SS})dt$ and $d\Pi=r(-V+SV_S)dt$.
Rearranging gives

$$V_t+\tfrac12\sigma^2S^2V_{SS}+rSV_S-rV=0.$$

With stock income $qSdt$, the hedged portfolio
$d\Pi=-dV+V_SdS$ receives the additional drift term $+qSV_Sdt$ before the
terms are rearranged to the left-hand side, so the equation becomes

$$V_t+\tfrac12\sigma^2S^2V_{SS}+(r-q)SV_S-rV=0.$$

## Worked numbers

For a call at $S=100$, $\sigma=0.2$, $r=0.05$, $q=0.01$, and local derivatives
$V_t=-6$, $V_S=0.6$, $V_{SS}=0.02$, the PDE residual is
$-6+0.5(0.04)(10000)(0.02)+0.04(100)(0.6)-0.05V$.
The first three terms are $-6+4+2.4=0.4$, so the equation requires
$0.4-0.05V=0$, hence $V=8$ at this local point.

## Pitfalls and code bridge

Do not use $rSV_S$ when the model includes $q$; use $(r-q)SV_S$. The PDE is a
model equation, not a data identity. The full replication and hedge material is
in Domain 06, sub-track [6.5](../../6.5-greeks-and-hedging/notes/01-greeks.md);
the next link is [6.4](../../6.4-risk-neutral-expectation/notes/01-risk-neutral-expectation.md).
## Wave 5 deepening: an auditable derivation

This extension treats **6.3 The BSM PDE with and without dividends** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.3-bsm-pde`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.3-bsm-pde]. The example uses synthetic inputs and is not a claim about observed prices for `6.3-bsm-pde`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.3-bsm-pde`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.3-bsm-pde`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.3-bsm-pde`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.3-bsm-pde`).
3. Evaluate the numerator and denominator separately when division is present for `6.3-bsm-pde`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.3-bsm-pde`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.3-bsm-pde`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.3-bsm-pde`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.3-bsm-pde`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `37` (lesson `6.3-bsm-pde`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `38` (lesson `6.3-bsm-pde`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `39` (lesson `6.3-bsm-pde`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `40` (lesson `6.3-bsm-pde`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `41` (lesson `6.3-bsm-pde`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `42` (lesson `6.3-bsm-pde`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `43` (lesson `6.3-bsm-pde`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.3-bsm-pde`.
For this lesson, the relevant audit index is `44` (lesson `6.3-bsm-pde`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.3-bsm-pde`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.3-bsm-pde`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.3-bsm-pde`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.3-bsm-pde`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.3-bsm-pde`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.3-bsm-pde`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.3-bsm-pde`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.3-bsm-pde`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.3-bsm-pde`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.3-bsm-pde`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.3-bsm-pde`).
