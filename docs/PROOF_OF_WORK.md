# Proof of Work (Module 4 & 5)

## AWS EC2 instance

| Item | Value |
|---|---|
| Instance name | `nids-capstone` |
| Instance ID | *i-0a59e90ba80848523* |
| AMI |Ubuntu 26.04.1 LTS |
| Instance type | *t3.medium* |
| Availability Zone | *ap-southeast-2* |
| Public IPv4 | *3.107.31.8* |
| Key pair name | *nids-capstone* |
| Security Group ID |sg-0ed0574ed4cf696be |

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

### Live endpoints 

- `http://<IP>:8080/health` →

- <img width="880" height="29" alt="image" src="https://github.com/user-attachments/assets/5d53a36c-9624-4756-9d22-797a6f8ae526" />

- `http://<IP>:5000/health` →

- <img width="725" height="32" alt="image" src="https://github.com/user-attachments/assets/8fec973b-255a-40ed-afe9-95446787feb8" />

- `http://<IP>:4200/` →

- <img width="722" height="88" alt="image" src="https://github.com/user-attachments/assets/4cd82031-2081-435e-b9c3-6b6babc0ec6b" />




### `docker ps` output on EC2
<img width="876" height="73" alt="image" src="https://github.com/user-attachments/assets/57448390-c957-45b9-82ff-f9709396a49d" />


## Ansible (Module 5)

Command:
```bash
ansible-galaxy collection install community.docker
ansible-playbook -i ansible/inventory.ini ansible/install_monitoring.yml
<img width="1366" height="695" alt="image" src="https://github.com/user-attachments/assets/138604ec-9d30-40bd-9617-dc2f67982c77" />

```
<img width="1356" height="722" alt="image" src="https://github.com/user-attachments/assets/f6413432-e5ce-412d-bc77-edf94be4d4cd" />

<img width="1047" height="202" alt="image" src="https://github.com/user-attachments/assets/4bf27381-0761-4f15-962e-ac760922b212" />


Also save the raw output to `docs/ansible-output.txt`.

## Manuscript (Module 5)

- Overleaf project link: https://www.overleaf.com/project/6b27a17625d180768be16e22
- Compiled PDF committed at `paper/Journal_Manuscript.pdf`: [x]
- Section "System Architecture, DevOps Pipeline & Reproducibility" present: [x]
- Baseline + five UNSW-required papers in `References`: [x]
