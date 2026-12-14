# Themis Derivatives

**A Python-native foundation for derivatives pricing and risk analytics.**

Themis 0.1.0 implements analytical valuation of single-underlying European terminal cash flows with explicit financial conventions. It is a research/development release, not a production valuation certification. All examples use synthetic data. The package is independent of any legacy engine and has no third-party runtime dependencies.

[中文说明](README.zh-CN.md) · [Model conventions](docs/models.md) · [API](docs/api.md) · [Roadmap](docs/roadmap.md) · [Release checklist](docs/release.md)

## Install from source

Python 3.10 or newer. In a checkout or extracted source archive:

```bash
python -m pip install .
```

For development use `python -m pip install -e ".[dev]"` and `python -m pytest -q`.

## Quick start

```python
from themis import Market, European, price, black_scholes, black_scholes_greeks

market = Market.flat(spot=100, rate=0.03, dividend=0.01, volatility=0.2)
option = European("call", fixing="2026-01-01", payment="2026-02-01", strike=100, quantity=10)
print(price(option, market, "2025-01-01"))
print(black_scholes("call", 100, 100, 1, 0.03, 0.03, 0.2))  # 9.413403383853...
print(black_scholes_greeks("call", 100, 100, 1, 0.03, 0.01, 0.2))
```

CLI: `python -m themis examples/vanilla.json` (or `themis examples/vanilla.json` after installation). Use `-` to read JSON from stdin. See `examples/dated.json` for separate fixing and payment dates.

## Supported in 0.1.0

- Generalized Black–Scholes calls and puts, implied volatility and five first/second-order vanilla Greeks.
- European cash- and asset-or-nothing digitals, forwards, fixed terminal cash flows, signed quantity.
- Separate fixing and payment dates; explicit observed fixings, without substituting current spot.
- Flat and linearly interpolated deterministic zero curves (Python API); flat volatility.
- ACT/365F pricing; date utilities also support ACT/360 and ACT/ACT ISDA; explicit weekend/holiday calendar.
- Strict versioned JSON request handling, CLI and exceptions.

Not yet supported: Monte Carlo, PDE, early exercise, snowballs, barriers, range accruals, local volatility, VaR, multicurrency and legacy request compatibility. The JSON API only accepts flat markets. No real exchange holiday database is bundled. Dated valuation uses ACT/365F and does not adjust dates automatically.

## Verification and contribution

Run `python -m pytest -q`; `python examples/quickstart.py` provides a runnable demonstration. GitHub Actions defines a Windows/Linux/macOS and Python 3.10–3.13 matrix and package checks. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). The optional `scripts/compare_cpp.py` checks synthetic scalar inputs against a separately built local CLI.

## License

Apache-2.0 is the proposed license for this independently implemented Python distribution; the repository owner must confirm publication rights before public distribution. No legacy source, binaries or private contract/market data are included. This project makes no warranty of fitness for trading or production risk limits.

[Validation](docs/validation.md)
