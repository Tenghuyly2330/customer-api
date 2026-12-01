import asyncio

from httpx import ASGITransport, AsyncClient

from main import CUSTOMERS, app


async def _get(path: str):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        return await client.get(path)


def test_health() -> None:
    res = asyncio.run(_get("/health"))
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_list_customers() -> None:
    res = asyncio.run(_get("/customers"))
    assert res.status_code == 200
    data = res.json()
    assert len(data) == len(CUSTOMERS)
    assert data[0]["name"] == "Ada Lovelace"


def test_get_customer() -> None:
    res = asyncio.run(_get("/customers/1"))
    assert res.status_code == 200
    assert res.json()["email"] == "ada@example.com"


def test_get_customer_not_found() -> None:
    res = asyncio.run(_get("/customers/999"))
    assert res.status_code == 404
