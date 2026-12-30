# Track 06 overview — derivatives and volatility hierarchy

This overview explains how the ten sub-tracks connect. The assumptions are
European exercise for the BSM bridge, deterministic synthetic inputs, and
explicit numerical error controls. The later exotic and stochastic-volatility
lessons relax these assumptions rather than silently reusing the closed form.

The central parity example uses $S_0=K=100$, $r=0.05$, $T=1$, and
$\sigma=0.20$. It gives $d_1=0.35$, $d_2=0.15$,
$N(d_1)=0.636831$, $N(d_2)=0.559618$, call value
$C_0=10.450584$, and put value $P_0=5.573526$.
The parity difference is $C_0-P_0=4.87705755$ under these no-dividend inputs.

The dependency graph is:

```mermaid
flowchart TD
    A[6.1 Payoffs] --> B[6.2 Trees]
    B --> C[6.3 PDE]
    C --> D[6.5 Greeks]
    D --> E[6.7 Implied volatility]
    E --> F[6.8 Surfaces]
```

Each sub-track repeats the sequence intuition, definitions, derivation, worked
numbers, pitfalls, and code bridge. The notebooks use `src/quantxyz` and
assert the identities stated in the notes.
