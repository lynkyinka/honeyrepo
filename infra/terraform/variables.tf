variable "aws_region" {
  description = "AWS region"
  default     = "us-east-1"
}

variable "aws_access_key" {
  description = "AWS access key — sourced from dev.tfvars"
  sensitive   = true
}

variable "aws_secret_key" {
  description = "AWS secret key — sourced from dev.tfvars"
  sensitive   = true
}

variable "db_password" {
  description = "RDS master password"
  sensitive   = true
}

variable "environment" {
  description = "Deployment environment"
  default     = "dev"
}
