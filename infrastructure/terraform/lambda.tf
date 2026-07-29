# Create Lambda Function for IAM Role
resource "aws_lambda_function" "ai_agent" {
  function_name = "${var.project_name}-ai-agent"

  filename = "../../build/ai_agent.zip"

  source_code_hash = filebase64sha256("../../build/ai_agent.zip")

  role = aws_iam_role.lambda_execution_role.arn

  handler = "handler.lambda_handler"

  runtime = "python3.10"

  timeout = 30

  memory_size = 256

  tags = local.common_tags
}
