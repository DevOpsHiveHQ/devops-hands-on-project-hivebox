import pytest
from app import app, SENSEBOX_IDS, OPEN_SENSEMAP_BASE
import requests

@pytest.fixture(autouse=True)
def stub_env(monkeypatch):
    # Configure a dummy senseBox ID list for tests
    monkeypatch.setenv("SENSEBOX_IDS", "test-box-1")
    monkeypatch.setenv("MAX_AGE_SECONDS", "3600")
    monkeypatch.setenv("OPEN_SENSEMAP_BASE", "https://api.opensensemap.org")
    # Optionally monkeypatch other config

def test_temperature_no_ids(monkeypatch):
    # Simulate empty SENSEBOX_IDS
    monkeypatch.setenv("SENSEBOX_IDS", "")
    client = app.test_client()
    resp = client.get("/temperature")
    assert resp.status_code == 500
    data = resp.get_json()
    assert "error" in data

def test_temperature_no_data(monkeypatch, requests_mock):
    # senseBox ID is “box1”
    box_id = "box1"
    monkeypatch.setenv("SENSEBOX_IDS", box_id)
    # Mock sensors endpoint to return no temperature sensors
    requests_mock.get(f"{OPEN_SENSEMAP_BASE}/boxes/{box_id}/sensors", json=[])
    client = app.test_client()
    resp = client.get("/temperature")
    # No sensors → no data → 503
    assert resp.status_code == 503
    data = resp.get_json()
    assert "error" in data

def test_temperature_with_data(monkeypatch, requests_mock):
    box_id = "box1"
    monkeypatch.setenv("SENSEBOX_IDS", box_id)
    # Mock sensors endpoint: one temperature sensor
    sensor = {"_id": "sensor1", "title": "Temperature Sensor"}
    requests_mock.get(f"{OPEN_SENSEMAP_BASE}/boxes/{box_id}/sensors", json=[sensor])
    # Mock data endpoint with one recent value
    from datetime import datetime, timedelta
    recent_ts = (datetime.utcnow() - timedelta(minutes=10)).isoformat() + "Z"
    data_point = [{"value": "25.5", "createdAt": recent_ts}]
    requests_mock.get(f"{OPEN_SENSEMAP_BASE}/boxes/{box_id}/data/sensor1", json=data_point)
    client = app.test_client()
    resp = client.get("/temperature")
    assert resp.status_code == 200
    result = resp.get_json()
    assert "average_temperature" in result
    # Check it matches 25.5
    assert abs(result["average_temperature"] - 25.5) < 0.01
