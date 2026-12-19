# AWS EC2 Deployment Guide (Module 4)

Target: Ubuntu 22.04 LTS instance hosting the full three-service stack.

## 1. Launch the instance

- **AMI:** Ubuntu Server 22.04 LTS (HVM), SSD Volume Type
- **Instance type:** `t3.medium` (or `t2.micro` within Free Tier)
- **Key pair:** create new `nids-ec2-key.pem`; download and keep it private
  (`chmod 600 nids-ec2-key.pem` on Linux/macOS).
- **Storage:** 20 GB gp3.

## 2. Security Group (least privilege)

| Type | Protocol | Port | Source | Purpose |
|---|---|---|---|---|
| SSH | TCP | 22 | **Your IP only** (`<your-ip>/32`) | Admin access |
| HTTP | TCP | 80 | 0.0.0.0/0 | Future TLS termination |
| HTTPS | TCP | 443 | 0.0.0.0/0 | Future TLS termination |
| Custom TCP | TCP | 4200 | 0.0.0.0/0 | Angular UI (public) |
| Custom TCP | TCP | 8080 | 0.0.0.0/0 | PHP REST API |
| Custom TCP | TCP | 5000 | 0.0.0.0/0 | ML inference health |

Outbound: allow all (needed to pull images and dependencies). Restrict the
application ports to your IP after the live verification screenshot is taken.

## 3. Connect and install Docker

```bash
ssh -i ~/.ssh/nids-ec2-key.pem ubuntu@<EC2_PUBLIC_IP>
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo $VERSION_CODENAME) stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io \
  docker-buildx-plugin docker-compose-plugin
sudo usermod -aG docker ubuntu
newgrp docker      # or reconnect the SSH session
docker --version && docker compose version
```

## 4. Deploy

Option A — automated from your local machine:

```bash
EC2_HOST=<EC2_PUBLIC_IP> SSH_KEY_PATH=~/.ssh/nids-ec2-key.pem \
REPO_URL=https://github.com/<your-username>/semester-research-devops.git \
bash scripts/deploy_ec2.sh
```

Option B — manually on the instance:

```bash
git clone https://github.com/<your-username>/semester-research-devops.git
cd semester-research-devops
cp .env.example .env
docker compose up -d --build
docker ps
```

## 5. Live public verification

```bash
curl http://<EC2_PUBLIC_IP>:8080/health   # {"status":"ok",...}
curl http://<EC2_PUBLIC_IP>:5000/health   # {"status":"ok","model_loaded":true}
```

Open `http://<EC2_PUBLIC_IP>:4200` in a browser, load the sample and press
**Predict & Prevent**. Record the EC2 instance ID, public IP, Security Group
rules, `docker ps` output and browser screenshots in `PROOF_OF_WORK.md`.

## 6. Automated deployment

`.github/workflows/deploy-ec2.yml` runs only after the combined E2E gate passes
(`workflow_run` with conclusion `success`). Add repository secrets:

- `EC2_HOST` — public IPv4 address
- `EC2_SSH_KEY` — contents of the private `.pem` file

This satisfies the Module 3 requirement that deployment is gated by the third
combined pipeline.
