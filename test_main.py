from fastapi.testclient import TestClient

from main import CUSTOMERS, app

client = TestClient(app)


def test_health() -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok", "version": "1.0.0"}


def test_list_customers() -> None:
    res = client.get("/customers")
    assert res.status_code == 200
    data = res.json()
    assert len(data) == len(CUSTOMERS)
    assert data[0]["name"] == CUSTOMERS[0].name


def test_get_customer() -> None:
    res = client.get("/customers/1")
    assert res.status_code == 200
    assert res.json()["email"] == CUSTOMERS[0].email


def test_get_customer_not_found() -> None:
    res = client.get("/customers/999")
    assert res.status_code == 404
