# SMOTE-Balanced MLP Intrusion Detection and Prevention on a Multi-Service DevOps Pipeline

**Student:** Rimsha Ejaz · Roll No. 232045 · BSSE-VII-A · Semester VII, Fall 2026
**Deadline:** 19 December 2026, 11:59 P.M.
**Capstone:** End-to-End Multi-Technology DevOps & Reproducible Research Project

A six-class UNSW-NB15 intrusion detection model made reproducible as a
containerized, CI-gated, publicly deployed prevention service: Angular UI →
PHP REST API → Flask ML inference, orchestrated with Docker Compose, shipped to
AWS EC2, and configured with Ansible.

---

## 1. Research Contribution & Dataset

**Title:** SMOTE-Balanced MLP Intrusion Detection and Prevention System Integrated into a Multi-Service DevOps Pipeline on AWS EC2

**Problem:** UNSW-NB15 is heavily imbalanced across attack categories, and
standalone ML notebooks rarely ship as reproducible, automated, cloud-hosted
prevention systems.

**Baseline:** N. Moustafa and J. Slay, "UNSW-NB15: A Comprehensive Data Set for
Network Intrusion Detection Systems," MilCIS 2015, doi:10.1109/MilCIS.2015.7348942.
[IEEE Xplore](https://doi.org/10.1109/MilCIS.2015.7348942) ·
[ResearchGate PDF](https://www.researchgate.net/publication/287330529_UNSW-NB15_a_comprehensive_data_set_for_network_intrusion_detection_systems_UNSW-NB15_network_data_set) ·
[SciRP record](https://www.scirp.org/reference/referencespapers?referenceid=3784320)

**Dataset:** [Official UNSW-NB15 page](https://research.unsw.edu.au/projects/unsw-nb15-dataset)
(2,540,044 records across four CSVs; 175,341 train / 82,332 test; 49 features).
Locally loaded with `lacg030175/UNSW-NB15` (`temporal`) using **23 numeric +
3 categorical** features and **6 classes** (Normal, Generic, Exploits, Fuzzers,
DoS, Reconnaissance); rare classes Analysis, Backdoor, Shellcode and Worms are
excluded as in the baseline. Dataset DOI: https://doi.org/10.26190/5d7ac5b1e8485

**Method:** median imputation + standard scaling + one-hot encoding → **SMOTE**
(fitted on training data only, inside `imblearn.Pipeline`) →
`MLPClassifier(128,128, relu, adam)`, exported as
`ml-service/models/model_bundle.joblib`. The inference API adds a prevention
gate returning `prediction`, `blocked`, `action`, `confidence`, `probabilities`.

**Why SMOTE:** Zoghi & Serpen (arXiv:2101.05067) identify class imbalance and
class overlap as the two main defects of UNSW-NB15. Open-access ML context:
More et al., Algorithms 2024, 17(2), 64 (doi:10.3390/a17020064).

**Current metrics (interrupted run — NOT final):**

| Metric | Value |
|---|---|
| Accuracy | 0.6990 |
| Weighted F1 | 0.7326 |
| Macro F1 | 0.6307 |

Rerun `python ml-service/train_model.py` to completion and update these numbers,
the bundle, `dataset/sample_inputs.csv` and `ml-service/test_payload.json`
before final submission. The complete verified citation list is in
[`RESEARCH_PAPER_LINKS_AND_TOPIC.md`](RESEARCH_PAPER_LINKS_AND_TOPIC.md).

---

## 2. Architecture

```
Browser (Angular :4200)
      │  /api/*, /health
      ▼
PHP REST API (:8080)  ── custom bridge network "nids_net" ──►  Flask ML service (:5000)
   Composer · PHPUnit · PHPStan · CORS · sessions · results        model_bundle.joblib
```

- **`frontend/`** — Angular 19 SPA. Calls only the PHP API (`ApiService`).
- **`backend-php/`** — PHP 8.3 + Composer API: auth (register/login/me),
  catalog records, prediction orchestration, result verification, CORS.
- **`ml-service/`** — Flask inference + training script (`train_model.py`).
- **`dataset/`** — committed sample row, data dictionary, reference preprocessing.
- **`ansible/`** — inventory and idempotent monitoring playbook.
- **`.github/workflows/`** — two independent CI workflows + combined E2E gate.
- **`paper/`** — LaTeX source (`main.tex`, `references.bib`) and compiled PDF.

---

## 3. Local Development

### Option A — Docker Compose (recommended, single command)

```bash
cp .env.example .env
docker compose up -d --build
```

| Service | URL |
|---|---|
| Angular UI | http://localhost:4200 |
| PHP API health | http://localhost:8080/health |
| ML service health | http://localhost:5000/health |

Verify the whole chain: `python scripts/e2e_check.py --timeout 180`

### Slow-network machines (offline fallback)
The Dockerfiles detect local artefacts and skip slow downloads:
- **ML service:** if `ml-service/wheels/*.whl` exists, pip installs from that
  wheelhouse with `--no-index`. Create it once with:
  ```powershell
  python -m pip download --dest ml-service/wheels --only-binary=:all: --python-version 3.11 --implementation cp --abi cp311 --platform manylinux2014_x86_64 --no-cache-dir -r ml-service/requirements.txt
  ```
- **Frontend:** if `frontend/dist/frontend/browser/index.html` exists (build it
  locally with `cd frontend; npm ci; npm run build`), the container reuses that
  bundle instead of running `npm ci`.
- **PHP API:** runtime needs no Composer packages at all; `backend-php/autoload.php`
  is a PSR-4 fallback used when `vendor/autoload.php` is absent. CI still uses
  real Composer for PHPUnit/PHPStan.

`compose.yaml` sets `build.network: host` so builds use the host connection.
GitHub Actions and EC2 have fast networks and use the normal paths — `.whl`
files and `dist/` are gitignored and never committed.
Tear down: `docker compose down -v`

### Option B — Run tiers individually

```bash
# ML service
pip install -r ml-service/requirements.txt
python ml-service/app.py                         # :5000

# PHP API (requires PHP 8.2+ and Composer)
cd backend-php && composer install
php -S 127.0.0.1:8080 -t public public/index.php  # :8080

# Angular dev server (proxies /api and /health to :8080)
cd frontend && npm ci && npm start               # :4200
```

### Retrain the model

```bash
pip install -r ml-service/requirements-train.txt
python ml-service/train_model.py
```

---

## 4. Testing & CI/CD Evidence

| Check | Command | Workflow |
|---|---|---|
| PHP syntax | `find backend-php -name '*.php' -exec php -l {} \;` | `backend-ci.yml` |
| Static analysis | `cd backend-php && composer analyse` (PHPStan level 5) | `backend-ci.yml` |
| PHP unit tests | `cd backend-php && composer test` (PHPUnit) | `backend-ci.yml` |
| Angular lint | `cd frontend && npm run lint` | `frontend-ci.yml` |
| Angular unit tests | `cd frontend && npm test -- --watch=false --browsers=ChromeHeadless` | `frontend-ci.yml` |
| Angular build | `cd frontend && npm run build -- --configuration production` | `frontend-ci.yml` |
| Full-stack E2E | `python scripts/e2e_check.py --timeout 180` | `integration-e2e.yml` |
| Structure gate | `python -m pytest -q ml-service/tests/test_structure.py` | `integration-e2e.yml` |

Backend and frontend CI are **independent** (path-filtered workflows, so a
frontend failure does not block backend checks). The third workflow boots all
services together and gates deployment: a failing E2E run prevents the EC2
deploy job. Paste green workflow URLs/screenshots into
[`docs/CI_CD_EVIDENCE.md`](docs/CI_CD_EVIDENCE.md).

---

## 5. AWS EC2 Deployment

Follow [`docs/AWS_EC2_SETUP.md`](docs/AWS_EC2_SETUP.md):

1. Launch Ubuntu 22.04 LTS `t3.medium` (free-tier eligible `t2.micro` also works).
2. Create an SSH keypair and download `nids-ec2-key.pem`.
3. Security Group inbound: 22 from your IP only; 80/443, 8080, 5000, 4200 from
   anywhere (restrict further after verification).
4. Install Docker Engine + Compose plugin, clone the repo, copy `.env.example`.
5. `docker compose up -d --build`.
6. Verify `http://<EC2_PUBLIC_IP>:4200`, `:8080/health`, `:5000/health`.

Deployment is automated by `.github/workflows/deploy-ec2.yml`, which runs only
after the combined E2E gate passes. Record instance ID, public IP, SG rules and
live screenshots in [`docs/PROOF_OF_WORK.md`](docs/PROOF_OF_WORK.md).
Do **not** commit real SSH keys or `.env`.

---

## 6. Ansible Proof-of-Work

From the repository root (or the EC2 instance):

```bash
ansible-galaxy collection install community.docker
ansible-playbook -i ansible/inventory.ini ansible/install_monitoring.yml
```

The playbook installs and verifies `htop`, `curl` and `net-tools` across all
three containers **idempotently** and supports both Alpine (`apk`) and Debian
(`apt-get`) images. Save the terminal output to `docs/ansible-output.txt`.

---

## 7. Manuscript

- LaTeX source: [`paper/main.tex`](paper/main.tex) and
  [`paper/references.bib`](paper/references.bib) — import into Overleaf.
- Compiled PDF: [`paper/Journal_Manuscript.pdf`](paper/Journal_Manuscript.pdf).
- Dedicated section: "System Architecture, DevOps Pipeline & Reproducibility".
- Cite at least the baseline paper in the text and reference all five UNSW-required
  papers (see `RESEARCH_PAPER_LINKS_AND_TOPIC.md`).

---

## 8. Repository Layout

```
semester-research-devops/
├── backend-php/            # Composer API, PHPUnit, PHPStan, Dockerfile
├── ml-service/             # Flask inference + training, model bundle
├── frontend/               # Angular UI + E2E-facing ApiService
├── dataset/                # sample CSV, data dictionary, preprocessing
├── ansible/                # inventory.ini + install_monitoring.yml
├── .github/workflows/      # backend-ci, frontend-ci, integration-e2e, deploy-ec2
├── paper/                  # LaTeX source + compiled PDF
├── scripts/                # e2e_check.py, deploy_ec2.sh
├── docs/                   # AWS, CI evidence, proof-of-work, branching, flows
│   ├── AWS_EC2_SETUP.md
│   ├── CI_CD_EVIDENCE.md
│   ├── DEMO_FLOWS.md
│   ├── GIT_BRANCHING.md
│   └── PROOF_OF_WORK.md
├── compose.yaml
├── .env.example
└── README.md
```
