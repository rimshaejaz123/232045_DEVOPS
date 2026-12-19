"""Train the UNSW-NB15 MLP with SMOTE balancing (23 numeric + 3 categorical)
and export everything needed for inference into ml-service/models/model_bundle.joblib.

Usage:  pip install -r ml-service/requirements-train.txt
        python ml-service/train_model.py
Optional: set DATASET_NAME to select another Hugging Face UNSW-NB15 configuration.
"""
import json
import os
from pathlib import Path

import joblib
from datasets import load_dataset
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, f1_score
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent.parent
BUNDLE_PATH = ROOT / "ml-service" / "models" / "model_bundle.joblib"
DATASET_NAME = os.environ.get("DATASET_NAME", "lacg030175/UNSW-NB15")
DATASET_CONFIG = os.environ.get("DATASET_CONFIG", "temporal")

# 23 features chosen by IG + RF + RFE in the earlier notebook.
NUMERIC = [
    "Dintpkt", "Sintpkt", "Sjit", "ackdat", "ct_dst_sport_ltm", "ct_dst_src_ltm",
    "ct_src_dport_ltm", "ct_srv_dst", "ct_srv_src", "ct_state_ttl", "dbytes", "djit",
    "dload", "dloss", "dmeansz", "dur", "rate", "sbytes", "sload", "smeansz",
    "sttl", "synack", "tcprtt",
]
CATEGORICAL = ["proto", "service", "state"]
EXCLUDED = ["Analysis", "Backdoor", "Shellcode", "Worms"]  # rare classes dropped as in the paper


def build_pipeline() -> ImbPipeline:
    preprocessing = ColumnTransformer([
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]), NUMERIC),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]), CATEGORICAL),
    ])
    smote = SMOTE(random_state=42)
    mlp = MLPClassifier(
        hidden_layer_sizes=(128, 128),
        activation="relu",
        solver="adam",
        learning_rate_init=0.0003,
        batch_size=64,
        max_iter=300,
        early_stopping=True,
        validation_fraction=0.1,
        n_iter_no_change=30,
        random_state=42,
    )
    # SMOTE executes only during fit(); inference never sees synthetic rows.
    return ImbPipeline([
        ("preprocessing", preprocessing),
        ("smote", smote),
        ("model", mlp),
    ])


def make_bundle(pipe: ImbPipeline, classes, metrics=None) -> dict:
    categories = (
        pipe.named_steps["preprocessing"]
        .named_transformers_["cat"]
        .named_steps["encoder"]
        .categories_
    )
    return {
        "pipeline": pipe,
        "classes": [str(c) for c in classes],
        "numeric_features": NUMERIC,
        "categorical_features": CATEGORICAL,
        "categories": {c: [str(v) for v in values] for c, values in zip(CATEGORICAL, categories)},
        "metrics": metrics or {},
    }


def main() -> None:
    dataset = load_dataset(DATASET_NAME, DATASET_CONFIG)
    train = dataset["train"].to_pandas().drop_duplicates()
    test = dataset["test"].to_pandas()
    train = train[~train["attack_cat"].isin(EXCLUDED)]
    test = test[~test["attack_cat"].isin(EXCLUDED)]

    features = NUMERIC + CATEGORICAL
    encoder = LabelEncoder()
    y_train = encoder.fit_transform(train["attack_cat"])
    y_test = encoder.transform(test["attack_cat"])

    pipeline = build_pipeline()
    print(f"Training MLP with SMOTE on {len(train)} rows from {DATASET_NAME} ({DATASET_CONFIG}) ...")
    pipeline.fit(train[features], y_train)

    predictions = pipeline.predict(test[features])
    metrics = {
        "accuracy": round(accuracy_score(y_test, predictions), 4),
        "weighted_f1": round(f1_score(y_test, predictions, average="weighted"), 4),
        "macro_f1": round(f1_score(y_test, predictions, average="macro"), 4),
        "train_rows": len(train),
        "test_rows": len(test),
        "classes": [str(c) for c in encoder.classes_],
    }
    print("Metrics:", metrics)

    BUNDLE_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(make_bundle(pipeline, encoder.classes_, metrics), BUNDLE_PATH)
    print("Saved", BUNDLE_PATH)

    sample = test[features].iloc[[0]]
    (ROOT / "dataset").mkdir(exist_ok=True)
    sample.to_csv(ROOT / "dataset" / "sample_inputs.csv", index=False)
    (ROOT / "ml-service" / "test_payload.json").write_text(
        json.dumps(json.loads(sample.iloc[0].to_json()), indent=2),
        encoding="utf-8",
    )
    print("Wrote dataset/sample_inputs.csv and ml-service/test_payload.json")


if __name__ == "__main__":
    main()
