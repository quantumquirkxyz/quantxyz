# Python data model and typing

## The problem

Quantitative code moves values with different meanings: a price, a return, a
year fraction, and a volatility can all be represented by float. The runtime
will not stop 100 currency units from being added to 0.20 return units unless a
contract surrounds the value.

## Immutable records

~~~python
from dataclasses import dataclass
from typing import Protocol, TypeAlias

YearFraction: TypeAlias = float


@dataclass(frozen=True, slots=True)
class Quote:
    bid: float
    ask: float
    timestamp_ns: int

    def mid(self) -> float:
        if self.bid < 0 or self.ask < self.bid:
            raise ValueError("quote requires 0 <= bid <= ask")
        return (self.bid + self.ask) / 2.0
~~~

Frozen records cannot change after entering a ledger, while slots prevents
accidental attributes and limits memory overhead. Validation remains explicit:
a type checker cannot infer an ordering rule such as bid less than or equal to
ask.

## Protocols and structural interfaces

~~~python
class DiscountCurve(Protocol):
    def discount_factor(self, maturity: YearFraction) -> float: ...
~~~

Any object with this method can price a cash flow. The caller depends on
behavior rather than a concrete class, so a flat curve can be replaced in a
test. Mypy catches a missing method before a numerical experiment.

## Why strict typing catches finance bugs

Type hints catch mismatched API shapes, forgotten return paths, and accidental
None values. They do not prove that a formula is correct, and they do not
replace runtime domain checks. A typed maturity is still a float that must
reject negative time.

## Competence check

Add a currency field to Quote, write a test rejecting ask less than bid, and run
mypy src. Explain which error is static and which is runtime.
