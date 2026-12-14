# Financial and numerical conventions

## Generalized Black–Scholes

Let S be spot, K strike, T year fraction, r continuously compounded risk-free rate, b cost of carry (r-q for continuous dividend yield q), and sigma annualized volatility. Define F=S exp(bT), D=exp(-rT), w=sigma sqrt(T), d1=ln(F/K)/w+w/2, d2=d1-w. For z=+1 (call) or -1 (put), price=D z [F N(z d1)-K N(z d2)]. Put-call parity: C-P=D(F-K). Zero T or zero sigma uses the deterministic discounted payoff. IV uses bisection on [0,upper], with a strict upper price boundary; a lower-bound target returns zero. Deep-tail IV may be numerically unidentifiable. No claim of arbitrary-precision extreme-tail inversion.

## Dated valuation

For valuation v, future fixing f and payment p, use ACT/365F, a deterministic discount curve D_r and dividend discount curve D_q. F=S D_q(T_f)/D_r(T_f). The PV is quantity times D_r(T_p) times the risk-neutral expected fixing payoff. Cash digital uses cash*N(z*d2); asset digital uses F*N(z*d1). Forward uses F-K. Fixed cash is independent of spot. Volatility is constant annualized; curves are deterministic. Interpolated zero rates use linear interpolation and reject extrapolation. Discount curves must return positive finite values on requested dates.

A fixing on or before the valuation date must be supplied; future/duplicate fixings are rejected. Payment before valuation is excluded and payment on valuation is included. Deterministic digital equality is specified by exercise_equal, with exact float comparison, not legacy 10-decimal rounding. No implicit currency conversion, notional normalization, or annualized coupon schedule: quantity is a signed payoff multiplier, strike is in absolute underlying units.

## Greeks

Scalar European vanilla only, positive T and sigma. Delta = dV/dS; gamma = d²V/dS² (not divided by 100); vega = dV/dsigma (per unit decimal vol); rho = dV/dr holding q fixed (per unit decimal rate); theta = -dV/dT (annual elapsed-time derivative). For per-percentage-point vega/rho multiply by 0.01, for per-calendar-day instantaneous theta divide by 365. Theta is not a finite one-day P&L. No dated, digital, or higher-order Greeks in 0.1.

## Calendar

Business days are Monday through Friday except explicitly supplied closed dates. No venue-specific holiday data. `business_days(a,b)` uses [a,b), `advance` excludes the starting date when count is nonzero. ACT/ACT ISDA splits calendar years, unlike contract-specific legacy clocks. Pricing itself always uses ACT/365F in this release.
