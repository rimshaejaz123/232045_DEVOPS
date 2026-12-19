# CI/CD Evidence (Modules 1 & 3)

Paste green workflow run URLs and screenshots here before submission.

## Independent pipelines (Module 1)

| Workflow | Trigger paths | Jobs | Evidence link |
|---|---|---|---|
| `backend-ci.yml` | `backend-php/**` | Composer install → `php -l` → PHPStan level 5 → PHPUnit | *paste URL* |
| `frontend-ci.yml` | `frontend/**` | `npm ci` → `tsc --noEmit` → Karma headless → prod build | *paste URL* |

Failure isolation: because each workflow is path-filtered, a broken frontend
commit does not run or block the backend checks, and vice versa. Both also
support `workflow_dispatch` for manual evidence runs.

## Combined E2E gate (Module 3)

`integration-e2e.yml` runs on pushes/PRs to `main` and `develop` and on dispatch:

1. `docker compose up -d --build` — all three services together.
2. `pytest ml-service/tests/test_structure.py` — required-file gate.
3. `python scripts/e2e_check.py --timeout 180` — 12 assertions across tiers.
4. `docker compose ps` and failure logs uploaded on red builds.
5. `docker compose down -v` teardown.

**E2E checklist covered:** PHP health → ML reachable through PHP → catalogue
list → catalogue detail → register → login/identity → prediction via PHP →
prevention decision (`blocked` + `action`) → result verification → result list →
Angular UI reachability.

Evidence: *paste green run URL for `integration-e2e.yml`*.

## Deployment gate

`deploy-ec2.yml` listens for the E2E workflow's successful completion on
`main` and SSH-deploys to EC2, then curls all three live endpoints.

Evidence: *paste green run URL for `deploy-ec2.yml`*.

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
