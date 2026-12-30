# Worked problem 5.1: quote interpretation

Assume prices are USD per unit and displayed sizes are units. The quote is
(b=49.00) with (q_b=3), (a=51.00) with (q_a=9).

1. Midpoint: (m=(49+51)/2=50) USD/unit.
2. Spread: (s=51-49=2) USD/unit.
3. Relative spread: (s/m=2/50=0.04=4\%\).
4. Queue imbalance:
   $$I=\frac{q_b-q_a}{q_b+q_a}=\frac{3-9}{3+9}=-\frac{1}{2}=-0.5.$$

The negative sign means more displayed quantity is at the ask in this
snapshot. It is descriptive, not a directional prediction.
