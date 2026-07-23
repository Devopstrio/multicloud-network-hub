<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# Multi-Cloud Network Hub

### Enterprise Multi-Cloud Connectivity & Transit Control Plane

**Transit Gateway • BGP Peering • IPSec VPN • Cross-Cloud Mesh • Network Automation** 

[![Network Hub](https://img.shields.io/badge/Platform-Multi_Cloud_Network-7B42F6?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Connectivity](https://img.shields.io/badge/Transit-AWS_Azure_GCP-0A66C2?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Infrastructure](https://img.shields.io/badge/IaC-Terraform_TGW-623CE4?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Reliability](https://img.shields.io/badge/HA-99.99%25_Uptime-success?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)

</div>

---

## Executive Overview

**Multi-Cloud Network Hub** is an enterprise network orchestration platform designed to interconnect Amazon Web Services (AWS), Microsoft Azure, and Google Cloud Platform (GCP) into a unified, high-availability hub-and-spoke network mesh.

It automates BGP route propagation, IPSec VPN tunnel configuration, latency-optimized path selection, and cross-cloud traffic monitoring across Transit Gateways, Virtual WANs, and Cloud Routers.

![Multi-Cloud Network Hub Architecture](docs/images/architecture_diagram.jpg)

---

## System Architecture & Workflow

```mermaid
flowchart TD
    A[DevOps / Network Engineers] -->|1. REST API Request| B[Multi-Cloud Network Hub Server]
    
    subgraph Network Transit Core
        B --> C[AWS Transit Gateway Adapter]
        B --> D[Azure Virtual WAN Adapter]
        B --> E[GCP Cloud Router Adapter]
        
        C --> F[Cross-Cloud Routing Engine]
        D --> F
        E --> F
    end

    F --> G[Network Traffic & Latency Analyzer]
    B -->|2. Provision Infrastructure| H[Terraform AWS TGW / Azure VWAN / GCP Interconnect]
```

---

## Key Features & Capabilities

* **🌐 Hub-and-Spoke Mesh Architecture**: Unifies AWS Transit Gateway, Azure Virtual WAN, and GCP Cloud Router into a single logical network hub.
* **⚡ Path Optimization**: Automatically resolves low-latency transit routes and prevents CIDR overlap across multi-cloud environments.
* **📊 Real-Time Network Telemetry**: Monitors cross-cloud bandwidth, packet loss, BGP session states, and tunnel uptime.
* **🏗️ Multi-Cloud Network IaC**: Production Terraform blueprints for AWS TGW, Azure VWAN Virtual Hubs, and GCP Cloud Router BGP sessions.
* **🐳 API Gateway & Docker Support**: Includes FastAPI control server, Docker Compose setup, and GitHub Actions CI pipeline.

---

## Repository Structure

```
multicloud-network-hub/
├── .github/
│   └── workflows/
│       └── ci.yml               # Automated CI test pipeline
├── docs/
│   ├── ARCHITECTURE.md          # Architectural specification
│   ├── deployment-guide.md      # Step-by-step deployment guide
│   └── images/
│       └── architecture_diagram.jpg # High-resolution architecture visual
├── src/
│   ├── config.py                # Supernet CIDRs & BGP ASN configs
│   ├── adapters/
│   │   ├── aws_tgw_adapter.py   # AWS Transit Gateway adapter
│   │   ├── azure_vnet_adapter.py# Azure Virtual WAN & VNet adapter
│   │   └── gcp_vpc_adapter.py   # GCP Cloud Router adapter
│   ├── router/
│   │   ├── routing_engine.py    # Cross-cloud routing engine
│   │   └── traffic_analyzer.py  # Latency & telemetry analyzer
│   └── api/
│       └── server.py            # Network Control Plane FastAPI Server
├── terraform/
│   ├── aws_tgw/
│   │   └── main.tf              # AWS Transit Gateway module
│   ├── azure_vwan/
│   │   └── main.tf              # Azure Virtual WAN module
│   └── gcp_interconnect/
│       └── main.tf              # GCP Cloud Router module
├── tests/
│   ├── test_adapters.py         # Adapter unit tests
│   ├── test_routing_engine.py   # Routing engine unit tests
│   ├── test_traffic_analyzer.py # Traffic analyzer unit tests
│   └── test_api_server.py       # API server integration tests
├── Dockerfile                   # Production container definition
├── docker-compose.yml           # Container orchestration definition
├── requirements.txt             # Python dependencies
├── pytest.ini                   # Pytest environment config
└── README.md                    # Project documentation
```

---

## Quick Start & Usage

### 1. Installation

```bash
# Clone repository
git clone https://github.com/Devopstrio/multicloud-network-hub.git
cd multicloud-network-hub

# Install dependencies
pip install -r requirements.txt
```

### 2. Running the Network Hub Server

```bash
uvicorn src.api.server:app --host 0.0.0.0 --port 8000
```

### 3. Fetch Network Topology

```bash
curl http://localhost:8000/v1/network/topology
```

### 4. Fetch Traffic Telemetry & Latency

```bash
curl http://localhost:8000/v1/network/telemetry
```

### 5. Running Automated Tests

```bash
pytest -v tests/
```

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>
