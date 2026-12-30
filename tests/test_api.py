from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_and_metrics_endpoints():
    health_res = client.get("/health")
    assert health_res.status_code == 200
    assert health_res.json()["status"] == "ok"
    assert "X-Request-ID" in health_res.headers

    metrics_res = client.get("/metrics")
    assert metrics_res.status_code == 200
    assert metrics_res.json()["requests_total"] >= 2


def test_analyze_and_batch_analyze():
    single = client.post("/analyze", json={"text": "ممتاز وجميل", "include_tokens": True})
    assert single.status_code == 200
    data = single.json()
    assert data["language"] == "ar"
    assert data["sentiment"]["label"] == "positive"

    batch = client.post(
        "/batch-analyze",
        json={"texts": ["great work", "bad bug"], "include_tokens": False},
    )
    assert batch.status_code == 200
    assert batch.json()["count"] == 2


def test_evaluate_endpoint_default_allow():
    res = client.post(
        "/evaluate",
        json={
            "samples": [
                {"text": "رائع جدا", "expected_label": "positive"},
                {"text": "broken issue", "expected_label": "negative"},
            ]
        },
    )
    assert res.status_code == 200
    assert res.json()["accuracy"] == 1.0
