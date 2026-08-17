from pydantic import BaseModel, Field


class AIResponse(BaseModel):

    answer: str = Field(
        description="Final answer to the user's question."
    )

    citations: list[str] = Field(
        default_factory=list,
        description="Source references supporting the answer."
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1."
    )