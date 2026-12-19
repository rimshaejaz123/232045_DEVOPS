# Git Branching & Failure Isolation (Module 1)

## Branch model

```
main        ← production; protected; only merged from develop after green E2E
└── develop ← integration branch; all feature branches merge here
    ├── feature/php-api-tier
    ├── feature/ml-inference-service
    ├── feature/angular-frontend
    ├── feature/docker-compose
    ├── feature/aws-ec2-deployment
    └── feature/ansible-and-paper
```

## Commands

```bash
git init
git branch -M main
git checkout -b develop
git checkout -b feature/php-api-tier
# work, then:
git add . && git commit -m "feat(php): add composer API tier with PHPUnit"
git checkout develop && git merge feature/php-api-tier
git push -u origin develop
```

Open a pull request from `feature/*` → `develop`. CI runs on the PR.

## Failure isolation

- `backend-ci.yml` has `paths: ['backend-php/**', ...]` — a frontend-only
  change never runs or breaks the backend job.
- `frontend-ci.yml` has `paths: ['frontend/**', ...]` — a PHP-only change never
  runs or breaks the frontend job.
- `integration-e2e.yml` runs on `main`/`develop` only, after both independent
  pipelines are green. A red combined gate blocks `deploy-ec2.yml`.

## Suggested commit evidence

Record the branch graph (`git log --oneline --graph --all`) into
`docs/CI_CD_EVIDENCE.md` as proof of Module 1 branching.
