# Initiate and define an IAM role 
resource "aws_iam_role" "lambda_execution_role" {
  name = "${var.project_name}-lambda-execution-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Effect = "Allow"

        Principal = {
          Service = "lambda.amazonaws.com"
        }

        Action = "sts:AssumeRole"
      }
    ]
  })
}

# Attach a Policy to the IAM role
# The policy_arn includes writing logs to CloudWatch
resource "aws_iam_role_policy_attachment" "lambda_basic_execution" {
  role = aws_iam_role.lambda_execution_role.name

  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Attach a Policy to the IAM role
# The policy_arn allows invoking bedrock
resource "aws_iam_role_policy" "lambda_bedrock_invoke" {
  name = "${var.project_name}-lambda-bedrock-invoke"
  role = aws_iam_role.lambda_execution_role.id

  policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Sid    = "InvokeNovaMicro"
        Effect = "Allow"

        Action = [
          "bedrock:InvokeModel"
        ]

        Resource = [
          "arn:aws:bedrock:${var.bedrock_region}::foundation-model/${var.bedrock_model_id}"
        ]
      }
    ]
  })
}

# Attach Policy to IAM Role to Access Bedrock after invokation
resource "aws_iam_role_bedrock_access" "lambda_bedrock_access" {
  name = "${var.project_name}-lambda-bedrock-access"
  role = aws_iam_role.lambda_execution_role.id

  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}