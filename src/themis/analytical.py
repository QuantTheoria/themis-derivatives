"""Generalized Black-Scholes and dated European valuation."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from math import erfc, exp, log, sqrt, pi
from typing import Mapping
from .core import finite, positive, checked, day, year_fraction, ThemisError, MissingFixingError
from .market import Market
from .products import European, Payoff

def _cdf(x: float) -> float:
    return 0.5*erfc(-x/sqrt(2))

def _sign(kind: str) -> int:
    if kind not in ("call","put"):
        raise ThemisError("kind must be call or put")
    return 1 if kind=="call" else -1

def _params(spot: float,strike: float,years: float,rate: float,carry: float,volatility: float) -> None:
    positive(spot,"spot"); positive(strike,"strike")
    positive(years,"years",zero=True); positive(volatility,"volatility",zero=True)
    finite(rate,"rate"); finite(carry,"carry")

def _d12(forward: float,strike: float,w: float) -> tuple[float,float]:
    d1=(log(forward)-log(strike))/w+w/2
    return d1,d1-w

def _forward_option(sign: int, f: float, k: float, w: float, df: float) -> float:
    if w==0:
        return checked(df*max(sign*(f-k),0))
    d1,d2=_d12(f,k,w)
    return checked(max(0.0,df*sign*(f*_cdf(sign*d1)-k*_cdf(sign*d2))))

def black_scholes(kind: str, spot: float, strike: float, years: float, rate: float, carry: float, volatility: float) -> float:
    """Unit PV. Carry b=r-q. Time and vol may be zero for deterministic payoff."""
    z=_sign(kind); _params(spot,strike,years,rate,carry,volatility)
    return _forward_option(z,spot*exp(carry*years),strike,volatility*sqrt(years),exp(-rate*years))

@dataclass(frozen=True)
class Greeks:
    delta: float
    gamma: float
    vega: float
    rho: float
    theta: float

def black_scholes_greeks(kind: str, spot: float, strike: float, years: float, rate: float, dividend: float, volatility: float) -> Greeks:
    """Gamma per spot squared; vega/rho per unit; theta per year of elapsed time.
    Rho holds dividend yield fixed. Divide vega/rho by 100 for one percentage point.
    """
    z=_sign(kind); finite(dividend,"dividend")
    _params(spot,strike,years,rate,rate-dividend,volatility)
    if years==0 or volatility==0:
        raise ThemisError("Greeks require positive time and volatility")
    w=volatility*sqrt(years); d1,d2=_d12(spot*exp((rate-dividend)*years),strike,w)
    e=exp(-dividend*years); df=exp(-rate*years); n=exp(-d1*d1/2)/sqrt(2*pi)
    delta=z*e*_cdf(z*d1)
    gamma=e*n/(spot*w)
    vega=spot*e*n*sqrt(years)
    rho=z*strike*years*df*_cdf(z*d2)
    theta=-spot*e*n*volatility/(2*sqrt(years))+z*dividend*spot*e*_cdf(z*d1)-z*rate*strike*df*_cdf(z*d2)
    return Greeks(*(checked(x) for x in (delta,gamma,vega,rho,theta)))

def implied_volatility(kind: str, spot: float, strike: float, years: float, rate: float, carry: float, target: float, *, upper: float=8.0, tolerance: float=1e-12) -> float:
    """Bracketed inversion; deterministic lower endpoint allowed, upper bound strict."""
    _params(spot,strike,years,rate,carry,0); positive(years,"years")
    target=positive(target,"target",zero=True); upper=positive(upper,"upper"); tolerance=positive(tolerance,"tolerance")
    def value(v: float) -> float:
        return black_scholes(kind,spot,strike,years,rate,carry,v)
    lo,hi=0.0,upper; floor,ceiling=value(lo),value(hi)
    if not floor<=target<ceiling:
        raise ThemisError("target outside implied-volatility bracket")
    if target==floor:
        return 0.0
    for _ in range(256):
        mid=(lo+hi)/2
        if hi-lo<=tolerance or mid in (lo,hi):
            return mid
        if value(mid)<target: lo=mid
        else: hi=mid
    raise ThemisError("implied volatility did not converge")

def price(product: European, market: Market, valuation: date | str, *, fixings: Mapping[date | str,float] | None=None) -> float:
    """Currency PV, payment-date discounting, known fixings at or before valuation.
    Payment on valuation date is included; earlier payments are excluded.
    """
    v=day(valuation); fs={}
    for key,val in (fixings or {}).items():
        d=day(key)
        if d>v or d in fs:
            raise ThemisError("future or duplicate fixing")
        fs[d]=positive(val,"fixing spot")
    if product.payment<v:
        return 0.0
    tp=year_fraction(v,product.payment); df=positive(market.risk_free.discount(tp),"payment discount")
    if product.kind==Payoff.FIXED:
        return checked(product.quantity*df*product.cash)
    if product.fixing<=v:
        if product.fixing not in fs:
            raise MissingFixingError(f"missing fixing: {product.fixing}")
        return checked(product.quantity*df*product.payoff(fs[product.fixing]))
    tf=year_fraction(v,product.fixing); f=market.forward(tf); w=market.volatility*sqrt(tf)
    if product.kind==Payoff.FORWARD or w==0:
        return checked(product.quantity*df*product.payoff(f))
    if product.kind in (Payoff.CALL,Payoff.PUT):
        return checked(product.quantity*_forward_option(_sign(product.kind),f,product.strike,w,df))
    d1,d2=_d12(f,product.strike,w)
    z=1 if product.kind in (Payoff.CASH_CALL,Payoff.ASSET_CALL) else -1
    asset=product.kind in (Payoff.ASSET_CALL,Payoff.ASSET_PUT)
    return checked(product.quantity*df*(f if asset else product.cash)*_cdf(z*(d1 if asset else d2)))
