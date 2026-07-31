/* API Gateway passes request details, includin: headers, path information, query values, and the request body
to Lambda as an event object. Lambda must return a structured response that API Gateway can convert into an HTTP response.*/

# Initialize the Agent API with HTTP communication protocol
resource "aws_apigatewayv2_api" "ai_agent_api" {
  name          = "${var.project_name}-api"
  protocol_type = "HTTP"
  tags          = local.common_tags
}

# Allow Agent API to accept POST requests
resource "aws_apigatewayv2_integration" "ai_agent_lambda" {
  api_id = aws_apigatewayv2_api.ai_agent_api.id

  integration_type       = "AWS_PROXY"
  integration_uri        = aws_lambda_function.ai_agent.invoke_arn
  integration_method     = "POST"
  payload_format_version = "2.0"
}

# Url for api endpoint (entry or input)
resource "aws_apigatewayv2_route" "chat" {
  api_id    = aws_apigatewayv2_api.ai_agent_api.id
  route_key = "POST /chat"
  target    = "integrations/${aws_apigatewayv2_integration.ai_agent_lambda.id}"
}

# Stage for api agent to work
resource "aws_apigatewayv2_stage" "default" {
  api_id      = aws_apigatewayv2_api.ai_agent_api.id
  name        = "$default"
  auto_deploy = true
  tags        = local.common_tags
}

// Protocol that allows ai_agent to invoke lambda
resource "aws_lambda_permission" "allow_api_gateway" {
  statement_id  = "AllowAPIGatewayInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.ai_agent.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_apigatewayv2_api.ai_agent_api.execution_arn}/*/*"
}
