// Contains and defines the actual infrastructure resources
// The different resources are split up into different .tf files
// Terraform will read them all as one configuration file (i.e. one whole main.tf)

locals {
  common_tags = {
    Project     = var.project_name
    Environment = "dev"
    ManagedBy   = "terraform"
  }
}

