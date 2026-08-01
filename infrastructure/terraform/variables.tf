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

variable "bedrock_region" {
  description = "AWS region for Amazon Bedrock"
  type        = string
  default     = "us-east-2"
}

variable "bedrock_model_id" {
  description = "Amazon Bedrock model ID"
  type        = string
  default     = "us.amazon.nova-2-lite-v1:0"
}
