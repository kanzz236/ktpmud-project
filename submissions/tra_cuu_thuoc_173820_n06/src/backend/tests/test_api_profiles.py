"""Kiểm thử API hồ sơ bằng FastAPI TestClient trên CSDL tạm (cần fastapi, sqlalchemy, httpx)."""
# Use the shared isolated app and authenticated client from conftest.py.


def test_profile_lifecycle(client):
    created = client.post("/api/v1/profiles", json={"name": "Bố"})
    assert created.status_code == 201
    pid = created.json()["id"]

    assert [p["name"] for p in client.get("/api/v1/profiles").json()] == ["Bố"]
    assert client.get(f"/api/v1/profiles/{pid}").json()["prescriptions"] == []

    check = client.get(f"/api/v1/profiles/{pid}/interaction-check", params={"explain": "false"}).json()
    assert check["status"] == "not_enough_prescriptions"

    assert client.delete(f"/api/v1/profiles/{pid}").json()["success"] is True
    assert client.get(f"/api/v1/profiles/{pid}").status_code == 404


def test_scan_with_unknown_profile_is_rejected(client):
    response = client.post(
        "/api/v1/ocr/scan",
        files={"file": ("a.jpg", b"\xff\xd8fake", "image/jpeg")},
        data={"profile_id": "999"},
    )
    assert response.status_code == 404
