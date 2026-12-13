# Student Management System — DevOps Pipeline (SEN-429 Assignment #2)

An end-to-end DevOps workflow for a web-based **Student Management System** (FastAPI + SQLite + browser CRUD UI), covering source control branching, GitHub Actions CI, automated testing, Docker containerization, local Terraform Infrastructure-as-Code, Ansible configuration management, and Docker Compose deployment/updates.

## Application Features

- **Add Student** (`POST /students` and UI form)
- **View All Students** (`GET /students` and UI table)
- **Update Student** (`PUT /students/{student_id}` and UI edit action)
- **Delete Student** (`DELETE /students/{student_id}` and UI delete action)

## Project Structure

```text
student-management/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   ├── database.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_app.py
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── ansible/
│   ├── inventory.ini
│   └── playbook.yml
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── README.md
└── requirements.txt

```

## Running Locally & Automated Tests

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -v

```

## Docker & Docker Compose

```bash
# Single container build & run check
docker build -t student-mgmt:1.0 .
docker run -d -p 8000:8000 --name sms-test student-mgmt:1.0
docker ps
docker stop sms-test && docker rm sms-test

# Multi-service / persistent volume deployment via Compose
docker compose up -d --build
docker compose ps

```

Open `http://localhost:8000` in a browser to test adding, viewing, updating, and deleting student records.

## Terraform (Local Docker Provider)

```bash
cd terraform
terraform init
terraform validate
terraform plan
terraform apply -auto-approve
terraform output
terraform destroy -auto-approve

```

## Ansible (Configuration & Idempotency)

Run the playbook twice consecutively to verify idempotency (`changed=0` on the second run):

```bash
cd ansible
ansible-playbook -i inventory.ini playbook.yml
ansible-playbook -i inventory.ini playbook.yml

```

## Application Update & Redeployment

1. Update the UI banner/version string in `app/main.py` (e.g., from `v1.0` to `v2.0 (Updated)`).
2. Commit and push changes to GitHub.
3. Rebuild and redeploy with Docker Compose while preserving persistent volume data:

```bash
docker compose up -d --build

```
## Branching & Workflow
- `main`: stable release branch
- `development`: integration branch
- `feature/*`: feature/IaC/config changes
