resource "random_string" "bucket_suffix" {
  length  = 6
  upper   = false
  special = false
}

resource "aws_s3_bucket" "project_bucket" {
  provider = aws.us-east-1
  bucket   = "${var.project_name}-${random_string.bucket_suffix.result}"

  tags = merge(
    local.common_tags,
    {
      Name = "${var.project_name}-bucket"
    }
  )
}


