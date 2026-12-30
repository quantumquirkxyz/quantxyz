# Continuous compounding: the first quantitative-finance calculation

## 1. Intuition and why it matters

An annual return can be quoted using simple arithmetic or using a continuously
compounded rate. The two conventions describe the same growth factor when they
are converted correctly. Quantitative finance uses logarithms because growth
over consecutive periods becomes addition.

## 2. Prerequisites and diagram

You need multiplication, powers, the natural logarithm, and the exponential
function.

```mermaid
flowchart LR
  A[Initial value] --> B[Growth factor]
  B --> C[Final value]
  C --> D[Log return]
```

## 3. Definitions and assumptions

Let $V_0>0$ be initial value and $V_T>0$ final value. The simple return is

$$
R=\frac{V_T-V_0}{V_0}=\frac{V_T}{V_0}-1.
$$

The log return is

$$
r=\ln\left(\frac{V_T}{V_0}\right)=\ln(1+R).
$$

We assume no cash flows, no fees, and positive values. These are calculation
assumptions, not market claims.

## 4. Derivation

Start with $R=V_T/V_0-1$. Add one to both sides:

$$
1+R=\frac{V_T}{V_0}.
$$

Apply the natural logarithm:

$$
\ln(1+R)=\ln\left(\frac{V_T}{V_0}\right)=r.
$$

Solving for the final value gives

$$
V_T=V_0e^r.
$$

For $n$ equal simple periods with per-period return $R_p$,

$$
\frac{V_T}{V_0}=(1+R_p)^n,
$$

so the equivalent continuously compounded total return is

$$
r=\ln\left((1+R_p)^n\right)=n\ln(1+R_p).
$$

## 5. Worked numerical example

Let $V_0=1{,}000$, $V_T=1{,}080$, and $T=2$ years.

First compute the simple total return:

$$
R=\frac{1{,}080-1{,}000}{1{,}000}=\frac{80}{1{,}000}=0.08=8\%.
$$

Now compute the log return:

$$
r=\ln\left(\frac{1{,}080}{1{,}000}\right)=\ln(1.08)=0.0769610411.
$$

The continuously compounded annual rate is obtained by dividing by two:

$$
r_{annual}=\frac{0.0769610411}{2}=0.0384805206=3.84805206\%.
$$

Reconstructing the final value checks the calculation:

$$
1{,}000e^{2(0.0384805206)}=1{,}000e^{0.0769610412}=1{,}080.0000001\approx1{,}080.
$$

## 6. Pitfalls

- Adding simple returns across periods ignores compounding.
- A log return is undefined for a non-positive value.
- A return convention must state whether dividends and fees are included.
- A historical return is an observation, not a forecast or a guarantee.

## 7. Bridge to code

The notebook verifies the identities with `math.isclose` and plots the mapping
between simple and log returns. The next sub-track introduces NumPy arrays and
floating-point error.

## References

See the domain `references.md` and the references used by the surrounding
mathematical foundations track.

## Beginner bridge for Continuous compounding: the first quantitative-finance calculation

The lesson on continuous compounding the first quantitative finance calculation asks which observable or state variable is being measured.
For continuous compounding the first quantitative finance calculation, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of continuous compounding the first quantitative finance calculation should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for continuous compounding the first quantitative finance calculation] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For continuous compounding the first quantitative finance calculation, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for continuous compounding the first quantitative finance calculation connected to the research question.

### Numerical bridge

For continuous compounding the first quantitative finance calculation, use a reference input of 6 units and a perturbed input of 7 units.
The absolute change for continuous compounding the first quantitative finance calculation is one unit, while the relative change is $1/6=0.1667$.
For continuous compounding the first quantitative finance calculation, this distinction matters whenever scale or units affect interpretation.

For continuous compounding the first quantitative finance calculation, the hand calculation is

$$
\Delta x=(7)-6=1.
$$

For continuous compounding the first quantitative finance calculation, the limiting case is obtained by setting the perturbation to zero.
The expected output for continuous compounding the first quantitative finance calculation is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For continuous compounding the first quantitative finance calculation, record the sampling frequency and timezone before calculating.
For continuous compounding the first quantitative finance calculation, record whether observations are synthetic, historical, or live.
For continuous compounding the first quantitative finance calculation, state whether parameters are known, estimated, or calibrated.
For continuous compounding the first quantitative finance calculation, state which data were available at the decision timestamp.
For continuous compounding the first quantitative finance calculation, declare the currency, unit scale, and annualization convention.
For continuous compounding the first quantitative finance calculation, distinguish a conditional model statement from an empirical claim.
For continuous compounding the first quantitative finance calculation, write the boundary case that should be true at zero exposure.
For continuous compounding the first quantitative finance calculation, write the perturbation whose direction has a known interpretation.
For continuous compounding the first quantitative finance calculation, store the configuration and random seed when randomness is used.
For continuous compounding the first quantitative finance calculation, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for continuous compounding the first quantitative finance calculation | Failure signal | continuous compounding the first quantitative finance calculation |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | continuous compounding the first quantitative finance calculation |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | continuous compounding the first quantitative finance calculation |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | continuous compounding the first quantitative finance calculation |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | continuous compounding the first quantitative finance calculation |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | continuous compounding the first quantitative finance calculation |

### Implementation bridge

For continuous compounding the first quantitative finance calculation, connect the equation to the matching function under `src/quantxyz/`.
For continuous compounding the first quantitative finance calculation, test one analytical value and one invalid input. For continuous compounding the first quantitative finance calculation, compare
the library output with an independently written reference, not a copied expression.
For continuous compounding the first quantitative finance calculation, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For continuous compounding the first quantitative finance calculation, a plausible result can still fail because the sample was revised after
the decision time. For continuous compounding the first quantitative finance calculation, dependence can invalidate an independent-error
formula. For continuous compounding the first quantitative finance calculation, omitted fees or constraints can reverse an economic conclusion.
For continuous compounding the first quantitative finance calculation, a calibrated parameter can fit the sample while failing out of sample.
For continuous compounding the first quantitative finance calculation, synthetic data can verify a code path but cannot prove a market edge.
For continuous compounding the first quantitative finance calculation, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For continuous compounding the first quantitative finance calculation, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For continuous compounding the first quantitative finance calculation, recompute the example after increasing the reference input by 10%.
For continuous compounding the first quantitative finance calculation, explain whether the absolute and relative conclusions agree. For
continuous compounding the first quantitative finance calculation, add a test for the zero-input boundary and one test for a non-finite value.
For continuous compounding the first quantitative finance calculation, finish with one sentence describing what this note does not prove.
