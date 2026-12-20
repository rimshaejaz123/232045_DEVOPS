# End-to-End User & Research Flows (Module 3)

All flows pass through the PHP REST API; the browser never calls Flask directly.

## Flow A — Research / inference flow (prediction + prevention)

1. Researcher opens the Angular UI at `http://<host>:4200` and clicks
   **Load sample** (26 features from `dataset/sample_inputs.csv`).
2. UI → `POST /api/predict` (PHP) with the named feature object.
3. PHP validates required keys, then → Flask `POST /predict` over `nids_net`.
4. Flask loads `model_bundle.joblib`, returns:
   `prediction`, `confidence`, `probabilities`, `blocked`, `action`.
5. PHP persists the decision in `storage/results.json` and returns
   `result_id` to the UI.
6. UI renders the class, per-class probability bars and either
   **Traffic Allowed** (green) or **Traffic Blocked (Prevention Triggered: …)**
   (red).
   <img width="1365" height="689" alt="image" src="https://github.com/user-attachments/assets/58e83add-d5b7-4c63-b5b9-63af5f32176d" />


**Expected sample result (from the committed interrupted-run bundle):** class
`Fuzzers`, blocked = true, action = `Traffic Blocked (Prevention Triggered: Fuzzers)`.
Retraining may change this.
<img width="1037" height="517" alt="image" src="https://github.com/user-attachments/assets/95283956-ae3c-4a53-976d-ca718e9496fc" />


## Flow B — User / session flow

1. `POST /api/auth/register {email, password}` → bcrypt-style hash stored,
   bearer token issued.
2. `POST /api/auth/login` → new bearer token.
3. `GET /api/me` with `Authorization: Bearer <token>` → identity confirmed.
4. `POST /api/results` with a prediction → result marked `verified: true` and
   attributed to the authenticated user.
5. `GET /api/results` → reverse-chronological list of verified decisions.

## Flow C — Dataset catalogue flow

1. `GET /api/records?limit=20` reads `dataset/sample_inputs.csv` and returns
   count + rows.
2. `GET /api/records/0` returns a single row by index (used by the E2E gate).

## E2E gate mapping

`scripts/e2e_check.py` executes Flows A, B and C plus health checks and a final
Angular reachability assertion, producing `[PASS]`/`[FAIL]` lines and a summary
`N/N checks passed`. A non-zero exit fails the `integration-e2e.yml` workflow
and therefore blocks deployment.
