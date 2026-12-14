#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")/.."
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/python -m pytest -q
.venv/bin/python -m themis examples/vanilla.json
.venv/bin/python -m build
.venv/bin/python -m twine check dist/*
echo LOCAL_VERIFICATION_PASS
