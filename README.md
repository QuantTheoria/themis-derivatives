# Themis Derivatives

**A Python-native, extensible derivatives pricing and risk analytics engine.**

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache--2.0-blue)
![Status](https://img.shields.io/badge/status-alpha-orange)

[Documentation](docs/api.md) · [Mathematical conventions](docs/models.md) · [Roadmap](docs/roadmap.md) · [Contributing](CONTRIBUTING.md) · [中文说明](README.zh-CN.md)

## Overview

Themis is an open-source-oriented quantitative finance project designed to provide a transparent, testable and extensible foundation for derivatives valuation and risk analytics in Python. Its long-term goal is to support analytical pricing, Monte Carlo simulation, finite-difference methods, structured products, volatility modeling and portfolio risk within a consistent financial framework.

Version 0.1.0 establishes the analytical pricing foundation for single-underlying European terminal cash flows. It is an independent Python implementation with no third-party runtime dependencies and does not require a legacy pricing engine.

### Design principles

- **Financial correctness:** explicit payoff definitions, discounting, fixing dates and numerical conventions.
- **Modularity:** separate product definitions, market data, pricing algorithms and application interfaces.
- **Reproducibility:** deterministic analytical benchmarks, synthetic examples and automated regression tests.
- **Transparency:** documented model assumptions, limitations and error handling.
- **Extensibility:** a foundation for additional numerical engines and financial instruments.

## Current capabilities

| Component | Available in v0.1.0 |
| --- | --- |
| Analytical pricing | Generalized Black–Scholes European calls and puts |
| Products | Cash-or-nothing and asset-or-nothing digitals, forwards, fixed terminal cash flows |
| Sensitivities | Vanilla Delta, Gamma, Vega, Theta and Rho |
| Implied volatility | Bisection-based inversion with explicit price bounds |
| Market data | Spot, deterministic discount and dividend curves, constant volatility |
| Curves | Flat curves and linearly interpolated zero rates (Python API) |
| Contract lifecycle | Separate fixing and payment dates, observed fixings, signed quantities |
| Date utilities | Business-day calendars, ACT/365F, ACT/360 and ACT/ACT ISDA |
| Interfaces | Python API, versioned JSON requests and command-line interface |

## Installation

Requires Python 3.10 or later and Git for cloning the repository. No external numerical libraries are required at runtime for this release.

```bash
git clone https://github.com/zhutong2018-dev/themis-derivatives.git
cd themis-derivatives
python -m pip install .
```

For development on Windows (PowerShell):

```powershell
py -3.10 -m venv .venv
Set-ExecutionPolicy -Scope Process Bypass -Force
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

On Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Quick start

### Analytical option pricing

```python
from themis import black_scholes, black_scholes_greeks

pv = black_scholes(
    kind="call", spot=100, strike=100, years=1.0,
    rate=0.03, carry=0.03, volatility=0.20,
)
print(pv)  # approximately 9.413403383853

greeks = black_scholes_greeks(
    kind="call", spot=100, strike=100, years=1.0,
    rate=0.03, dividend=0.0, volatility=0.20,
)
print(greeks)
```

Rates and volatility are expressed as decimals. The scalar pricing function accepts cost of carry, while the Greeks function accepts dividend yield. For continuous dividend yield, carry equals the risk-free rate minus the dividend yield.

### Date-aware contract valuation

```python
from themis import Market, European, price

market = Market.flat(spot=100, rate=0.03, dividend=0.01, volatility=0.20)
contract = European(
    kind="call", fixing="2026-01-01", payment="2026-02-01",
    strike=100, quantity=10,
)
print(price(contract, market, "2025-01-01"))  # approximately 88.0485832383
```

The payoff is determined on the fixing date and discounted to the valuation date using the payment date. Historical fixings must be supplied explicitly when required.

### Command-line interface

From the repository root after installation:

```bash
python examples/quickstart.py
python -m themis examples/vanilla.json
python -m themis examples/dated.json
```

The installed `themis` command also accepts JSON files or `-` for standard input. See the [API reference](docs/api.md) for request schemas and error handling.

## Architecture

```text
Python API / JSON / CLI
          |
    Valuation service
          |
 Analytical pricing engine
       /      \
  Products    Market data
       \      /
    Core utilities
```

```text
src/themis/
  core.py          # Dates, calendars, mathematics and validation
  market.py        # Market environment and deterministic curves
  products.py      # Financial contracts and terminal payoffs
  analytical.py    # Black–Scholes, Greeks and implied volatility
  service.py       # JSON request handling
  cli.py           # Command-line interface
examples/          # Runnable synthetic examples
tests/             # Automated regression tests
docs/              # API, models, validation and release guidance
scripts/           # Verification and benchmark tools
```

## Mathematical conventions

The generalized Black–Scholes model uses the forward price `F = S exp(bT)` and discount factor `D = exp(-rT)`, where `b = r - q` for a continuously dividend-paying underlying. Dated pricing uses ACT/365F, deterministic curves and constant annualized volatility.

Greeks are defined in standard derivative units: Vega and Rho are per unit decimal change, and Theta is an annual instantaneous elapsed-time derivative. Multiply Vega and Rho by 0.01 for a one-percentage-point sensitivity, or divide Theta by 365 for an instantaneous daily approximation. See [model conventions](docs/models.md) for the full definitions and boundary cases.

## Testing and numerical validation

```bash
python -m pytest -q
python -m build
python -m twine check dist/*
```

The initial release was verified locally on Linux:

| Validation | Result |
| --- | --- |
| Python automated tests | 37/37 passed |
| Synthetic scalar Black–Scholes comparisons against a separately compiled C++ reference | 72/72 passed |
| Maximum absolute price difference in those comparisons | 3.20e-14 |
| Wheel build and clean-environment installation | Passed |

Tests cover put-call parity, finite-difference checks of Greeks, implied volatility, digital payoff decomposition, dates, curves, fixings and input validation. The C++ comparison is limited to scalar vanilla prices; it does not establish full legacy-engine equivalence.

GitHub Actions is configured for Linux, Windows and macOS with Python 3.10–3.13. Consult the repository's Actions tab for current hosted CI results. See [validation notes](docs/validation.md) for the original local verification scope.

## Development roadmap

The following milestones describe planned development, not currently available functionality.

| Milestone | Planned scope |
| --- | --- |
| v0.1 | Analytical pricing and engineering foundation (implemented) |
| v0.2 | Monte Carlo, stochastic processes and variance reduction |
| v0.3 | Finite-difference PDE pricing and convergence analysis |
| v0.4 | Barriers, snowballs, range accruals and event-driven payoffs |
| v0.5 | Wing volatility modeling, Dupire local volatility and calibration |
| v0.6 | Higher-order Greeks, scenario analysis, VaR and Expected Shortfall |
| v0.7 | Batch valuation, service interfaces and performance optimization |
| v1.0 | Stable APIs and comprehensive numerical validation |

## Contributing

Contributions, bug reports and mathematical reviews are welcome. Please open an issue to discuss substantial changes before implementation. Create a feature branch, include tests for new behavior, document financial conventions and submit a pull request. Keep changes focused and avoid including credentials, proprietary source code or confidential market data.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance and [SECURITY.md](SECURITY.md) for security reporting.

## Limitations and disclaimer

Themis v0.1.0 is an early research and development release, not a production-certified valuation or risk system. It does not yet support Monte Carlo, PDE, early exercise, path-dependent products, local volatility, portfolio VaR or multicurrency valuation. The JSON API supports flat markets only. No exchange-specific holiday database is bundled, and contract dates are not adjusted automatically.

All included examples use synthetic data. Users are responsible for independently validating models, inputs and results before relying on them in financial applications. This software is not investment advice.

## License

The repository includes the [Apache License 2.0](LICENSE) and [NOTICE](NOTICE). Public distribution is subject to the repository owner's confirmation of publication rights. The Python distribution does not include legacy engine source code, binaries or confidential contract data.
