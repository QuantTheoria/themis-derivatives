import json
import subprocess
import sys
import pytest
from themis import ThemisError
from themis.service import dispatch

REQ={'schema_version':'1','operation':'black_scholes','request':dict(kind='call',spot=100,strike=100,years=1,rate=.03,carry=.03,volatility=.2)}

def test_dispatch():
    assert dispatch(REQ)['result']['pv']==pytest.approx(9.413403383853016)
    with pytest.raises(ThemisError): dispatch({**REQ,'operation':'pde'})
    with pytest.raises(ThemisError): dispatch({**REQ,'schema_version':'2'})
    with pytest.raises(ThemisError): dispatch({**REQ,'request':{**REQ['request'],'oops':1}})

@pytest.mark.parametrize('payload,code',[(json.dumps(REQ),0),('{"x":1,"x":2}',2),('{"x":NaN}',2),('[]',2),('not json',2)])
def test_cli(payload,code):
    proc=subprocess.run([sys.executable,'-m','themis','-'],input=payload,text=True,capture_output=True)
    assert proc.returncode==code
    if code==0: assert json.loads(proc.stdout)['result']['pv']==pytest.approx(9.413403383853016)
    else: assert 'error' in json.loads(proc.stderr)
