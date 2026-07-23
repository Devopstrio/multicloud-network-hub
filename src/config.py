import os
from pydantic import BaseModel, Field
from typing import List

class NetworkHubConfig(BaseModel):
    """
    Central Configuration for Multi-Cloud Network Hub Control Plane.
    Configures transit gateways, VPN endpoints, and CIDR allocations.
    """
    app_name: str = Field("Multi-Cloud Network Hub Control Plane", description="Network Hub Application Name")
    environment: str = Field(default_factory=lambda: os.getenv("ENVIRONMENT", "production"))
    debug: bool = Field(default_factory=lambda: os.getenv("DEBUG", "false").lower() == "true")
    
    # Network Allocations
    aws_transit_gateway_asn: int = Field(64512, description="AWS TGW Autonomous System Number")
    azure_vwan_asn: int = Field(65515, description="Azure Virtual WAN BGP ASN")
    gcp_cloud_router_asn: int = Field(64513, description="GCP Cloud Router ASN")

    # Primary Cloud CIDR Blocks
    aws_supernet_cidr: str = Field("10.100.0.0/12")
    azure_supernet_cidr: str = Field("10.200.0.0/12")
    gcp_supernet_cidr: str = Field("10.150.0.0/12")

config = NetworkHubConfig()
