#!/usr/bin/env bash
# Deploy the multi-service stack to a fresh Ubuntu EC2 instance.
# Usage (from your local machine):
#   EC2_HOST=<public-ip> SSH_KEY_PATH=~/.ssh/nids-ec2-key.pem bash scripts/deploy_ec2.sh
set -euo pipefail

HOST="${EC2_HOST:?set EC2_HOST to your instance public IP}"
USER="${EC2_USER:-ubuntu}"
KEY="${SSH_KEY_PATH:-$HOME/.ssh/nids-ec2-key.pem}"
REPO="${REPO_URL:-https://github.com/<your-username>/semester-research-devops.git}"

SSH="ssh -i $KEY -o StrictHostKeyChecking=accept-new ${USER}@${HOST}"

echo "==> [1/5] Verify SSH connectivity"
$SSH 'echo "connected as $(whoami) on $(hostname)"'

echo "==> [2/5] Install Docker Engine + Compose plugin"
$SSH 'bash -s' <<'REMOTE'
set -e
if ! command -v docker >/dev/null 2>&1; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq ca-certificates curl gnupg
  sudo install -m 0755 -d /etc/apt/keyrings
  curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
    | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo $VERSION_CODENAME) stable" \
    | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
  sudo apt-get update -qq
  sudo apt-get install -y -qq docker-ce docker-ce-cli containerd.io \
    docker-buildx-plugin docker-compose-plugin
  sudo usermod -aG docker "$USER"
fi
docker --version
docker compose version
REMOTE

echo "==> [3/5] Clone / update the repository"
$SSH "bash -s" <<REMOTE
set -e
if [ -d ~/semester-research-devops/.git ]; then
  cd ~/semester-research-devops && git pull --ff-only
else
  git clone "$REPO" ~/semester-research-devops
fi
cd ~/semester-research-devops
[ -f .env ] || cp .env.example .env
REMOTE

echo "==> [4/5] Build and start all services"
$SSH 'cd ~/semester-research-devops && docker compose up -d --build'

echo "==> [5/5] Health verification"
$SSH 'bash -s' <<'REMOTE'
set -e
sleep 20
echo "--- containers ---"; docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
echo "--- PHP health ---"; curl -fsS http://127.0.0.1:8080/health
echo; echo "--- ML health ---"; curl -fsS http://127.0.0.1:5000/health
echo; echo "--- Frontend ---"; curl -fsS -o /dev/null -w 'HTTP %{http_code}\n' http://127.0.0.1:4200/
REMOTE

echo "Deployment complete. Open http://${HOST}:4200"
