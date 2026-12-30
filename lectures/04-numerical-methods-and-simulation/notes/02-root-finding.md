# Root Finding: Brackets, Newton Steps, and Stopping Rules

## Intuition and assumptions

Calibration often asks for $f(x)=0$: an implied volatility is a root of model
price minus observed price. Bisection keeps a sign-changing bracket and is
robust. Newton--Raphson uses a local tangent and is faster near a simple root,
but can diverge when the derivative is small or the initial value is poor.

## Derivation

For a current value $x_k$, approximate $f$ by its tangent:

$$
f(x)\approx f(x_k)+f'(x_k)(x-x_k).
$$

Set the approximation to zero and solve for $x$:

$$
0=f(x_k)+f'(x_k)(x_{k+1}-x_k),
$$

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}.
$$

For $f(x)=x^2-2$, $x_0=1.5$ gives

$$
x_1=1.5-\frac{1.5^2-2}{2(1.5)}
=1.5-\frac{0.25}{3}=1.4166666667.
$$

The next residual is $1.4166666667^2-2=0.0069444445$, and the next iterate is

$$
x_2=1.4166666667-\frac{0.0069444445}{2(1.4166666667)}
=1.4142156863.
$$

The root is $\sqrt{2}=1.4142135624$. A robust implementation checks residual,
step size, derivative, iteration limit, and bracket validity.
