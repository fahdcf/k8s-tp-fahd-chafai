from app import app


def test_health():
    response = app.test_client().get("/api/health")
    assert response.status_code == 200
    assert response.get_data(as_text=True).startswith("ok")
