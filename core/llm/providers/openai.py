from core.llm.base import BaseLLMProvider


class OpenAIProvider(BaseLLMProvider):

    def get_model(self):
        raise NotImplementedError

    def provider_name(self):
        return "OpenAI"