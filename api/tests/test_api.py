from fastapi.testclient import TestClient
from api.main import QuoteRequest,app,price_audit
client=TestClient(app)
def test_risky_profile_prices_batched_fix():
    result=price_audit(QuoteRequest(lines=12840,auth=False,public_data=True,secrets=True,dependencies=False))
    assert result.score==18 and result.grade=="D" and result.blockers==2
    assert result.fix_dollars>0 and result.fix_tokens==37500
def test_clean_profile_has_no_quote():
    result=price_audit(QuoteRequest(lines=2000,auth=True,public_data=False,secrets=False,dependencies=True))
    assert result.score==100 and result.fix_dollars==0 and result.findings==[]
def test_invalid_size_is_rejected():
    assert client.post("/quote",json={"lines":5,"auth":False,"public_data":True,"secrets":True,"dependencies":False}).status_code==422
def test_missing_control_is_rejected():
    assert client.post("/quote",json={"lines":500,"auth":False}).status_code==422
def test_fixture_and_health():
    assert client.get("/health").json()=={"status":"ok"}
    assert len(client.get("/demo").json()["findings"])==3
