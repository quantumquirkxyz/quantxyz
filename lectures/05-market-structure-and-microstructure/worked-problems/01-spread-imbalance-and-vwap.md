# Worked problem: spread, imbalance, and VWAP

## Assumptions

The quote sizes are positive quantities at one timestamp, prices use one
consistent currency unit, and the listed trades are the complete synthetic
sample for the VWAP calculation.

Given bid (99) with size (40), ask (101) with size (10), and trades ((100,2),(101,3)):

1. Midpoint: $(99+101)/2=100$.
2. Quoted spread: $101-99=2$.
3. Top-of-book imbalance: $(40-10)/(40+10)=0.6$.
4. Trade VWAP: $(100\cdot2+101\cdot3)/(2+3)=100.6$.

The synthetic order-book notebook computes these quantities and plots their evolution.
