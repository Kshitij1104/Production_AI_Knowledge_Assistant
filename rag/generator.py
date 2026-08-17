from models import AIResponse
from prompts.rag_prompt import RAG_PROMPT


class Generator:

    def __init__(self, llm):

        self.llm = llm

        self.structured_llm = (
            self.llm.with_structured_output(
                AIResponse
            )
        )

    def generate(
        self,
        question: str,
        context: str,
        history: str,
        citations: list[str]
    ):

        prompt = RAG_PROMPT.invoke(
            {
                "question": question,
                "context": context,
                "history": history
            }
        )

        response = self.structured_llm.invoke(
            prompt
        )

        # Use retrieved document sources as authoritative citations.
        response.citations = citations

        return response