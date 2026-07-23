from src.router.traffic_analyzer import NetworkTrafficAnalyzer

def test_traffic_analyzer():
    analyzer = NetworkTrafficAnalyzer()
    metrics = analyzer.analyze_cross_cloud_telemetry()
    assert metrics["network_health_score"] > 99.0
    assert metrics["tunnels_status"]["aws_to_azure"] == "UP"
