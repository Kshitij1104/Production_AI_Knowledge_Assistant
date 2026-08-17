from abc import ABC, abstractmethod


class BaseLLMProvider(ABC):
    """
    Base interface for every LLM provider.
    """

    @abstractmethod
    def get_model(self):
        """
        Return the initialized LangChain chat model.
        """
        pass

    @abstractmethod
    def provider_name(self):
        """
        Return provider name.
        Example:
            Gemini
            OpenAI
            Ollama
        """
        pass