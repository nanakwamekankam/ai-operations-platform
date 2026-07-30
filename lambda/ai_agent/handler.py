# Lambda function to handle chat requests for the AI agent service.

import json
from typing import Any


def build_response(status_code: int, body: dict[str, Any]) -> dict[str, Any]:
    """Build an API Gateway-compatible HTTP response."""
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
        },
        "body": json.dumps(body),
    }


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    """Process and Validate a chat request received through API Gateway."""

    # Reading the API Gateway event
    request_id = getattr(context, "aws_request_id", None) # 

    print(
        json.dumps(
            {
                "message": "AI agent Lambda invoked",
                "request_id": request_id,
                "event": event,
            }
        )
    )

    # Extracting the body
    try:
        raw_body = event.get("body") or "{}"

        # API Gateway supplies the HTTP body as a JSON string.
        # Parsing JSON
        body = json.loads(raw_body) if isinstance(raw_body, str) else raw_body

        user_message = body.get("message")

        # Checking that the required message was present.
        # Rejecting empty input
        if not isinstance(user_message, str) or not user_message.strip():
            return build_response(
                400,
                {
                    "error": "A non-empty 'message' field is required.",
                    "request_id": request_id,
                },
            )

        user_message = user_message.strip()
        # Returning appropriate HTTP responses.
        return build_response(
            200,
            {
                "status": "received",
                "service": "ai-agent",
                "message": user_message,
                "request_id": request_id,
            },
        )
    # Rejecting malformed input
    except json.JSONDecodeError:
        return build_response(
            400,
            {
                "error": "The request body must contain valid JSON.",
                "request_id": request_id,
            },
        )
    # Handling unexpected lambda invocation errors
    except Exception as exc:
        print(
            json.dumps(
                {
                    "message": "Unhandled Lambda error",
                    "request_id": request_id,
                    "error": str(exc),
                }
            )
        )

        return build_response(
            500,
            {
                "error": "Internal server error.",
                "request_id": request_id,
            },
        )
