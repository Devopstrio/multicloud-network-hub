from src.adapters.aws_tgw_adapter import AWSTransitGatewayAdapter
from src.adapters.azure_vnet_adapter import AzureVirtualWANAdapter
from src.adapters.gcp_vpc_adapter import GCPCloudRouterAdapter

def test_aws_tgw_adapter():
    adapter = AWSTransitGatewayAdapter()
    status = adapter.get_transit_hub_status()
    assert status["status"] == "HEALTHY"
    routes = adapter.list_routes()
    assert len(routes) == 3

def test_azure_vwan_adapter():
    adapter = AzureVirtualWANAdapter()
    status = adapter.get_transit_hub_status()
    assert status["status"] == "HEALTHY"

def test_gcp_cloud_router_adapter():
    adapter = GCPCloudRouterAdapter()
    status = adapter.get_transit_hub_status()
    assert status["status"] == "HEALTHY"
