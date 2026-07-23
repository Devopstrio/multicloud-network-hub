from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any, List

from src.adapters.aws_tgw_adapter import AWSTransitGatewayAdapter
from src.adapters.azure_vnet_adapter import AzureVirtualWANAdapter
from src.adapters.gcp_vpc_adapter import GCPCloudRouterAdapter
from src.router.routing_engine import CrossCloudRoutingEngine
from src.router.traffic_analyzer import NetworkTrafficAnalyzer
from src.config import config

app = FastAPI(
    title="Multi-Cloud Network Hub API Server",
    description="Central Control Plane for Cross-Cloud Transit Gateways, BGP Routing, and Interconnects",
    version="1.0.0"
)

aws_adapter = AWSTransitGatewayAdapter()
azure_adapter = AzureVirtualWANAdapter()
gcp_adapter = GCPCloudRouterAdapter()
routing_engine = CrossCloudRoutingEngine()
traffic_analyzer = NetworkTrafficAnalyzer()


class HealthResponse(BaseModel):
    status: str
    service: str
    supernet_cidrs: Dict[str, str]


class RouteLookupRequest(BaseModel):
    source_provider: str = Field(..., example="aws")
    destination_cidr: str = Field(..., example="10.200.5.0/24")


@app.get("/healthz", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="healthy",
        service=config.app_name,
        supernet_cidrs={
            "aws": config.aws_supernet_cidr,
            "azure": config.azure_supernet_cidr,
            "gcp": config.gcp_supernet_cidr
        }
    )


@app.get("/v1/network/topology")
def get_network_topology():
    """
    Returns consolidated multi-cloud network transit hub status.
    """
    return {
        "status": "OPERATIONAL",
        "hubs": {
            "aws": aws_adapter.get_transit_hub_status(),
            "azure": azure_adapter.get_transit_hub_status(),
            "gcp": gcp_adapter.get_transit_hub_status()
        }
    }


@app.get("/v1/network/telemetry")
def get_traffic_telemetry():
    """
    Returns real-time network latency, bandwidth, and tunnel metrics.
    """
    return traffic_analyzer.analyze_cross_cloud_telemetry()


@app.post("/v1/network/route-lookup")
def resolve_route(request: RouteLookupRequest):
    """
    Lookup BGP path optimization and transit route.
    """
    result = routing_engine.resolve_best_path(
        source_provider=request.source_provider,
        destination_cidr=request.destination_cidr
    )
    if result["status"] == "ERROR":
        raise HTTPException(status_code=400, detail=result["reason"])
    return result
