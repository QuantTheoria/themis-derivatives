"""Single-underlying European terminal cash flows (no path dependence)."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from enum import Enum
from .core import day, finite, positive, ThemisError

class Payoff(str,Enum):
    CALL="call"
    PUT="put"
    FORWARD="forward"
    CASH_CALL="cash_call"
    CASH_PUT="cash_put"
    ASSET_CALL="asset_call"
    ASSET_PUT="asset_put"
    FIXED="fixed"

@dataclass(frozen=True)
class European:
    kind: Payoff | str
    fixing: date | str
    payment: date | str
    strike: float = 0.0
    cash: float = 1.0
    quantity: float = 1.0
    exercise_equal: bool = False
    def __post_init__(self) -> None:
        try:
            object.__setattr__(self,"kind",Payoff(self.kind))
        except (ValueError,TypeError) as exc:
            raise ThemisError("unsupported payoff type") from exc
        object.__setattr__(self,"fixing",day(self.fixing))
        object.__setattr__(self,"payment",day(self.payment))
        if self.payment < self.fixing:
            raise ThemisError("payment precedes fixing")
        positive(self.strike,"strike",zero=self.kind==Payoff.FIXED)
        finite(self.cash,"cash")
        finite(self.quantity,"quantity")
        if not isinstance(self.exercise_equal,bool):
            raise ThemisError("exercise_equal must be boolean")
    def payoff(self, spot: float) -> float:
        s = positive(spot,"fixing spot")
        if self.kind==Payoff.FIXED:
            return self.cash
        if self.kind==Payoff.CALL:
            return max(s-self.strike,0)
        if self.kind==Payoff.PUT:
            return max(self.strike-s,0)
        if self.kind==Payoff.FORWARD:
            return s-self.strike
        call = self.kind in (Payoff.CASH_CALL,Payoff.ASSET_CALL)
        hit = (s>self.strike if call else s<self.strike) or (self.exercise_equal and s==self.strike)
        return (s if self.kind in (Payoff.ASSET_CALL,Payoff.ASSET_PUT) else self.cash) if hit else 0.0
