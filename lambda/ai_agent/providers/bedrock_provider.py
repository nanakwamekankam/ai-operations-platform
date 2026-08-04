''' Bedrock's Converse API: allows modelId to identify either a foundation model or an inference profile. 
                            For an inference profile, AWS permits the profile ID or ARN in that field. '''

from typing import Any

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from providers.base import (
    InferenceProvider,
    InferenceRequest,
    InferenceResult,
)


class BedrockProviderError(RuntimeError):
    pass


class BedrockProvider(InferenceProvider):
    def __init__(self, region: str) -> None:
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=region,
        )
    # The generate method: responsible for sending a request to the Bedrock service and returning the response.
    def generate(self, request: InferenceRequest) -> InferenceResult:
        try:
            response: dict[str, Any] = self.client.converse(
                modelId=request.model,
                messages=[
                    {
                        "role": "user",
                        "content": [{"text": request.prompt}],
                    }
                ],
                inferenceConfig={
                    "maxTokens": request.max_tokens,
                    "temperature": request.temperature,
                },
            )
        except (ClientError, BotoCoreError) as exc:
            raise BedrockProviderError(
                "Bedrock inference failed."
            ) from exc

        content = (
            response.get("output", {})
            .get("message", {})
            .get("content", [])
        )

        text = "".join(
            item.get("text", "")
            for item in content
            if isinstance(item, dict)
        ).strip()

        if not text:
            raise BedrockProviderError(
                "Bedrock returned no text content."
            )

        usage = response.get("usage", {})

        return InferenceResult(
            text=text,
            provider="bedrock",
            model=request.model,
            usage={
                "input_tokens": usage.get("inputTokens", 0),
                "output_tokens": usage.get("outputTokens", 0),
                "total_tokens": usage.get("totalTokens", 0),
            },
        )
