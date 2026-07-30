// Exposes useful values after deployment
// To retrieve generated URLs, resource names, ARNs, and identifiers

output "project_name" {
  description = "Project name used for resource naming"
  value       = var.project_name
}

output "aws_region" {
  description = "AWS region used for deployment"
  value       = var.aws_region
}

output "api_endpoint" {
  description = "Base URL for the AI Agent HTTP API"
  value       = aws_apigatewayv2_api.ai_agent_api.api_endpoint
}
