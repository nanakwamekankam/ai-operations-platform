'''Factory for creating inference providers based on the configuration settings.'''

from config import Settings
from providers.base import InferenceProvider


class UnsupportedProviderError(ValueError):
    pass


def create_provider(settings: Settings) -> InferenceProvider:
    from providers.mock_provider import MockProvider
    if settings.inference_provider == "mock":
        return MockProvider()

    if settings.inference_provider == "bedrock":
        from providers.bedrock_provider import BedrockProvider
        return BedrockProvider(
            region=settings.bedrock_region,
        )

    if settings.inference_provider == "openai":
        from providers.openai_provider import OpenAIProvider
        return OpenAIProvider(
            secret_name=settings.openai_api_key_secret_name,
            region=settings.bedrock_region,
        )

    raise UnsupportedProviderError(
        f"Unsupported inference provider: "
        f"{settings.inference_provider}"
    )