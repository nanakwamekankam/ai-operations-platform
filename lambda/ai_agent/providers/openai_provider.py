from providers.base import (
    InferenceProvider,
    InferenceRequest,
    InferenceResult,
)

class OpenAIProviderError(RuntimeError):
    pass


class OpenAIProvider(InferenceProvider):
    """OpenAI provider for generating inference results."""

    def __init__(self, secret_name: str, region: str) -> None:
        self.secret_name = secret_name
        self.region = region

    def generate(self, request: InferenceRequest) -> InferenceResult:
        return InferenceResult(
                    text=f"OpenAIResponse Placeholder: {request.prompt}",
                    provider="OpenAI",
                    model=request.model,
                    usage={
                        "input_tokens": 0,
                        "output_tokens": 0,
                        "total_tokens": 0,
                    },
                )