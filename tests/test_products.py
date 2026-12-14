from datetime import date
from math import exp
import pytest
from themis import *

V='2025-01-01'; F='2026-01-01'; P='2026-02-01'
M=Market.flat(100,.03,.01,.2)

def test_delayed_payment():
    option=European('call',F,P,100,quantity=10)
    assert price(option,M,V)==pytest.approx(10*black_scholes('call',100,100,1,.03,.02,.2)*exp(-.03*31/365))

def test_digital_decomposition():
    for side,kind in [('call','call'),('put','put')]:
        a=price(European('asset_'+side,F,P,100),M,V)
        c=price(European('cash_'+side,F,P,100,cash=100),M,V)
        assert price(European(kind,F,P,100),M,V)==pytest.approx((a-c) if side=='call' else (c-a))
    assert sum(price(European('cash_'+x,F,P,100,cash=10),M,V) for x in ('call','put'))==pytest.approx(10*exp(-.03*396/365))

def test_forward_fixed_and_signed_quantity():
    assert price(European('forward',F,P,105,quantity=-2),M,V)==pytest.approx(-2*(100*exp(.02)-105)*exp(-.03*396/365))
    assert price(European('fixed',F,P,cash=12),M,V)==pytest.approx(12*exp(-.03*396/365))

@pytest.mark.parametrize('equal,expected',[(False,0),(True,5)])
def test_fixing_equality(equal,expected):
    p=European('cash_call',F,P,100,cash=5,exercise_equal=equal)
    assert price(p,M,P,fixings={F:100})==expected
    with pytest.raises(MissingFixingError): price(p,M,P)
    assert price(p,M,'2026-02-02')==0

def test_no_lookahead_and_duplicate_fixings():
    p=European('call',F,P,100)
    with pytest.raises(ThemisError): price(p,M,V,fixings={F:110})
    with pytest.raises(ThemisError): price(p,M,F,fixings={F:110,date(2026,1,1):110})

def test_zero_vol_digital():
    p=European('cash_put',F,P,100,cash=2,exercise_equal=True)
    assert price(p,Market.flat(100,0,0,0),V)==2

def test_curves():
    m=Market(100,ZeroCurve((0,1,2),(.01,.03,.04)),FlatCurve(.01),.2)
    assert m.forward(1)==pytest.approx(100*exp(.02))
    assert price(European('call',F,F,100),m,V)==pytest.approx(black_scholes('call',100,100,1,.03,.02,.2))
    assert m.risk_free.discount(1.5)==pytest.approx(exp(-.035*1.5))
    with pytest.raises(ThemisError): m.risk_free.discount(3)

@pytest.mark.parametrize('kw',[{'kind':'snowball'},{'payment':'2024-01-01'},{'strike':0},{'quantity':float('inf')},{'exercise_equal':1}])
def test_product_errors(kw):
    args=dict(kind='call',fixing=F,payment=P,strike=100); args.update(kw)
    with pytest.raises(ThemisError): European(**args)
