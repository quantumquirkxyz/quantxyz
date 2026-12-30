# Worked problem: bootstrap uncertainty

## Assumptions

The observations are treated as an independent sample for this introductory
bootstrap exercise. That assumption is not generally valid for time-series
returns and must be replaced by a block or dependent bootstrap when serial
dependence matters.

For observations (x=(1,2,3,4)), the sample mean is

$$
\bar{x}=\frac{1+2+3+4}{4}=2.5.
$$

Draw bootstrap samples of size four with replacement, compute each resampled mean, and use the empirical quantiles as an uncertainty summary. The notebook fixes the random seed so the exercise is reproducible. A bootstrap interval describes sampling uncertainty under the resampling assumptions; it is not a guarantee about future market returns.
