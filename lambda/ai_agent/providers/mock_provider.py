'''Mock provider implementation: To test request validation, routing, response formatting, packaging,
                                 Terraform deployment, and API Gateway without paying for inference.'''

from providers.base import (
    InferenceProvider,
    InferenceRequest,
    InferenceResult,
)


class MockProvider(InferenceProvider):
    """Deterministic provider used for tests and local development."""

    def generate(self, request: InferenceRequest) -> InferenceResult:
        return InferenceResult(
            text=f"Mock response to: {request.prompt}",
            provider="mock",
            model=request.model,
            usage={
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
            },
        )