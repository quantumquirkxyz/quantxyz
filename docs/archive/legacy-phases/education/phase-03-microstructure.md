# Phase 3 — Markets and Microstructure

## Event-time model

A market-data record must preserve event time, receive time where available, venue, sequence identifier, side, price, quantity and event type. Sorting by a local receive timestamp alone can create false causality. The reconstruction policy must define how ties, gaps, duplicates, stale quotes and crossed books are handled.

## Core quantities

For best bid (b), best ask (a), and positive displayed quantities (q_b,q_a):

[
m=
rac{a+b}{2},qquad s=a-b,
]

[
I=
rac{q_b-q_a}{q_b+q_a}.
]

The microprice

[
p_mu=
rac{q_a b+q_b a}{q_a+q_b}
]

weights the opposite quote by the displayed size. It is a conditional diagnostic under a chosen order-book model, not a guaranteed predictor.

## Price impact

A signed event-flow study must define the sign convention, horizon, mid-price return, filtering, and treatment of cancellations. A result can be confounded by spread bounce, stale quotes, hidden liquidity, queue position, selection bias and venue fragmentation. The repository therefore requires a data manifest and a cost report before any predictive interpretation.

## Reproducible exercise

Construct two valid quote snapshots and compute (m,s,I,p_mu) by hand before calling the implementation. Add a crossed-book case and verify that the validation layer rejects or explicitly labels it according to the declared policy.

## Competence check

Explain why a high positive imbalance can coexist with a negative subsequent return. Include at least two mechanisms.
