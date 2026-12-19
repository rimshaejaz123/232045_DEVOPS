"""Structure gate shared by local checks and the combined E2E pipeline."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REQUIRED = [
    ".gitignore",
    ".env.example",
    "README.md",
    "compose.yaml",
    ".github/workflows/backend-ci.yml",
    ".github/workflows/frontend-ci.yml",
    ".github/workflows/integration-e2e.yml",
    "backend-php/composer.json",
    "backend-php/public/index.php",
    "backend-php/Dockerfile",
    "backend-php/.dockerignore",
    "ml-service/app.py",
    "ml-service/train_model.py",
    "ml-service/requirements.txt",
    "ml-service/models/model_bundle.joblib",
    "ml-service/test_payload.json",
    "dataset/sample_inputs.csv",
    "ansible/inventory.ini",
    "ansible/install_monitoring.yml",
    "paper/main.tex",
    "paper/references.bib",
    "frontend/package.json",
    "frontend/proxy.conf.json",
    "frontend/src/app/app.component.ts",
]


def test_required_files_exist():
    missing = [path for path in REQUIRED if not (ROOT / path).exists()]
    assert not missing, f"Missing files: {missing}"
