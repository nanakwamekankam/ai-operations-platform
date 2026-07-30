// Contains configurable values to avoid hardcoding
// Allowing consistency in infrastructure code across development, staging, and production environments.

variable "aws_region" {
  description = "AWS region where infrastructure will be deployed"
  type        = string
  default     = "us-east-2"
}

variable "project_name" {
  description = "Name prefix used for project resources"
  type        = string
  default     = "ai-ops-platform"
}

