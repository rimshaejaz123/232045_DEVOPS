# Verifies every deliverable shown in the capstone overview image / assignment brief.
# Run from anywhere:
#   powershell -ExecutionPolicy Bypass -File scripts/verify_deliverables.ps1
$root = Split-Path -Parent $PSScriptRoot
$pass = 0
$fail = 0

function Check-Item([string]$label, [string]$relativePath) {
    $full = Join-Path $root $relativePath
    if (Test-Path $full) {
        Write-Host "  [OK]   $label  ->  $relativePath" -ForegroundColor Green
        $script:pass++
    } else {
        Write-Host "  [MISS] $label  ->  $relativePath" -ForegroundColor Red
        $script:fail++
    }
}

Write-Host ""
Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host " CAPSTONE DELIVERABLE CHECK  (5 modules x 20%)" -ForegroundColor Cyan
Write-Host " Root: $root" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan

Write-Host ""
Write-Host "Module 1 - Git, dataset & independent CI" -ForegroundColor Yellow
Check-Item "PHP backend tier"        "backend-php/composer.json"
Check-Item "PHP front controller"    "backend-php/public/index.php"
Check-Item "PHP unit tests"          "backend-php/tests/PredictionControllerTest.php"
Check-Item "Angular frontend"        "frontend/package.json"
Check-Item "Angular unit test"       "frontend/src/app/app.component.spec.ts"
Check-Item "Dataset + dictionary"    "dataset/sample_inputs.csv"
Check-Item "Preprocessing doc"       "dataset/data_dictionary.md"
Check-Item "Backend CI (independent)" ".github/workflows/backend-ci.yml"
Check-Item "Frontend CI (independent)" ".github/workflows/frontend-ci.yml"
Check-Item "Git ignore"              ".gitignore"
Check-Item "Env template"            ".env.example"

Write-Host ""
Write-Host "Module 2 - Docker & Compose" -ForegroundColor Yellow
Check-Item "PHP Dockerfile"          "backend-php/Dockerfile"
Check-Item "PHP .dockerignore"       "backend-php/.dockerignore"
Check-Item "Frontend Dockerfile"     "frontend/Dockerfile"
Check-Item "Frontend .dockerignore"  "frontend/.dockerignore"
Check-Item "ML Dockerfile"           "ml-service/Dockerfile"
Check-Item "ML .dockerignore"        "ml-service/.dockerignore"
Check-Item "Single-command Compose"  "compose.yaml"

Write-Host ""
Write-Host "Module 3 - Integration & combined E2E gate" -ForegroundColor Yellow
Check-Item "ML inference service"    "ml-service/app.py"
Check-Item "Trained model bundle"    "ml-service/models/model_bundle.joblib"
Check-Item "CORS + REST in PHP"      "backend-php/src/Cors.php"
Check-Item "Prediction orchestration" "backend-php/src/PredictionController.php"
Check-Item "Angular API service"     "frontend/src/app/api.service.ts"
Check-Item "Combined E2E workflow"   ".github/workflows/integration-e2e.yml"
Check-Item "E2E assertion script"    "scripts/e2e_check.py"

Write-Host ""
Write-Host "Module 4 - AWS EC2 (files ready; live instance is yours)" -ForegroundColor Yellow
Check-Item "EC2 setup guide"         "docs/AWS_EC2_SETUP.md"
Check-Item "Proof-of-work template"  "docs/PROOF_OF_WORK.md"
Check-Item "Deploy script"           "scripts/deploy_ec2.sh"
Check-Item "E2E-gated deploy workflow" ".github/workflows/deploy-ec2.yml"

Write-Host ""
Write-Host "Module 5 - Ansible & journal manuscript" -ForegroundColor Yellow
Check-Item "Ansible inventory"       "ansible/inventory.ini"
Check-Item "Ansible playbook"        "ansible/install_monitoring.yml"
Check-Item "Ansible config"          "ansible/ansible.cfg"
Check-Item "LaTeX source"            "paper/main.tex"
Check-Item "BibTeX references"       "paper/references.bib"
Check-Item "Compiled PDF"            "paper/Journal_Manuscript.pdf"

Write-Host ""
Write-Host "Documentation & research" -ForegroundColor Yellow
Check-Item "README"                  "README.md"
Check-Item "Research links & topic"  "RESEARCH_PAPER_LINKS_AND_TOPIC.md"
Check-Item "CI/CD evidence template" "docs/CI_CD_EVIDENCE.md"
Check-Item "Validation report"       "docs/VALIDATION_REPORT.md"

Write-Host ""
Write-Host "----------------------------------------------------------" -ForegroundColor Cyan
Write-Host " RESULT: $pass present, $fail missing" -ForegroundColor Cyan
Write-Host "----------------------------------------------------------" -ForegroundColor Cyan

Write-Host ""
Write-Host "Still requires YOUR action (cannot be auto-generated):" -ForegroundColor Magenta
Write-Host "  1. Push to GitHub (branches main / develop / feature/*)"
Write-Host "  2. Green CI/E2E workflow screenshots -> docs/CI_CD_EVIDENCE.md"
Write-Host "  3. Live EC2 instance, IP, Security Group, screenshots -> docs/PROOF_OF_WORK.md"
Write-Host "  4. Retrain cleanly -> python ml-service/train_model.py"
Write-Host "  5. Overleaf import of paper/main.tex + references.bib"
Write-Host ""
