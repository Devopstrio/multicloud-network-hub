from src.router.routing_engine import CrossCloudRoutingEngine

def test_routing_resolution_aws_to_azure():
    engine = CrossCloudRoutingEngine()
    res = engine.resolve_best_path("aws", "10.200.1.0/24")
    assert res["status"] == "SUCCESS"
    assert res["target_cloud"] == "azure"

def test_routing_resolution_invalid_source():
    engine = CrossCloudRoutingEngine()
    res = engine.resolve_best_path("unknown_cloud", "10.100.1.0/24")
    assert res["status"] == "ERROR"
