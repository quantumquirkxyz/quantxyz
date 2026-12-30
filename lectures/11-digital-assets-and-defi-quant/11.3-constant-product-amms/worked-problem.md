# Worked problem: fee-adjusted AMM output

For reserves $(500,2000)$, input $50$, and fee $.003$, effective input is
$49.85$. Output is $2000(49.85)/(500+49.85)=181.3221787760$. Evaluating the
fraction gives approximately $181.3221787760$, so use Python to retain full
precision rather than rounding an intermediate value. The exercise is to
compare this output with the zero-fee result and quantify the fee effect.
