# Lambda function to handle chat requests for the AI agent service.

import json
import os
from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError


BEDROCK_REGION = os.environ["BEDROCK_REGION"]
BEDROCK_MODEL_ID = os.environ["BEDROCK_MODEL_ID"]

# Creating client using the boto3 library to interact with the BedRock service.
bedrock_client = boto3.client(
    "bedrock-runtime",
    region_name=os.environ["BEDROCK_REGION"],
)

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
        # API Gateway supplies the HTTP body as a JSON string.
        # Parsing JSON
        raw_body = event.get("body") or "{}"
        body = json.loads(raw_body) if isinstance(raw_body, str) else raw_body

        if not isinstance(body, dict):
            return build_response(
                400,
                {
                    "error": "The request body must be a JSON object.",
                    "request_id": request_id,
                },
            )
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

        # Invoking the Bedrock model with the user message.
        bedrock_response = bedrock_client.converse(
            modelId=BEDROCK_MODEL_ID,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "text": user_message,
                        }
                    ],
                }
            ],
            inferenceConfig={
                "maxTokens": 300,
                "temperature": 0.2,
                "topP": 0.9,
            },
        )

        # Extracting the generated text from the Bedrock response.
        bedrock_answer = bedrock_response["output"]["message"]["content"][0][
            "text"
        ]

        # Extracting usage information from the Bedrock response.
        usage = bedrock_response.get("usage", {})

        print(
            json.dumps(
                {
                    "message": "Bedrock inference completed",
                    "request_id": request_id,
                    "model_id": BEDROCK_MODEL_ID,
                    "input_tokens": usage.get("inputTokens"),
                    "output_tokens": usage.get("outputTokens"),
                }
            )
        )

        # Returning appropriate BedRock response.
        return build_response(
            200,
            {
                "response": bedrock_answer,
                "model": BEDROCK_MODEL_ID,
                "usage": usage,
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
    except (ClientError, BotoCoreError) as exc:
        print(
            json.dumps(
                {
                    "message": "Bedrock invocation failed",
                    "request_id": request_id,
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                }
            )
        )

        return build_response(
            502,
            {
                "error": "The AI service could not process the request.",
                "request_id": request_id,
            },
        )

    # Handling unexpected Bedrock response structure errors
    except (KeyError, IndexError, TypeError) as exc:
        print(
            json.dumps(
                {
                    "message": "Unexpected Bedrock response structure",
                    "request_id": request_id,
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                }
            )
        )

        return build_response(
            502,
            {
                "error": "The AI service returned an unexpected response.",
                "request_id": request_id,
            },
        )

    # Handling any other unexpected errors
    except Exception as exc:
        print(
            json.dumps(
                {
                    "message": "Unhandled Lambda error",
                    "request_id": request_id,
                    "error_type": type(exc).__name__,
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
