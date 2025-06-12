from app import app

def test_version_endpoint(monkeypatch):
    client = app.test_client()
    # If APP_VERSION from env; optionally set it via monkeypatch
    resp = client.get("/version")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "version" in data
    assert isinstance(data["version"], str)
