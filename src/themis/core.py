"""Validation, dates, and numerical utilities with explicit conventions."""
from __future__ import annotations
from bisect import bisect_right
from calendar import monthrange
from dataclasses import dataclass
from datetime import date, timedelta
from math import isfinite
from numbers import Real
from typing import Sequence

class ThemisError(ValueError):
    """Base domain error."""

class MissingFixingError(ThemisError):
    """A required observed fixing was not provided."""

class UnsupportedError(ThemisError):
    """Requested product or convention is outside the supported scope."""

def finite(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, Real) or not isfinite(value):
        raise ThemisError(f"{name} must be a finite real number")
    return float(value)

def positive(value: float, name: str, *, zero: bool = False) -> float:
    x = finite(value, name)
    if x < 0 or (x == 0 and not zero):
        raise ThemisError(f"{name} must be {'nonnegative' if zero else 'positive'}")
    return x

def checked(value: float) -> float:
    if not isfinite(value):
        raise ThemisError("non-finite numerical result")
    return value

def day(value: date | str) -> date:
    if type(value) is date:
        return value
    if isinstance(value, str):
        try:
            result = date.fromisoformat(value)
            if result.isoformat() == value:
                return result
        except ValueError:
            pass
    raise ThemisError("date must be YYYY-MM-DD or datetime.date")

def year_fraction(start: date | str, end: date | str, convention: str = "ACT/365F") -> float:
    a, b = day(start), day(end)
    if b < a:
        raise ThemisError("end precedes start")
    if convention == "ACT/365F":
        return (b-a).days/365
    if convention == "ACT/360":
        return (b-a).days/360
    if convention == "ACT/ACT ISDA":
        result = 0.0
        while a.year < b.year:
            boundary = date(a.year+1, 1, 1)
            result += (boundary-a).days/(date(a.year+1,1,1)-date(a.year,1,1)).days
            a = boundary
        return result+(b-a).days/(366 if monthrange(a.year,2)[1]==29 else 365)
    raise UnsupportedError(f"unsupported day count: {convention}")

def add_months(value: date | str, months: int) -> date:
    d = day(value)
    if isinstance(months, bool) or not isinstance(months, int):
        raise ThemisError("months must be an integer")
    y, m = divmod(d.year*12+d.month-1+months,12)
    return date(y,m+1,min(d.day,monthrange(y,m+1)[1]))

@dataclass(frozen=True)
class TradingCalendar:
    """Monday-Friday calendar with explicit additional closed dates."""
    holidays: frozenset[date] = frozenset()

    def __post_init__(self) -> None:
        object.__setattr__(self, "holidays", frozenset(day(d) for d in self.holidays))

    def is_business_day(self, value: date | str) -> bool:
        d = day(value)
        return d.weekday() < 5 and d not in self.holidays

    def following(self, value: date | str) -> date:
        d = day(value)
        while not self.is_business_day(d):
            d += timedelta(days=1)
        return d

    def advance(self, value: date | str, count: int) -> date:
        if isinstance(count,bool) or not isinstance(count,int):
            raise ThemisError("count must be an integer")
        d = day(value)
        step = 1 if count >= 0 else -1
        while count:
            d += timedelta(days=step)
            if self.is_business_day(d):
                count -= step
        return d

    def business_days(self, start: date | str, end: date | str) -> tuple[date,...]:
        """Half-open interval [start,end)."""
        a,b = day(start),day(end)
        if b < a:
            raise ThemisError("end precedes start")
        return tuple(d for i in range((b-a).days) if self.is_business_day(d := a+timedelta(days=i)))

def linear_interpolate(xs: Sequence[float], ys: Sequence[float], x: float) -> float:
    """Strict interpolation; no implicit extrapolation."""
    a = tuple(finite(v,"x node") for v in xs)
    b = tuple(finite(v,"y node") for v in ys)
    x = finite(x,"query")
    if not a or len(a)!=len(b) or any(j<=i for i,j in zip(a,a[1:])):
        raise ThemisError("nodes must be nonempty, aligned and strictly increasing")
    if not a[0]<=x<=a[-1]:
        raise ThemisError("extrapolation disabled")
    if x == a[-1]:
        return b[-1]
    i = bisect_right(a,x)-1
    return checked(b[i]+(b[i+1]-b[i])*(x-a[i])/(a[i+1]-a[i]))
