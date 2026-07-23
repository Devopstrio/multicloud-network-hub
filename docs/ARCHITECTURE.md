# Multi-Cloud Network Hub Architecture

The **Multi-Cloud Network Hub** provides a centralized control plane for interconnecting AWS, Azure, and GCP networks using Transit Gateways, Virtual WANs, Cloud Routers, BGP peering, and IPSec VPN tunnels.

![Multi-Cloud Network Hub Architecture](images/architecture_diagram.jpg)

## System Architecture & Flow

```mermaid
flowchart TD
    Client[DevOps / Network Engineers] -->|REST API Request| ControlPlane[Multi-Cloud Network Hub Server]
    
    subgraph Network Transit Core
        ControlPlane --> AWS_TGW[AWS Transit Gateway Adapter]
        ControlPlane --> Azure_VWAN[Azure Virtual WAN Adapter]
        ControlPlane --> GCP_Router[GCP Cloud Router Adapter]
        
        AWS_TGW --> RouterEngine[Cross-Cloud Routing Engine]
        Azure_VWAN --> RouterEngine
        GCP_Router --> RouterEngine
    end

    RouterEngine --> Telemetry[Network Traffic & Latency Analyzer]
    ControlPlane -->|Provision Infrastructure| IaC[Terraform AWS TGW / Azure VWAN / GCP Interconnect]
```

## Component Breakdown

1. **Network Control Plane API (`src/api/server.py`)**
   - Exposes REST endpoints (`/healthz`, `/v1/network/topology`, `/v1/network/telemetry`, `/v1/network/route-lookup`).
   - Serves unified cross-cloud network status and path metrics.

2. **Cloud Network Adapters (`src/adapters/`)**
   - `aws_tgw_adapter.py`: Interfaces with AWS Transit Gateway, route tables, and attachments.
   - `azure_vnet_adapter.py`: Interfaces with Azure Virtual WAN Hubs, ExpressRoute, and VNet peering.
   - `gcp_vpc_adapter.py`: Interfaces with GCP Cloud Routers, HA VPN Tunnels, and Dedicated Interconnects.

3. **Routing Engine & Path Optimizer (`src/router/routing_engine.py`)**
   - Resolves cross-cloud transit paths, optimizes inter-cloud BGP routing, and prevents IP CIDR overlap.

4. **Network Traffic Analyzer (`src/router/traffic_analyzer.py`)**
   - Monitors cross-cloud latency, throughput (Gbps), packet loss, and IPSec tunnel state.

5. **Multi-Cloud IaC Modules (`terraform/`)**
   - `aws_tgw/`: AWS Transit Gateway, BGP ASN 64512 configuration.
   - `azure_vwan/`: Azure Virtual WAN & Virtual Hub resources.
   - `gcp_interconnect/`: GCP Cloud Router & BGP session configurations.
