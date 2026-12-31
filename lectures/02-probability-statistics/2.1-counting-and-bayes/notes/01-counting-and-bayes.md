# Counting and Bayes' theorem

## Objective and prerequisites

This note derives conditional probability and Bayes' theorem from finite sample spaces. It assumes set notation, fractions, and basic algebra. The result is useful for diagnostic signals, regime classification, and model updating, but it does not establish predictive power without data validation.

## Definitions and assumptions

Let $A$ denote an event and $B$ an observed event with $P(B)>0$. Conditional probability is defined by

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}.
$$

The multiplication rule follows by solving for the intersection:

$$
P(A\cap B)=P(A\mid B)P(B).
$$

Assumptions are explicit: the sample space is fixed before observing $B$, all probabilities are measured under the same information set, and decimal values are rounded only after the exact fraction is obtained.

## Derivation of Bayes' theorem

Apply the multiplication rule in both orders:

$$
P(A\cap B)=P(A\mid B)P(B)=P(B\mid A)P(A).
$$

Because $P(B)>0$, divide both sides by $P(B)$:

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}.
$$

If $A$ and its complement partition the sample space, then $P(B)=P(B\mid A)P(A)+P(B\mid A^c)P(A^c)$. This is the law of total probability, not an independence assumption.

## Worked example

Suppose $P(A)=0.02$, $P(B\mid A)=0.90$, and $P(B\mid A^c)=0.10$. First compute $P(A^c)=1-0.02=0.98$. Then

$$
P(B)=0.90(0.02)+0.10(0.98)=0.018+0.098=0.116.
$$

Substitution gives

$$
P(A\mid B)=\frac{0.90(0.02)}{0.116}=\frac{0.018}{0.116}=0.1551724138.
$$

The posterior is about $15.52\%$, not $90\%$, because the base rate is small. The sanity check is $P(A\mid B)\in[0,1]$ and the posterior is larger than the prior because $B$ is more likely under $A$.

## Counting connection

For equally likely outcomes, $P(A)=|A|/|\Omega|$. If $A$ and $B$ are finite events, $P(A\mid B)=|A\cap B|/|B|$ whenever $|B|>0$. This count-based definition and the ratio definition agree because each elementary outcome has probability $1/|\Omega|$.

## Common pitfalls and counterexamples

- Confusing $P(A\mid B)$ with $P(B\mid A)$ reverses the conditioning direction.
- Replacing $P(B)$ with $P(B\mid A)$ silently assumes $A$ is certain.
- Ignoring the base rate produces the base-rate fallacy.
- Independence would require $P(B\mid A)=P(B)$; the worked example violates that equality.

## Self-check with solution

If $P(A)=0.25$, $P(B\mid A)=0.60$, and $P(B\mid A^c)=0.20$, then $P(A^c)=0.75$ and $P(B)=0.60(0.25)+0.20(0.75)=0.30$. Therefore $P(A\mid B)=0.15/0.30=0.50$. The posterior doubles the prior because the likelihood ratio is $0.60/0.20=3$ while the prior odds are $1/3$.

## Quantitative-finance connection

Bayesian updating can describe how a researcher changes a distribution over parameters after observing data. The posterior is conditional on the likelihood, prior, and information boundary; it is not a guarantee that a trading signal survives transaction costs, multiple testing, or regime change.
