# Flask Delivery Pipeline — Jenkins, Docker & Terraform

A DevOps demonstration that packages a small Flask API, pushes versioned Docker images through Jenkins, provisions an AWS EC2 instance with Terraform and deploys the container over SSH.

## API

- GET /: JSON message and APP_VERSION (default 1.0).
- GET /health: JSON health response.

## Local run

Requires Python 3.11.

```bash
python -m venv .venv
# Activate .venv for your shell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python app.py
```

Open http://localhost:5000/health.

## Containers

```bash
docker build -t devops-api:local .
docker run --rm -p 5000:5000 devops-api:local
```

## Architecture

```mermaid
flowchart LR
 Git[GitHub] --> Jenkins[Jenkins pipeline]
 Jenkins --> Tests[Container tests]
 Tests --> Registry[Docker Hub]
 Jenkins --> Terraform[Terraform]
 Terraform --> EC2[AWS EC2]
 Registry --> EC2
```

## Repository layout

| Path | Purpose |
| --- | --- |
| app.py | Flask routes |
| tests/test_app.py | Health, release version and missing-route checks |
| Dockerfile | Python container |
| Jenkinsfile | Build, test, push, provision and deploy |
| terraform/ | AWS instance, security group and IP output |
| .github/workflows/ci.yml | Non-deploying API, container and Terraform validation |

## Infrastructure and delivery

Terraform requires an existing AWS key pair, valid AWS credentials, a region-compatible AMI and a trusted administrator/Jenkins IPv4 address as ssh_allowed_cidr (a /32 CIDR). Set these locally; never commit credentials, state or private keys. Check current AMI availability in your own AWS account.

Run terraform init, terraform fmt -check and terraform validate from terraform/. Review a terraform plan before applying. **Provisioning creates billable AWS resources.** No infrastructure is created by the GitHub Actions validation workflow.

Jenkins expects Docker, Terraform, SSH Agent support, Docker Hub credential ID dockerhub-creds and SSH credential ID ec2-ssh-key. Its Terraform apply stage still uses auto-approve; configure an approval gate before using it for shared infrastructure. SSH host key verification in the existing deployment stage also needs hardening before production use.

## Quality and limitations

Jenkins now fails when the container test fails. SSH ingress is restricted to an explicit /32 CIDR rather than the whole internet. Flask is pinned to 3.1.3, validated with API tests. The AWS deployment itself is not verified, and the Flask development server is suitable for demonstration only.
