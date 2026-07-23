# AWS Transit Gateway Multi-Cloud Connectivity Module
terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

resource "aws_ec2_transit_gateway" "network_hub_tgw" {
  description                     = "Devopstrio Multi-Cloud Network Hub Transit Gateway"
  amazon_side_asn                 = var.amazon_side_asn
  auto_accept_shared_attachments = "enable"
  dns_support                     = "enable"
  vpn_ecmp_support                = "enable"

  tags = {
    Name = "devopstrio-tgw-hub"
    Env  = var.environment
  }
}
