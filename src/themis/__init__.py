"""Themis public Python API."""
from importlib.metadata import version, PackageNotFoundError
from .core import ThemisError, MissingFixingError, UnsupportedError, TradingCalendar, year_fraction, add_months, linear_interpolate
from .market import Market, FlatCurve, ZeroCurve
from .products import European, Payoff
from .analytical import Greeks, black_scholes, black_scholes_greeks, implied_volatility, price
try:
    __version__ = version("themis-derivatives")
except PackageNotFoundError:
    __version__ = "0.1.0"
__all__ = ["ThemisError","MissingFixingError","UnsupportedError","TradingCalendar","year_fraction","add_months","linear_interpolate","Market","FlatCurve","ZeroCurve","European","Payoff","Greeks","black_scholes","black_scholes_greeks","implied_volatility","price"]
