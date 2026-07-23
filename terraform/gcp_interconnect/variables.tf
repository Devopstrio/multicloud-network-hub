variable "project_id" {
  type    = string
  default = "devopstrio-network-prod"
}

variable "region" {
  type    = string
  default = "us-central1"
}

variable "network_name" {
  type    = string
  default = "devopstrio-multicloud-gcp-hub"
}

variable "bgp_asn" {
  type    = number
  default = 64513
}
