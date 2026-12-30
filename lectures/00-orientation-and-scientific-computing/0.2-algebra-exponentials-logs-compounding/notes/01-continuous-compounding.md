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
