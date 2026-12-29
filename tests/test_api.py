from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_divide_ok():
    r = client.post("/div", json={"num1": 10, "num2": 2})
    assert r.status_code == 200
    assert r.json()["ans"] == 5.0

def test_divide_invalid():
    r = client.post("/div", json={"num1": 10, "num2": 0})
    assert r.status_code == 422

def test_divide_zero_num1():
    r = client.post("/div", json={"num1": 0, "num2": 2})
    assert r.status_code == 400