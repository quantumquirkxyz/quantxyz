# Worked problem 5.5: benchmark decomposition

A buy order has decision price (P_0=100) and fills (2) units at (101) and
(3) units at (102).

1. Filled quantity (Q=2+3=5).
2. Executed notional (N=2(101)+3(102)=202+306=508).
3. Execution VWAP (=N/Q=508/5=101.6).
4. Implementation shortfall (=101.6-100=1.6) USD/unit.
5. Total shortfall (=1.6(5)=8) USD.

The benchmark, side, and horizon are part of the result; changing the
benchmark changes the reported shortfall.
