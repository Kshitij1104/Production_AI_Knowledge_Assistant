from langchain_google_genai import ChatGoogleGenerativeAI

from config import settings
from config.models import LLM_MODEL
from core.llm.base import BaseLLMProvider


class GeminiProvider(BaseLLMProvider):

    def __init__(self):
        self._model = ChatGoogleGenerativeAI(
            model=LLM_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=settings.TEMPERATURE,
        )

    def get_model(self):
        return self._model

    def provider_name(self):
        return "Gemini"