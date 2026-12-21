output "instance_id" {
  description = "생성된 Main Instance ID"
  value       = module.ec2.instance_id
}

output "public_ip" {
  description = "생성된 Main Public IP"
  value       = module.ec2.public_ip
}