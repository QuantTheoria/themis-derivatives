from themis import Market, European, price, black_scholes, black_scholes_greeks, implied_volatility

market = Market.flat(spot=100, rate=0.03, dividend=0.01, volatility=0.2)
option = European('call', '2026-01-01', '2026-02-01', strike=100, quantity=10)
print('Dated PV:', price(option, market, '2025-01-01'))
pv = black_scholes('call', 100, 100, 1, .03, .02, .2)
print('Unit PV:', pv)
print('Greeks:', black_scholes_greeks('call', 100, 100, 1, .03, .01, .2))
print('Implied volatility:', implied_volatility('call', 100, 100, 1, .03, .02, pv))
