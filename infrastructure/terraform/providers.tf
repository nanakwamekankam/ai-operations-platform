// Declares Terraform requirements and the AWS provider

terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
  }
}
provider "aws" {
  region = var.aws_region
}
provider "aws" {
  alias  = "us-east-1"
  region = "us-east-1"
}
