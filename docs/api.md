# API

Public exports from `themis`:

- `black_scholes(kind, spot, strike, years, rate, carry, volatility) -> float`
- `black_scholes_greeks(kind, spot, strike, years, rate, dividend, volatility) -> Greeks`
- `implied_volatility(kind, spot, strike, years, rate, carry, target, *, upper=8, tolerance=1e-12) -> float`
- `Market.flat(spot, rate, dividend, volatility)` or `Market(spot, risk_free, dividend, volatility)` with `FlatCurve(rate)` or `ZeroCurve(times, rates)`.
- `European(kind, fixing, payment, strike=0, cash=1, quantity=1, exercise_equal=False)`; kind in call, put, forward, cash_call, cash_put, asset_call, asset_put, fixed. Non-fixed strike positive. Dates ISO strings or date objects.
- `price(product, market, valuation, *, fixings=None) -> float`.
- `TradingCalendar`, `year_fraction`, `add_months`, `linear_interpolate`.
- `ThemisError`, `MissingFixingError`, `UnsupportedError`. Invalid numerical extremes can also raise OverflowError.

JSON envelope: `{"schema_version":"1","operation":"black_scholes","request":{...}}`. The request keys correspond to scalar API arguments. Operations: black_scholes, greeks, implied_volatility, price. The last accepts valuation, flat market object (spot,rate,dividend,volatility), product object (kind,fixing,payment plus optional strike,cash,quantity,exercise_equal), optional fixings object mapping ISO dates to prices. Success envelope has schema_version, operation, result; price and black_scholes return result.pv, IV returns result.volatility, greeks returns five fields. CLI errors go to stderr as JSON with exit status 2; invalid CLI invocation uses argparse errors. Unsupported operations and unknown fields fail explicitly. JSON does not implement old DTOs or non-flat curves.
