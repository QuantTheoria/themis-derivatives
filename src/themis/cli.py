"""CLI for one JSON request, from a file or stdin."""
import argparse
import json
import sys
from pathlib import Path
from . import __version__
from .core import ThemisError
from .service import dispatch

def _unique(pairs):
    result={}
    for k,v in pairs:
        if k in result:
            raise ThemisError(f"duplicate JSON key: {k}")
        result[k]=v
    return result

def _invalid(token):
    raise ThemisError(f"invalid JSON constant: {token}")

def main(argv=None) -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version",action="version",version=__version__)
    parser.add_argument("request",help="JSON filename or - for stdin")
    args=parser.parse_args(argv)
    try:
        raw=sys.stdin.read() if args.request=="-" else Path(args.request).read_text(encoding="utf-8-sig")
        result=dispatch(json.loads(raw,object_pairs_hook=_unique,parse_constant=_invalid))
        print(json.dumps(result,allow_nan=False))
        return 0
    except (ValueError,TypeError,OverflowError,OSError) as exc:
        print(json.dumps({"error":type(exc).__name__,"message":str(exc)}),file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
