"""Unit tests for the Flask inference service (no model file required)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import build_prevention_action, create_app  # noqa: E402


def test_prevention_action_allows_normal():
    assert build_prevention_action("Normal") == (False, "Traffic Allowed")


def test_prevention_action_blocks_attacks():
    blocked, action = build_prevention_action("Exploits")
    assert blocked is True
    assert "Blocked" in action
    assert "Exploits" in action


def test_health_reports_missing_model(tmp_path):
    client = create_app(model_path=tmp_path / "missing.joblib").test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"
    assert response.json["model_loaded"] is False


def test_predict_without_bundle_returns_503(tmp_path):
    client = create_app(model_path=tmp_path / "missing.joblib").test_client()
    response = client.post("/predict", json={"dur": 1.0})
    assert response.status_code == 503


def test_predict_rejects_non_json_body(tmp_path):
    client = create_app(model_path=tmp_path / "missing.joblib").test_client()
    response = client.post("/predict", data="not-json", content_type="text/plain")
    assert response.status_code in (400, 503)
