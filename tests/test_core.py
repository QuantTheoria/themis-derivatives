from datetime import date
import pytest
from themis import *

def test_dates():
    assert year_fraction('2024-01-01','2025-01-01')==366/365
    assert year_fraction('2024-01-01','2025-01-01','ACT/ACT ISDA')==1
    assert year_fraction('2024-07-01','2025-07-01','ACT/ACT ISDA')==pytest.approx(184/366+181/365)
    assert add_months('2024-01-31',1)==date(2024,2,29)
    assert add_months('2024-01-31',-1)==date(2023,12,31)
    with pytest.raises(ThemisError): year_fraction('2025-01-01','2024-01-01')
    with pytest.raises(ThemisError): year_fraction('20250101','2025-01-02')

def test_calendar():
    c=TradingCalendar(frozenset({'2025-01-06'}))
    assert c.following('2025-01-04')==date(2025,1,7)
    assert c.advance('2025-01-03',1)==date(2025,1,7)
    assert c.advance('2025-01-07',-1)==date(2025,1,3)
    assert c.business_days('2025-01-03','2025-01-08')==(date(2025,1,3),date(2025,1,7))

def test_interpolation():
    assert linear_interpolate([0,1],[.01,.03],.5)==pytest.approx(.02)
    assert linear_interpolate([0,1],[.01,.03],1)==.03
    with pytest.raises(ThemisError): linear_interpolate([0,0],[1,2],0)
    with pytest.raises(ThemisError): linear_interpolate([0,1],[1,2],2)
