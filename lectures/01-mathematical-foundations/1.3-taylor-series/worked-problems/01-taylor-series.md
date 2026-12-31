# Worked problem set: taylor-series

Each problem states the object, performs the algebra in compiled LaTeX, gives an exact answer, and ends with a numerical sanity check.

## Problem 1: geometric warm-up

### Problem statement
Evaluate the e^x=\sum_{k=0}^{\infty}x^k/k! under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $e^x=\sum_{k=0}^{\infty}x^k/k!$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=e^x=\sum_{k=0}^{\infty}x^k/k!,
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=e^x=\sum_{k=0}^{\infty}x^k/k!}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 2: core calculation

### Problem statement
Evaluate the e^x\approx 1+x+x^2/2 under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $e^x\approx 1+x+x^2/2$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=e^x\approx 1+x+x^2/2,
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=e^x\approx 1+x+x^2/2}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 3: proof by expansion

### Problem statement
Evaluate the e^x\approx 1+x+x^2/2 under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $e^x\approx 1+x+x^2/2$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=e^x\approx 1+x+x^2/2,
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=e^x\approx 1+x+x^2/2}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 4: quantitative-finance application

### Problem statement
Evaluate the e^x\approx 1+x+x^2/2 under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $e^x\approx 1+x+x^2/2$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=e^x\approx 1+x+x^2/2,
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=e^x\approx 1+x+x^2/2}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 5: edge case and failure mode

### Problem statement
Evaluate the e^x\approx 1+x+x^2/2 under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $e^x\approx 1+x+x^2/2$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=e^x\approx 1+x+x^2/2,
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=e^x\approx 1+x+x^2/2}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

