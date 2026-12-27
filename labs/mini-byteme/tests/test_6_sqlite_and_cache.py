import pytest
from fastapi.testclient import TestClient
from test_2_repositories import *  # noqa: F403  chạy lại đúng bộ test đó với SQLite

from byteme.cache import CachedFoodRepository
from byteme.main import build_app
from byteme.repositories import InMemoryFoodRepository
from byteme.sqlite_repositories import Database, SqliteFoodRepository, SqliteOrderRepository


@pytest.fixture
def database(tmp_path):
    return Database(str(tmp_path / "test.db"))


@pytest.fixture
def foods(database):
    return SqliteFoodRepository(database)


@pytest.fixture
def orders(database):
    return SqliteOrderRepository(database)


def test_data_survives_a_restart(tmp_path, monkeypatch):
    monkeypatch.setenv("BYTEME_DB", str(tmp_path / "byteme.db"))
    food = {"name": "Phở bò", "price": 50_000, "stock": 10}
    order = {
        "order_type": "DINE_IN",
        "table_number": "B05",
        "items": [{"food_id": 1, "quantity": 2}],
    }
    before = TestClient(build_app())
    before.post("/foods", json=food)
    created = before.post("/orders", json=order).json()

    after = TestClient(build_app())
    assert after.get("/orders/1").json() == created
    assert after.get("/foods/1").json()["stock"] == 8


class CountingFoods(InMemoryFoodRepository):
    calls = 0

    def list(self):
        self.calls += 1
        return super().list()


def test_cache_saves_reads_until_ttl_or_change():
    now = 0.0
    inner = CountingFoods()
    cached = CachedFoodRepository(inner, ttl=3, clock=lambda: now)
    cached.add("Phở bò", 50_000, 10)

    cached.list(), cached.list()
    assert inner.calls == 1

    cached.reserve(1, 4)
    assert cached.list()[0].stock == 6
    assert inner.calls == 2

    now = 3.0
    cached.list()
    assert inner.calls == 3
