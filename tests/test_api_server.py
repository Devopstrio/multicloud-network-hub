from fastapi.testclient import TestClient
from src.api.server import app

client = TestClient(app)

def test_healthz():
    res = client.get("/healthz")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert "aws" in data["supernet_cidrs"]

def test_topology():
    res = client.get("/v1/network/topology")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "OPERATIONAL"

def test_telemetry():
    res = client.get("/v1/network/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert "network_health_score" in data

def test_route_lookup():
    payload = {"source_provider": "aws", "destination_cidr": "10.200.1.0/24"}
    res = client.post("/v1/network/route-lookup", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["target_cloud"] == "azure"
