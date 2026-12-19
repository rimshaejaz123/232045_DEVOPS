"""Flask inference microservice for the SMOTE-balanced MLP UNSW-NB15 model.

Exposes /health and /predict. The PHP API tier calls /predict over the Docker
network; the Angular UI reaches it indirectly through the PHP REST API.
"""
import os
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request
from flask_cors import CORS

DEFAULT_MODEL = Path(__file__).parent / "models" / "model_bundle.joblib"


def build_prevention_action(prediction: str) -> tuple[bool, str]:
    """Convert a predicted class into an explicit prevention decision."""
    normalized = str(prediction).strip().lower()
    if normalized in {"normal", "0"}:
        return False, "Traffic Allowed"
    return True, f"Traffic Blocked (Prevention Triggered: {prediction})"


def create_app(model_path=None) -> Flask:
    app = Flask(__name__)
    CORS(app)
    path = Path(model_path or os.environ.get("MODEL_PATH", DEFAULT_MODEL))
    bundle = joblib.load(path) if path.exists() else None

    @app.get("/")
    def index():
        return jsonify(
            service="nids-ml-service",
            version="v1.0.0",
            endpoints=["/health", "/predict"],
        )

    @app.get("/health")
    def health():
        return jsonify(status="ok", model_loaded=bundle is not None)

    @app.post("/predict")
    def predict():
        if bundle is None:
            return jsonify(error="Model bundle not found. Run ml-service/train_model.py first."), 503

        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Body must be a JSON object."), 400

        numeric = bundle["numeric_features"]
        categorical = bundle["categorical_features"]
        expected = numeric + categorical
        missing = [key for key in expected if key not in data]
        unknown = [key for key in data if key not in expected]
        if missing or unknown:
            return jsonify(
                error="Payload keys do not match the expected features.",
                missing=missing,
                unexpected=unknown,
            ), 400

        row = {}
        for key in numeric:
            try:
                row[key] = float(data[key])
            except (TypeError, ValueError):
                return jsonify(error=f"'{key}' must be a number."), 400
        for key in categorical:
            row[key] = str(data[key])

        X = pd.DataFrame([row], columns=expected)
        probabilities = bundle["pipeline"].predict_proba(X)[0]
        best = int(probabilities.argmax())
        predicted_label = bundle["classes"][best]
        blocked, action = build_prevention_action(predicted_label)

        return jsonify(
            prediction=predicted_label,
            blocked=blocked,
            action=action,
            confidence=round(float(probabilities[best]), 4),
            probabilities={
                label: round(float(prob), 4)
                for label, prob in zip(bundle["classes"], probabilities)
            },
        )

    return app


app = create_app()

if __name__ == "__main__":
    app.run(
        host=os.environ.get("ML_HOST", "0.0.0.0"),
        port=int(os.environ.get("ML_PORT", "5000")),
    )
