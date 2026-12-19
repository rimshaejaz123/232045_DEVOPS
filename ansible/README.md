# Ansible container configuration management

Installs and verifies `htop`, `curl`, and `net-tools` across **all running containers** in one execution, idempotently (the install task is skipped when the tools already exist).

```bash
# On the EC2 control node or locally with Docker running
ansible-galaxy collection install community.docker
ansible-playbook -i inventory.ini install_monitoring.yml
```

`inventory.ini` targets `nids-php-api`, `nids-ml-service`, and `nids-frontend` via `ansible_connection=docker`. The playbook uses `ansible.builtin.raw`, so it works on both Alpine (`apk`) and Debian slim (`apt-get`) container images without requiring a Python interpreter inside every container.

Save the terminal output to `docs/ansible-output.txt` as proof-of-work for Module 5.
