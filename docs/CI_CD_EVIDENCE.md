# CI/CD Evidence (Modules 1 & 3)

Paste green workflow run URLs and screenshots here before submission.

## Independent pipelines (Module 1)

| Workflow | Trigger paths | Jobs | Evidence link |
|---|---|---|---|
| `backend-ci.yml` | `backend-php/**` | Composer install → `php -l` → PHPStan level 5 → PHPUnit |
<img width="1027" height="322" alt="image" src="https://github.com/user-attachments/assets/5ff9e988-45a8-42e7-a967-0c0066ac6a93" />

| `frontend-ci.yml` | `frontend/**` | `npm ci` → `tsc --noEmit` → Karma headless → prod build | 
<img width="1042" height="362" alt="image" src="https://github.com/user-attachments/assets/32579dbf-1e2d-42b9-8686-3bfed4c30abb" />


Failure isolation: because each workflow is path-filtered, a broken frontend
commit does not run or block the backend checks, and vice versa. Both also
support `workflow_dispatch` for manual evidence runs.

## Combined E2E gate (Module 3)

`integration-e2e.yml` runs on pushes/PRs to `main` and `develop` and on dispatch:
<img width="1049" height="369" alt="image" src="https://github.com/user-attachments/assets/42c9d9f3-9a9a-416f-8d67-d21e7b421be7" />

1. `docker compose up -d --build` — all three services together.
2. `pytest ml-service/tests/test_structure.py` — required-file gate.
3. `python scripts/e2e_check.py --timeout 180` — 12 assertions across tiers.
4. `docker compose ps` and failure logs uploaded on red builds.
5. `docker compose down -v` teardown.

**E2E checklist covered:** PHP health → ML reachable through PHP → catalogue
list → catalogue detail → register → login/identity → prediction via PHP →
prevention decision (`blocked` + `action`) → result verification → result list →
Angular UI reachability.

Evidence: 

## Deployment gate

`deploy-ec2.yml` listens for the E2E workflow's successful completion on
`main` and SSH-deploys to EC2, then curls all three live endpoints.

Evidence: <img width="1026" height="252" alt="image" src="https://github.com/user-attachments/assets/9bf3ec6c-f541-4664-92f6-f13e65c6d525" />


## Local reproduction of the evidence

```bash
cp .env.example .env
docker compose up -d --build
python scripts/e2e_check.py --timeout 180
cd backend-php && composer check
cd ../frontend && npm run lint && npm test -- --watch=false --browsers=ChromeHeadless
```

**Local run (19 Dec 2026):** all three containers `Up (healthy)`;
`python scripts/e2e_check.py --timeout 180` → `E2E summary: 12/12 checks passed`.
Full output is recorded in `docs/VALIDATION_REPORT.md`. GitHub Actions URLs are
still to be pasted above after the first push.
