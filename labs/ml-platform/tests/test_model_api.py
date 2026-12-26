import joblib
import pytest
from conftest import MONTHS
from fastapi.testclient import TestClient

from demand.api import app
from demand.data import add_features, hourly_demand, split_by_time
from demand.train import evaluate, train

EVENING = {"zone_id": 7, "pickup_hour": "2020-02-03T19:00:00", "lag_24h": 30, "lag_168h": 28}


@pytest.fixture(scope="module")
def trained(trips):
    train_set, test_set = split_by_time(add_features(hourly_demand(trips, MONTHS)))
    return train(train_set), test_set


@pytest.fixture
def client(trained, tmp_path, monkeypatch):
    path = tmp_path / "model.joblib"
    joblib.dump(trained[0], path)
    monkeypatch.setenv("MODEL_PATH", str(path))
    with TestClient(app) as client:
        yield client


def test_model_beats_baseline(trained):
    metrics = evaluate(*trained)
    assert metrics["mae_model"] < metrics["mae_baseline"]


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_predict_returns_plausible_demand(client):
    response = client.post("/predict", json=EVENING)
    assert response.status_code == 200
    assert 15 < response.json()["trips"] < 45


def test_predict_rejects_negative_demand(client):
    assert client.post("/predict", json=EVENING | {"lag_24h": -1}).status_code == 422


def test_service_refuses_to_start_without_model(monkeypatch, tmp_path):
    monkeypatch.setenv("MODEL_PATH", str(tmp_path / "missing.joblib"))
    with pytest.raises(FileNotFoundError), TestClient(app):
        pass
