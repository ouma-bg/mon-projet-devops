variable "aws_region" {
  default = "eu-west-3"
}

variable "ami_id" {
  description = "Amazon Linux 2 AMI"
  default     = "ami-0c1a7f89451184c8b"
}

variable "key_name" {
  description = "Nom de la key pair EC2 existante"
  type        = string
}
variable "ssh_allowed_cidr" {
  description = "Trusted administrator or Jenkins public IPv4 address in /32 notation"
  type        = string
  validation {
    condition     = can(cidrnetmask(var.ssh_allowed_cidr)) && endswith(var.ssh_allowed_cidr, "/32")
    error_message = "Provide one trusted IPv4 address as a /32 CIDR."
  }
}
