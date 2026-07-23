from typing import Dict, Any, List

class AzureVirtualWANAdapter:
    """
    Microsoft Azure Virtual WAN & VNet Peering Adapter.
    Interacts with Azure Virtual Hubs, ExpressRoute Circuits, and VPN Gateways.
    """
    def __init__(self, subscription_id: str = "00000000-0000-0000-0000-000000000000"):
        self.subscription_id = subscription_id

    def get_transit_hub_status(self) -> Dict[str, Any]:
        return {
            "provider": "azure",
            "vwan_id": "/subscriptions/sub-1/resourceGroups/rg-net/providers/Microsoft.Network/virtualWans/vwan-prod",
            "asn": 65515,
            "location": "eastus",
            "hub_count": 2,
            "status": "HEALTHY"
        }

    def list_peerings(self) -> List[Dict[str, Any]]:
        return [
            {"peering_name": "vnet-hub-to-aws-tgw", "remote_cidr": "10.100.0.0/16", "peering_state": "Connected"},
            {"peering_name": "vnet-hub-to-gcp-router", "remote_cidr": "10.150.0.0/16", "peering_state": "Connected"}
        ]
