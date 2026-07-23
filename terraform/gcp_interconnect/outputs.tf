output "router_id" {
  description = "GCP Cloud Router ID"
  value       = google_compute_router.cloud_router.id
}
