from typing import TypedDict, List
from langchain_core.documents import Document


class GraphState(TypedDict):
    """
    Shared state passed between LangGraph nodes.
    """

    question: str

    history: list

    route: str

    retrieved_docs: List[Document]

    context: str

    answer: str

    citations: list

    confidence: float

    tool_result: str

    route: str

    error: str