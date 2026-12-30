# Worked problem: cancellation and relative error

Suppose the intended difference is $x-y=0.000001$. An implementation returns
$0.0000008$. The absolute error is

$$
|0.0000008-0.0000010|=0.0000002=2\times10^{-7}.
$$

The relative error is

$$
\frac{2\times10^{-7}}{1\times10^{-6}}=0.2=20\%.
$$

The absolute error looks small in isolation, but it is large relative to the
quantity being measured. The correct response is to inspect conditioning and
use a stable reformulation when available.
