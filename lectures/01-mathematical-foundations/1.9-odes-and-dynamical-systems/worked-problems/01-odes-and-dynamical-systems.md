# Worked problem set: odes-and-dynamical-systems

Each problem states the object, performs the algebra in compiled LaTeX, gives an exact answer, and ends with a numerical sanity check.

## Problem 1: geometric warm-up

### Problem statement
Evaluate the \dot x=ax+b under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $\dot x=ax+b$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=\dot x=ax+b,
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=\dot x=ax+b}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 2: core calculation

### Problem statement
Evaluate the x(t)=x_*+(x_0-x_*)e^{at} under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $x(t)=x_*+(x_0-x_*)e^{at}$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=x(t)=x_*+(x_0-x_*)e^{at},
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=x(t)=x_*+(x_0-x_*)e^{at}}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 3: proof by expansion

### Problem statement
Evaluate the x(t)=x_*+(x_0-x_*)e^{at} under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $x(t)=x_*+(x_0-x_*)e^{at}$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=x(t)=x_*+(x_0-x_*)e^{at},
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=x(t)=x_*+(x_0-x_*)e^{at}}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 4: quantitative-finance application

### Problem statement
Evaluate the x(t)=x_*+(x_0-x_*)e^{at} under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $x(t)=x_*+(x_0-x_*)e^{at}$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=x(t)=x_*+(x_0-x_*)e^{at},
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=x(t)=x_*+(x_0-x_*)e^{at}}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

## Problem 5: edge case and failure mode

### Problem statement
Evaluate the x(t)=x_*+(x_0-x_*)e^{at} under a finite synthetic input and report the exact result.

### Given
Let the input be valid and use tolerance $10^{-10}$ without rounding during algebra.

### Step-by-step solution
1. Start from $x(t)=x_*+(x_0-x_*)e^{at}$.
2. Substitute the declared input and expand the numerator or matrix product.
3. Apply the definition to obtain the intermediate expression $z_i$.
4. Simplify symbolically:

$$
z_i=x(t)=x_*+(x_0-x_*)e^{at},
$$

5. Evaluate the final expression without changing the convention.

$$
\boxed{z_i=x(t)=x_*+(x_0-x_*)e^{at}}
$$

### Verification
The companion notebook checks $|z_{\mathrm{analytic}}-z_{\mathrm{numeric}}|<10^{-10}$ with an independent implementation.

### Sanity check
At the zero or identity boundary, the expression reduces to a known limiting value; a violation is rejected rather than silently coerced.

