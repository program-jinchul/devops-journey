variable "my_ip_cidr" {
  description = "SSH 접속을 허용할 내 IP (CIDR, 예: 1.2.3.4/32)"
  type        = string
}

variable "public_key_path" {
  description = "공개키 경로(예: ~/.ssh/jinchul-web-key.pub)"
  type        = string
}