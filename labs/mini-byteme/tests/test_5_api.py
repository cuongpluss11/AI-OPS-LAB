import pytest
from fastapi.testclient import TestClient

from byteme.api import create_app

DINE_IN = {"order_type": "DINE_IN", "table_number": "B05", "items": [{"food_id": 1, "quantity": 2}]}


@pytest.fixture
def client():
    client = TestClient(create_app())
    client.post("/foods", json={"name": "Phở bò", "price": 50_000, "stock": 10})
    return client


def test_create_returns_201_and_location(client):
    response = client.post("/orders", json=DINE_IN)
    assert response.status_code == 201
    assert response.json()["total"] == 100_000
    assert client.get(response.headers["Location"]).json() == response.json()


def test_client_cannot_choose_the_price(client):
    items = [{"food_id": 1, "quantity": 2, "unit_price": 1}]
    assert client.post("/orders", json=DINE_IN | {"items": items}).json()["total"] == 100_000


@pytest.mark.parametrize(
    ("change", "status", "code"),
    [
        ({"items": [{"food_id": 999, "quantity": 1}]}, 404, "FOOD_NOT_FOUND"),
        ({"items": [{"food_id": 1, "quantity": 11}]}, 409, "OUT_OF_STOCK"),
        ({"table_number": None}, 422, "TABLE_REQUIRED"),
    ],
)
def test_business_errors_have_status_and_code(client, change, status, code):
    response = client.post("/orders", json=DINE_IN | change)
    assert (response.status_code, response.json()["code"]) == (status, code)


@pytest.mark.parametrize("items", [[], [{"food_id": 1, "quantity": 0}], None])
def test_invalid_body_is_422(client, items):
    assert client.post("/orders", json=DINE_IN | {"items": items}).status_code == 422


def test_duplicate_lines_are_merged(client):
    items = [{"food_id": 1, "quantity": 1}, {"food_id": 1, "quantity": 2}]
    order = client.post("/orders", json=DINE_IN | {"items": items}).json()
    assert [item["quantity"] for item in order["items"]] == [3]


def test_order_life_cycle(client):
    client.post("/orders", json=DINE_IN)
    for status in ["CONFIRMED", "PROCESSING", "COMPLETED"]:
        response = client.put("/orders/1/status", json={"status": status})
        assert response.json()["status"] == status
    assert client.delete("/orders/1").status_code == 409
    assert client.get("/stats").json()["COMPLETED"] == 1


def test_cancel_gives_back_stock(client):
    client.post("/orders", json=DINE_IN)
    assert client.get("/foods/1").json()["stock"] == 8
    assert client.delete("/orders/1").json()["status"] == "CANCELLED"
    assert client.get("/foods/1").json()["stock"] == 10


def test_list_filters_and_pages(client):
    for _ in range(3):
        client.post("/orders", json=DINE_IN)
    client.delete("/orders/1")
    body = client.get("/orders", params={"status": "PENDING", "page": 2, "size": 1}).json()
    assert [order["id"] for order in body["items"]] == [3]
    assert body["total"] == 2
    assert client.get("/orders", params={"size": 101}).status_code == 422
