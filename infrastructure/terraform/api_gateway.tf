// use aws_apigatewayv2_api to create an agent
// this agent will be in charge of the /chat endpoint to communicate over http
resource "aws_apigatewayv2_api" "ai_agent_api" {
  name          = "${var.project_name}-api"
  protocol_type = "HTTP"

  tags = local.common_tags
}

// create the lambda that is in charge of POST actions
resource "aws_apigatewayv2_integration" "ai_agent_lambda" {
  api_id = aws_apigatewayv2_api.ai_agent_api.id

  integration_type       = "AWS_PROXY"
  integration_uri        = aws_lambda_function.ai_agent.invoke_arn
  integration_method     = "POST"
  payload_format_version = "2.0"
}

// url for api endpoint
resource "aws_apigatewayv2_route" "chat" {
  api_id = aws_apigatewayv2_api.ai_agent_api.id

  route_key = "POST /chat"

  target = "integrations/${aws_apigatewayv2_integration.ai_agent_lambda.id}"
}

// stage for lambda to work
resource "aws_apigatewayv2_stage" "default" {
  api_id = aws_apigatewayv2_api.ai_agent_api.id

  name        = "$default"
  auto_deploy = true

  tags = local.common_tags
}

// Protocol that allows ai_agent to invoke POST /chat lambda
resource "aws_lambda_permission" "allow_api_gateway" {
  statement_id  = "AllowAPIGatewayInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.ai_agent.function_name
  principal     = "apigateway.amazonaws.com"

  source_arn = "${aws_apigatewayv2_api.ai_agent_api.execution_arn}/*/*"
}
