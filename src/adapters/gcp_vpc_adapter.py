from typing import Dict, Any, List

class GCPCloudRouterAdapter:
    """
    GCP Cloud Router & Dedicated Interconnect Adapter.
    Interacts with GCP VPC Network Peering, Cloud Routers, and HA VPN Tunnels.
    """
    def __init__(self, project_id: str = "devopstrio-network-prod"):
        self.project_id = project_id

    def get_transit_hub_status(self) -> Dict[str, Any]:
        return {
            "provider": "gcp",
            "router_id": "projects/devopstrio-net/regions/us-central1/routers/gcp-cloud-router-01",
            "asn": 64513,
            "region": "us-central1",
            "active_bgp_sessions": 2,
            "status": "HEALTHY"
        }

    def list_bgp_peers(self) -> List[Dict[str, Any]]:
        return [
            {"peer_name": "bgp-peer-aws-tgw", "peer_asn": 64512, "ip_address": "169.254.1.1", "session_state": "ESTABLISHED"},
            {"peer_name": "bgp-peer-azure-vwan", "peer_asn": 65515, "ip_address": "169.254.2.1", "session_state": "ESTABLISHED"}
        ]
