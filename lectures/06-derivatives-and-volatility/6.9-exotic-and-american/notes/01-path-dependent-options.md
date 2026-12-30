# 6.9 Path-dependent and American options

## Intuition and prerequisites

European payoff depends only on terminal spot. Barrier and Asian claims depend
on the path, while an American claim also allows the holder to choose exercise
time. This changes both state variables and numerical methods.

```mermaid
flowchart LR
    Path[Price path] --> Barrier[Barrier event]
    Path --> Average[Running average]
    Path --> Exercise[Exercise decision]
    Barrier --> Value[Path-dependent value]
    Average --> Value
    Exercise --> Value
```

## Definitions and assumptions

A down-and-out call with barrier $H$ pays $(S_T-K)^+$ only if
$\min_{0\le t\le T}S_t>H$. An American value satisfies

$$V(t,S)=\max\{\text{exercise payoff},\text{continuation value}\}.$$

## Derivation

For a discretised path $S_0,S_1,\ldots,S_n$, the arithmetic average is
$A_n=n^{-1}\sum_{j=1}^{n}S_j$. A barrier indicator is
$I=\mathbf1\{\min_jS_j>H\}$. A Monte Carlo payoff is therefore
$I(S_n-K)^+$, while an Asian call payoff is $(A_n-K)^+$.

## Worked numbers

For the path $(100,104,98,110)$ and $K=100$, the average is
$(104+98+110)/3=104$. An Asian call payoff is $104-100=4$. With barrier
$H=99$, the path minimum is $98$, so the down-and-out call payoff is $0$.

## Pitfalls and code bridge

Discrete barrier monitoring misses intrastep barrier crossings; American exercise
needs a continuation estimate. Do not reuse a European formula without stating
the exercise and monitoring convention. Continue by implementing a separate
Monte Carlo or least-squares method with its own tests.
