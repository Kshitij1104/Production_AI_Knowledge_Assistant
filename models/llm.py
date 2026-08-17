from langchain_openai import ChatOpenAI

from config.settings import OPENAI_API_KEY


class LLMModel:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0,
            api_key=OPENAI_API_KEY
        )

    def get_model(self):
        return self.llm