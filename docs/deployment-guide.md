# Deployment Guide: Multi-Cloud Network Hub

This guide provides step-by-step instructions for deploying the Multi-Cloud Network Hub control plane.

## 1. Local Development Setup

```bash
# Clone repository
git clone https://github.com/Devopstrio/multicloud-network-hub.git
cd multicloud-network-hub

# Create Python virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run pytest suite
python -m pytest -v tests/

# Launch API Server
uvicorn src.api.server:app --reload --host 0.0.0.0 --port 8000
```

## 2. Docker Container Deployment

```bash
# Build and run container stack
docker-compose up -d --build

# Verify container health
curl http://localhost:8000/healthz
```

## 3. Terraform Transit Infrastructure Provisioning

```bash
# Deploy AWS Transit Gateway Hub
cd terraform/aws_tgw
terraform init && terraform apply -auto-approve

# Deploy Azure Virtual WAN Hub
cd ../azure_vwan
terraform init && terraform apply -auto-approve

# Deploy GCP Cloud Router Interconnect
cd ../gcp_interconnect
terraform init && terraform apply -auto-approve
```
