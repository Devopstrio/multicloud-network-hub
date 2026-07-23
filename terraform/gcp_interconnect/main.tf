# GCP Cloud Router & BGP Transit Module
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_compute_router" "cloud_router" {
  name    = "gcp-cloud-router-hub"
  region  = var.region
  network = var.network_name
  bgp {
    asn = var.bgp_asn
  }
}
