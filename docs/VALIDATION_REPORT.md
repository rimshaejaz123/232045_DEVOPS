# Local Validation Report

Run on the Desktop workspace `semester-research-devops` before submission.

| Check | Command | Result |
|---|---|---|
| Python syntax | `python -m compileall -q ml-service dataset scripts paper` | ✅ PASS |
| Structure gate | `python -m pytest -q ml-service/tests/test_structure.py` | ✅ 1 passed |
| ML inference tests | `python -m pytest -q ml-service/tests` | ✅ 6 passed |
| Model bundle inference | `python ml-service/verify_inference.py` | ✅ Prediction: Fuzzers |
| YAML syntax | `yaml.safe_load` on 6 workflow/playbook/compose files | ✅ PASS |
| Compose config | `docker compose config --quiet` | ✅ PASS |
| Angular lint | `npm run lint` | ✅ PASS |
| Angular unit tests | `npm test -- --watch=false --browsers=ChromeHeadless` | ✅ 2 SUCCESS |
| Angular production build | `npm run build -- --configuration production` | ✅ PASS (230 kB initial) |
| Compiled manuscript | `python paper/build_pdf.py` | ✅ 3-page PDF, text verified |
| PHP lint (`php -l`) | Docker `php:8.3-cli-alpine` over all 17 PHP files | ✅ No syntax errors |
| PHPUnit | `php phpunit.phar --configuration phpunit.xml` | ✅ OK (9 tests, 23 assertions) |
| PHPStan (level 5) | `php phpstan.phar analyse --no-progress` | ✅ No errors |
| Docker image builds | `docker compose up -d --build` | ✅ All 3 images built (with local offline wheelhouse / pre-built `dist/` fallback for the slow local network) |
| Container health | `docker compose ps` | ✅ `nids-ml-service`, `nids-php-api`, `nids-frontend` all `Up (healthy)` |
| Full-stack E2E | `python scripts/e2e_check.py --timeout 180` after Compose is up | ✅ **12/12 checks passed** (see below) |

## Full-stack E2E output (local, 19 Dec 2026)

```
[PASS] PHP /health reports ok
[PASS] PHP API sees ML service
[PASS] GET /api/records returns catalog rows
[PASS] GET /api/records/0 returns detail
[PASS] POST /api/auth/register creates session
[PASS] GET /api/me authenticates bearer token
[PASS] POST /api/predict returns 200
[PASS] Prediction includes class and confidence
[PASS] Prevention gate returns blocked + action
[PASS] POST /api/results verifies submission
[PASS] GET /api/results lists persisted results
[PASS] Angular UI is publicly reachable

E2E summary: 12/12 checks passed
```

The workflow `integration-e2e.yml` and script must reflect **12** checks, not 11.

## Notes

- The committed `model_bundle.joblib` is from the **interrupted training run**;
  its metrics (accuracy 0.6990, weighted F1 0.7326, macro F1 0.6307) are not final.
- The sample inference currently predicts `Fuzzers`, which exercises the
  **Traffic Blocked (Prevention Triggered: Fuzzers)** branch of the prevention gate.
- Retrain with `python ml-service/train_model.py` to refresh all metrics and
  sample files before final submission.
