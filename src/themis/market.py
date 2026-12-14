"""Immutable market snapshots; deterministic continuously compounded curves."""
from __future__ import annotations
from dataclasses import dataclass
from math import exp
from typing import Protocol
from .core import finite, positive, checked, linear_interpolate, ThemisError

class DiscountCurve(Protocol):
    def discount(self, years: float) -> float: ...

@dataclass(frozen=True)
class FlatCurve:
    rate: float
    def __post_init__(self) -> None:
        finite(self.rate,"rate")
    def discount(self, years: float) -> float:
        return checked(exp(-self.rate*positive(years,"years",zero=True)))

@dataclass(frozen=True)
class ZeroCurve:
    """Linearly interpolated zero rates, first node at zero; strict horizon."""
    times: tuple[float,...]
    rates: tuple[float,...]
    def __post_init__(self) -> None:
        object.__setattr__(self,"times",tuple(self.times))
        object.__setattr__(self,"rates",tuple(self.rates))
        if not self.times or self.times[0]!=0:
            raise ThemisError("curve must start at time zero")
        linear_interpolate(self.times,self.rates,0)
    def discount(self, years: float) -> float:
        t = positive(years,"years",zero=True)
        return checked(exp(-linear_interpolate(self.times,self.rates,t)*t))

@dataclass(frozen=True)
class Market:
    spot: float
    risk_free: DiscountCurve
    dividend: DiscountCurve
    volatility: float
    def __post_init__(self) -> None:
        positive(self.spot,"spot")
        positive(self.volatility,"volatility",zero=True)
    @classmethod
    def flat(cls, spot: float, rate: float, dividend: float, volatility: float) -> Market:
        return cls(spot,FlatCurve(rate),FlatCurve(dividend),volatility)
    def forward(self, years: float) -> float:
        return checked(self.spot*positive(self.dividend.discount(years),"dividend discount")/positive(self.risk_free.discount(years),"risk-free discount"))
