output "tgw_id" {
  description = "AWS Transit Gateway ID"
  value       = aws_ec2_transit_gateway.network_hub_tgw.id
}

output "tgw_arn" {
  description = "AWS Transit Gateway ARN"
  value       = aws_ec2_transit_gateway.network_hub_tgw.arn
}
