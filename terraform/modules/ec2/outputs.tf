output "instance_id" {
  description = "생성된 Instance ID"
  value       = aws_instance.main_aws_instance.id
}

output "public_ip" {
  description = "생성된 Instance Public IP"
  value       = aws_instance.main_aws_instance.public_ip
}