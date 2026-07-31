# Tells Terraform where its current state is and should be stored

terraform {
  backend "s3" {
    bucket = "aiops-terraform-state-nkbk"
    key    = "global/terraform.tfstate"
    region = "us-east-2"
  }
}
