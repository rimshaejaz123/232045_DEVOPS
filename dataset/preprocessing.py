"""Reference preprocessing pipeline for the UNSW-NB15 project subset.

Run with the training dependencies installed:
    pip install -r ml-service/requirements-train.txt
    python dataset/preprocessing.py

The same pipeline object is built by ml-service/train_model.py and stored inside
ml-service/models/model_bundle.joblib. SMOTE is fitted on training folds only.
"""
from pathlib import Path

from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC = [
    "Dintpkt", "Sintpkt", "Sjit", "ackdat", "ct_dst_sport_ltm", "ct_dst_src_ltm",
    "ct_src_dport_ltm", "ct_srv_dst", "ct_srv_src", "ct_state_ttl", "dbytes", "djit",
    "dload", "dloss", "dmeansz", "dur", "rate", "sbytes", "sload", "smeansz",
    "sttl", "synack", "tcprtt",
]
CATEGORICAL = ["proto", "service", "state"]
EXCLUDED_ATTACKS = ["Analysis", "Backdoor", "Shellcode", "Worms"]
SAMPLE_CSV = Path(__file__).with_name("sample_inputs.csv")


def describe_sample() -> None:
    """Print the committed sample row and its column list."""
    import pandas as pd

    frame = pd.read_csv(SAMPLE_CSV)
    print(f"Sample rows: {len(frame)} | Columns: {len(frame.columns)}")
    print(frame.to_string(index=False))


def build_pipeline() -> ImbPipeline:
    """Return the imputation -> encoding -> SMOTE -> MLP training pipeline."""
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

    return ImbPipeline([
        ("preprocessing", preprocessing),
        ("smote", SMOTE(random_state=42)),
        ("model", MLPClassifier(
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
        )),
    ])


if __name__ == "__main__":
    describe_sample()
    print("Pipeline steps:", [name for name, _ in build_pipeline().steps])
