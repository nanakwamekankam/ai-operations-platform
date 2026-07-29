terraform {
  backend "s3" {
    bucket = "aiops-terraform-state-nkbk"
    key    = "global/terraform.tfstate"
    region = "us-east-2"
  }
}
