# 13.2 Capstone contract: curve bootstrapping and immunization

## Intuition

Immunization chooses holdings whose value and first-order rate sensitivity
match a liability. It is a constrained replication problem, not simply “buy a
long bond.”

## Definition and complete numbers

For asset price $P_A$, duration $D_A$, and liability price $P_L$, two positions
$w_1,w_2$ satisfy value matching $w_1P_1+w_2P_2=P_L$ and duration matching
$w_1P_1D_1+w_2P_2D_2=P_LD_L$.

Let $P_1=P_2=100$, $D_1=2$, $D_2=6$, $P_L=100$, $D_L=4$. Divide both equations
by $100$: $w_1+w_2=1$ and $2w_1+6w_2=4$. Subtract twice the first equation:
$4w_2=2$, so $w_2=0.5$ and $w_1=0.5$.

## Python parity check

```python
import numpy as np

solution = np.linalg.solve([[100, 100], [200, 600]], [100, 400])
assert np.allclose(solution, [0.5, 0.5])
```

## Limitations

Duration matching does not immunize against curve twists, convexity mismatch,
credit migration, or cash-flow uncertainty.
