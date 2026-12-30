# 4.9 Least-squares calibration

## 1. Intuition and purpose

Calibration chooses model parameters so model outputs approximate observations.
The objective is an estimation device, not proof that the model is true.

## 2. Prerequisites and diagram

```mermaid
flowchart LR
    A[Parameters] --> B[Model outputs]
    B --> C[Residuals]
    C --> D[Objective]
    D --> A
```

## 3. Objective and assumptions

For observations $y_i$ and model values $m_i(\theta)$, ordinary least squares
minimizes

$$
J(\theta)=\sum_{i=1}^n(y_i-m_i(\theta))^2.
$$

The loss treats observations as comparable and uses squared error; different
noise models require different weighting or likelihoods.

## 4. One-parameter derivation

Let $m_i(\theta)=\theta x_i$. Differentiating,

$$
J(\theta)=\sum_i(y_i-\theta x_i)^2,
$$

$$
J'(\theta)=\sum_i2(y_i-\theta x_i)(-x_i)
=-2\sum_i x_iy_i+2\theta\sum_i x_i^2.
$$

Setting $J'(\theta)=0$ gives

$$
\widehat\theta=\frac{\sum_i x_iy_i}{\sum_i x_i^2}.
$$

## 5. Worked numbers

For $(x_1,y_1)=(1,2)$ and $(x_2,y_2)=(2,5)$,

$$
\widehat\theta=\frac{1(2)+2(5)}{1^2+2^2}=\frac{12}{5}=2.4.
$$

Model values are $2.4$ and $4.8$; residuals are $-0.4$ and $0.2$, so
$J=0.16+0.04=0.20$.

## 6. Pitfalls

Low training error can result from overfitting, non-identifiability, or data
leakage. Calibration error and model misspecification are distinct.

## 7. Code bridge

Use deterministic synthetic data, document the objective, and test recovered
parameters against a known construction before using market data.
