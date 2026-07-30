// s3 bucket to store project files i.e. documents, logs, metrics, alarms etc.
// not to be confused with backend s3 bucket that simply stores state files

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


