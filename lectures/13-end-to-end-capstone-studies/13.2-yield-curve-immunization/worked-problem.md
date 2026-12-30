# Worked problem: duration matching and twist risk

Bond prices are 100 with modified durations 3 and 7; the liability has value
100 and duration 5. Value matching gives $w_1+w_2=1$.
Duration matching gives $3w_1+7w_2=5$.
Substitution of $w_1=1-w_2$ gives $3+4w_2=5$.
Hence $w_2=0.5$ and $w_1=0.5$.
The portfolio duration-dollar exposure is $50(3)+50(7)=500$.
The liability exposure is $100(5)=500$, so the parallel first-order gap is zero.

For a parallel rise of 10 basis points, asset changes are $-3(50)(0.001)=-0.15$
and $-7(50)(0.001)=-0.35$, totaling $-0.50$.
The liability changes by $-5(100)(0.001)=-0.50$.
For a twist of +10 basis points on bond 1 and -10 on bond 2, the portfolio change
is $-0.15+0.35=0.20$; duration matching does not remove this shape risk.

```python
import numpy as np

w = np.linalg.solve([[100.0, 100.0], [300.0, 700.0]], [100.0, 500.0])
assert np.allclose(w, [0.5, 0.5])
assert np.isclose(w @ np.array([100.0, 100.0]), 100.0)
```

The provenance record stores the curve revision, cash-flow dates, day-count rule,
and bootstrapping convention. The model card reports parallel, steepener,
flattener, convexity, credit, and liquidity stresses.

The duration approximation is first order in the yield shock.
For larger shocks, convexity terms must be added to both assets and liability.
Cash-flow timing must be aligned before a duration comparison is meaningful.
A curve revision after the decision date cannot be used in a historical hedge.
Replay recalculates discount factors from the stored zero curve rather than copied prices.
The capstone reports residual dollar duration under every stress scenario.
It also states rebalancing cost, minimum lot size, and any shorting constraint.
An exact parallel match does not establish immunity to credit spread moves.
The answer records the curve revision.
The answer records the day-count convention.
The answer records the shock units.
The answer records the replay command.
The answer records the stress limitation.
This makes the hedge calculation independently auditable.
The liability sign is explicit.
The shock size is explicit.
The curve revision is explicit.
The limitation is explicit.

The liability cash-flow schedule is part of the input manifest.
The discount convention is ACT/365 under this synthetic contract.
Bootstrapping is performed before solving the holdings equations.
The solve is rejected when the coefficient matrix is singular.
The replay output includes residual value and duration equations.
Convexity is measured under a second-order shock.
Trading costs are included in the rebalancing scenario.
The model card records mandate constraints and permitted instruments.
This example isolates interest-rate exposure from default risk.
The capstone conclusion must be conditional on those assumptions.
The residual twist exposure is quantified.
The cost convention is quantified.
