import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    inference_provider: str
    inference_model: str
    openai_api_key_secret_name: str | None
    bedrock_region: str

# The provider is controlled by: INFERENCE_PROVIDER=mock, INFERENCE_MODEL=mock-model-v1
def load_settings() -> Settings:
    provider = os.getenv("INFERENCE_PROVIDER", "mock").strip().lower()

    default_models = {
        "mock": "mock-model-v1",
        "openai": "gpt-5-mini",
        "bedrock": "amazon.nova-micro-v1:0",
    }

    model = os.getenv(
        "INFERENCE_MODEL",
        default_models.get(provider, "mock-model-v1"),
    ).strip()

    return Settings(
        inference_provider=provider,
        inference_model=model,
        openai_api_key_secret_name=os.getenv(
            "OPENAI_API_KEY_SECRET_NAME"
        ),
        bedrock_region=os.getenv("BEDROCK_REGION", "us-east-2"),
    )