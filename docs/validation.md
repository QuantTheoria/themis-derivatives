# 0.1.0 verification

Observed on Linux, CPython 3.13.5, pytest 9.0.2, setuptools 82.0.1:

- 37/37 pytest cases passed.
- Original C++ alpha.3 vanilla CLI compiled from the supplied source outside this repository. Optional `scripts/compare_cpp.py` tested 72 synthetic scalar generalized Black-Scholes inputs, including negative rates/carry and varying moneyness. 72/72 passed, maximum absolute error 3.197442310920451e-14; threshold 1e-10 + 1e-12 * abs(C++ price).
- Wheel built using local setuptools and pip, installed into a clean virtual environment with no dependency resolution; CLI version, scalar price and quickstart executed successfully. Source distribution built locally.
- Standard call benchmark S=K=100,T=1,r=b=0.03,sigma=0.2 gives about 9.413403383853016. Delayed-payment dated example gives 88.04858323832352 for ten units.

The original engine was used only for the scalar benchmark, not required at runtime. Tests also use independent parity, Greek bumps, digital decomposition, date/curve/fixing and error-handling checks. No parity claim is made for the original full contracts, JSON schema, curve conventions or risk API. Windows/macOS, GitHub hosted CI and Twine checks have not been run in this environment. No public repository or PyPI release has been created. Publication rights and name availability remain owner checks.
