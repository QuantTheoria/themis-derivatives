"""Versioned JSON-friendly interface. No legacy schema fallback."""
from dataclasses import asdict
from . import Market, European, price, black_scholes, black_scholes_greeks, implied_volatility, ThemisError, UnsupportedError

def _keys(obj: dict, required: set, optional: set | None = None) -> None:
    if not isinstance(obj,dict):
        raise ThemisError("expected object")
    missing=required-obj.keys(); extra=obj.keys()-required-(optional or set())
    if missing or extra:
        raise ThemisError(f"missing fields {sorted(missing)}; unknown fields {sorted(extra)}")

def dispatch(request: dict) -> dict:
    _keys(request,{"schema_version","operation","request"})
    if request["schema_version"]!="1":
        raise UnsupportedError("schema_version must be '1'")
    operation=request["operation"]; args=request["request"]
    common={"kind","spot","strike","years","rate"}
    if operation=="black_scholes":
        _keys(args,common|{"carry","volatility"}); result={"pv":black_scholes(**args)}
    elif operation=="greeks":
        _keys(args,common|{"dividend","volatility"}); result=asdict(black_scholes_greeks(**args))
    elif operation=="implied_volatility":
        _keys(args,common|{"carry","target"},{"upper","tolerance"}); result={"volatility":implied_volatility(**args)}
    elif operation=="price":
        _keys(args,{"valuation","market","product"},{"fixings"})
        _keys(args["market"],{"spot","rate","dividend","volatility"})
        _keys(args["product"],{"kind","fixing","payment"},{"strike","cash","quantity","exercise_equal"})
        if "fixings" in args and not isinstance(args["fixings"],dict):
            raise ThemisError("fixings must be an object")
        result={"pv":price(European(**args["product"]),Market.flat(**args["market"]),args["valuation"],fixings=args.get("fixings"))}
    else:
        raise UnsupportedError(f"unsupported operation: {operation}")
    return {"schema_version":"1","operation":operation,"result":result}
