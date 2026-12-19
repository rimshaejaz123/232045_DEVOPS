# Proof of Work — Fill in your live values (Module 4 & 5)

This sheet is where you paste real evidence from your AWS account. Do not commit
SSH private keys or a filled `.env`.

## AWS EC2 instance

| Item | Value |
|---|---|
| Instance name | `nids-capstone` |
| Instance ID | *i-0xxxxxxxxxxxxx* |
| AMI | Ubuntu Server 22.04 LTS |
| Instance type | *t3.medium* |
| Availability Zone | *ap-southeast-1a* |
| Public IPv4 | *xx.xx.xx.xx* |
| Key pair name | *nids-ec2-key* |
| Security Group ID | *sg-0xxxxxxxxxxxxx* |

### Security Group inbound rules recorded
<img width="1019" height="319" alt="image" src="https://github.com/user-attachments/assets/1474ad8f-8270-4c68-8b99-f1f586edbb46" />


| Rule | Port | Source |
|---|---|---|
| SSH | 22 | *your-ip/32* |
| HTTP | 80 | 0.0.0.0/0 |
| HTTPS | 443 | 0.0.0.0/0 |
| App UI | 4200 | 0.0.0.0/0 |
| PHP API | 8080 | 0.0.0.0/0 |
| ML service | 5000 | 0.0.0.0/0 |

### Live endpoints (paste actual responses)

- `http://<IP>:8080/health` → *paste JSON*
- `http://<IP>:5000/health` → *paste JSON*
- `http://<IP>:4200/` → *paste HTTP 200 screenshot*

### `docker ps` output on EC2

```text
CONTAINER ID   IMAGE                  STATUS             PORTS
<paste>        nids-frontend:latest   Up (healthy)       0.0.0.0:4200->80/tcp
<paste>        nids-php-api:latest    Up (healthy)       0.0.0.0:8080->8080/tcp
<paste>        nids-ml-service:latest Up (healthy)       0.0.0.0:5000->5000/tcp
```

## Ansible (Module 5)

Command:
```bash
ansible-galaxy collection install community.docker
ansible-playbook -i ansible/inventory.ini ansible/install_monitoring.yml
```

Paste the play recap here (three hosts, all `ok`, changed=0 on the second run
proves idempotence):

```text
PLAY RECAP *************************************************************
nids-frontend  : ok=3  changed=0  unreachable=0  failed=0
nids-php-api   : ok=3  changed=0  unreachable=0  failed=0
nids-ml-service: ok=3  changed=0  unreachable=0  failed=0
```

Also save the raw output to `docs/ansible-output.txt`.

## Manuscript (Module 5)

- Overleaf project link: *paste share link*
- Compiled PDF committed at `paper/Journal_Manuscript.pdf`: [x]
- Section "System Architecture, DevOps Pipeline & Reproducibility" present: [x]
- Baseline + five UNSW-required papers in `References`: [x]
