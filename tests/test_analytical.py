import math
import pytest
from themis import *

@pytest.mark.parametrize('kind,expected',[('call',9.413403383853016),('put',6.457956738703828)])
def test_reference_formula(kind,expected):
    assert black_scholes(kind,100,100,1,.03,.03,.2)==pytest.approx(expected,abs=1e-11)

@pytest.mark.parametrize('s,k,t,r,q,v',[(100,110,1,.03,.01,.2),(80,100,.25,-.02,.03,.6),(125,95,3,.01,-.01,.35)])
def test_parity_and_iv(s,k,t,r,q,v):
    c=black_scholes('call',s,k,t,r,r-q,v); p=black_scholes('put',s,k,t,r,r-q,v)
    assert c-p==pytest.approx(s*math.exp(-q*t)-k*math.exp(-r*t),abs=1e-11)
    assert implied_volatility('call',s,k,t,r,r-q,c)==pytest.approx(v,abs=1e-9)

@pytest.mark.parametrize('kind',['call','put'])
def test_greeks_against_bumps(kind):
    s,k,t,r,q,v=103,100,1.4,.035,.012,.25
    def f(s=s,t=t,r=r,v=v): return black_scholes(kind,s,k,t,r,r-q,v)
    g=black_scholes_greeks(kind,s,k,t,r,q,v); h=.01; e=1e-5
    assert g.delta==pytest.approx((f(s=s+h)-f(s=s-h))/(2*h),rel=1e-6)
    assert g.gamma==pytest.approx((f(s=s+h)-2*f()+f(s=s-h))/h**2,rel=1e-5)
    assert g.vega==pytest.approx((f(v=v+e)-f(v=v-e))/(2*e),rel=1e-6)
    assert g.rho==pytest.approx((f(r=r+e)-f(r=r-e))/(2*e),rel=1e-6)
    assert g.theta==pytest.approx((f(t=t-e)-f(t=t+e))/(2*e),rel=1e-6)

@pytest.mark.parametrize('kind,s,k,t,r,b,v',[('bad',100,100,1,0,0,.2),('call',0,100,1,0,0,.2),('call',100,0,1,0,0,.2),('call',100,100,-1,0,0,.2),('call',100,100,1,float('nan'),0,.2),('call',100,100,1,0,0,-.2),('call',True,100,1,0,0,.2)])
def test_reject_bad(kind,s,k,t,r,b,v):
    with pytest.raises(ThemisError): black_scholes(kind,s,k,t,r,b,v)

def test_degenerate():
    assert black_scholes('call',110,100,0,.03,.02,.2)==10
    assert black_scholes('put',90,100,1,0,0,0)==10
    assert implied_volatility('put',90,100,1,0,0,10)==0
    with pytest.raises(ThemisError): implied_volatility('call',100,100,1,0,0,101)
    with pytest.raises(ThemisError): black_scholes_greeks('call',100,100,0,0,0,.2)
