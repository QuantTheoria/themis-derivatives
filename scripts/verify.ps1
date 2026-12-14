$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
function Check { if ($LASTEXITCODE -ne 0) { throw "Command failed: $LASTEXITCODE" } }
py -3.10 -m venv .venv; Check
$python = Join-Path $PWD '.venv\Scripts\python.exe'
& $python -m pip install -e '.[dev]'; Check
& $python -m pytest -q; Check
& $python -m themis examples/vanilla.json; Check
& $python -m build; Check
& $python -m twine check dist/*; Check
Write-Host 'LOCAL_VERIFICATION_PASS'
