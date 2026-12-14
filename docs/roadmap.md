# Development roadmap

| Release | Scope | Verification gate |
| --- | --- | --- |
| 0.1 | Analytical foundation and packaging | Analytic invariants, finite-difference Greeks, synthetic scalar C++ parity, wheel installation, CI |
| 0.2 | GBM Monte Carlo and random streams | Confidence intervals, deterministic seeds, antithetic standard error |
| 0.3 | Finite difference | Boundary tests, convergence, analytic/MC cross-check |
| 0.4 | Structured products | Discrete event replay, snapshots, fixing and settlement, MC/PDE agreement |
| 0.5 | Wing / Dupire | Surface fit residuals, sampled arbitrage tests, local-vol numerical convergence |
| 0.6 | Portfolio risk | Scenario P&L, VaR/ES conventions, holding-period cash-flow replay |
| 0.7 | Service and performance | Versioned APIs, benchmark and reliability tests |

Later releases are plans, not present features. A full legacy parity claim requires separate verification. Each new numerical model must document the financial convention and unsupported cases.
