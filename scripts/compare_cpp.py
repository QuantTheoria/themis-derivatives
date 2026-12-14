"""Optional synthetic parity check against a locally built original vanilla CLI.
No original data or source is required by the Python package.
"""
import argparse
import itertools
import json
import math
import subprocess
from pathlib import Path
from themis import black_scholes


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('cpp_cli', type=Path)
    p.add_argument('--output', type=Path)
    args = p.parse_args()
    cases = []
    for kind, s, t, (r,b), vol in itertools.product(
        ('call','put'), (80.,100.,125.), (.05,1.,3.), ((-.01,-.03),(.04,.02)), (.15,.4)
    ):
        k = 100.
        params = (kind,s,k,t,r,b,vol)
        cpp = float(subprocess.check_output([str(args.cpp_cli.resolve()),*map(str,params)],text=True))
        py = black_scholes(*params)
        error = abs(py-cpp)
        cases.append(dict(inputs=params, cpp=cpp, python=py, absolute_error=error,
                          passed=math.isfinite(cpp) and error<=1e-10+1e-12*abs(cpp)))
    report = dict(total=len(cases), passed=sum(x['passed'] for x in cases),
                  max_absolute_error=max(x['absolute_error'] for x in cases), cases=cases)
    if args.output:
        args.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k!='cases'}))
    return 0 if report['total']==report['passed'] else 1

if __name__=='__main__':
    raise SystemExit(main())
