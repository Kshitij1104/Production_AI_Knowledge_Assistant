from langchain_google_genai import ChatGoogleGenerativeAI

from config.models import LLM_MODEL
from config.settings import GOOGLE_API_KEY


def create_llm():

    if not GOOGLE_API_KEY:
        raise ValueError(
            "GOOGLE_API_KEY is not configured."
        )

    return ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )