from dataclasses import dataclass


@dataclass
class RAGResponse:

    answer: str

    citations: list

    retrieved_chunks: int