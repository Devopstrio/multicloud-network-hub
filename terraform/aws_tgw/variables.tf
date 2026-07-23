variable "aws_region" {
  description = "Target AWS Region"
  type        = string
  default     = "us-east-1"
}

variable "amazon_side_asn" {
  description = "BGP Autonomous System Number (ASN)"
  type        = number
  default     = 64512
}

variable "environment" {
  description = "Target Environment"
  type        = string
  default     = "production"
}
