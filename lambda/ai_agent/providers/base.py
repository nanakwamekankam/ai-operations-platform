'''This contract prevents the rest of the application from caring where inference came from(OpenAI, Bedrock, etc).
It also allows for mocking the inference provider for local development and testing. 
Every provider must accept an InferenceRequest and return an InferenceResult. '''

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class InferenceRequest:
    prompt: str
    model: str
    max_tokens: int = 300
    temperature: float = 0.2


@dataclass(frozen=True)
class InferenceResult:
    text: str
    provider: str
    model: str
    usage: dict[str, Any]


class InferenceProvider(ABC):
    """Common interface implemented by every inference provider."""

    @abstractmethod
    def generate(self, request: InferenceRequest) -> InferenceResult:
        """Generate a text response from a model."""
        raise NotImplementedError