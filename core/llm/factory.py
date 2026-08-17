from config.providers import LLM_PROVIDER

from core.llm.providers.gemini import GeminiProvider
from core.llm.providers.openai import OpenAIProvider
from core.llm.providers.ollama import OllamaProvider


class LLMFactory:
    """
    Creates the configured LLM provider.
    """

    _providers = {
        "gemini": GeminiProvider,
        "openai": OpenAIProvider,
        "ollama": OllamaProvider,
    }

    @classmethod
    def get_provider(cls):

        provider_class = cls._providers.get(LLM_PROVIDER.lower())

        if provider_class is None:
            raise ValueError(
                f"Unsupported LLM provider: {LLM_PROVIDER}"
            )

        return provider_class()

    @classmethod
    def get_model(cls):

        return cls.get_provider().get_model()

    @classmethod
    def provider_name(cls):

        return cls.get_provider().provider_name()