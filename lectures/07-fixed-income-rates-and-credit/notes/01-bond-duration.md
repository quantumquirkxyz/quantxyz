# 7.1 Bond price, duration, and convexity

## Intuition

A fixed-coupon bond is a list of future cash flows. Its price is the present
value of those cash flows. Duration measures first-order sensitivity to yield;
convexity measures the leading curvature correction.

## Definitions and assumptions

For cash flow $CF_t$ at time $t$ and continuously compounded yield $y$,

$$P(y)=\sum_{t=1}^{n}CF_t e^{-yt}.$$

We assume annual periods, no default, no tax, and a flat continuously
compounded curve.

## Derivation

Differentiate term by term:

$$
\frac{dP}{dy}=\sum_{t=1}^{n}(-t)CF_t e^{-yt}.
$$

Divide by $P$ and define Macaulay duration

$$D_M=\frac{\sum_t tCF_te^{-yt}}{P}.
$$

Then $dP/dy=-PD_M$. The second derivative is

$$
\frac{d^2P}{dy^2}=\sum_t t^2CF_te^{-yt},
$$

which gives convexity $K=P^{-1}d^2P/dy^2$ and the approximation

$$
\Delta P\approx-PD_M\Delta y+\frac12PK(\Delta y)^2.
$$

## Worked numbers

Take a two-year bond with $CF_1=5$, $CF_2=105$, and $y=0.04$.

$$
PV_1=5e^{-0.04}=4.803947,
\qquad PV_2=105e^{-0.08}=96.927217,
$$

so $P=101.731164$. The duration numerator is

$$
1(4.803947)+2(96.927217)=198.658381,
$$

and $D_M=198.658381/101.731164=1.952778$. A yield increase of
$\Delta y=0.001$ predicts $\Delta P\approx-0.1986$ before the convexity
correction.

## Pitfalls and bridge

Duration depends on the cash-flow and discount convention. DV01 is a money
sensitivity, not a percentage sensitivity. The notebook recomputes the cash
flows and compares the approximation with exact repricing.
